"""Credential-free BLS collection; private Sites access comes from supported native service access.
Never accepts portfolio data or arbitrary destination/source URLs. Secrets: bounded stdin only.
"""
import os,sys,json,urllib.parse,urllib.request,urllib.error,hashlib,datetime,time,socket,ssl,argparse,pathlib
SITE=os.environ.get('WEALTH_SITE_URL', '').rstrip('/');SOURCE='https://api.bls.gov/publicAPI/v1/timeseries/data/';SERIES=['CUSR0000SA0','CUSR0000SA0L1E','LNS14000000']
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*args,**kwargs):raise ValueError('Redirect refused')
def retrieve(url,body=None,headers=None,limit=600000,opener=None):
 op=opener or urllib.request.build_opener(NoRedirect());req=urllib.request.Request(url,data=None if body is None else json.dumps(body).encode(),headers=headers or {},method='GET' if body is None else 'POST')
 with op.open(req,timeout=20) as response:
  raw=response.read(limit+1)
  if len(raw)>limit:raise ValueError('Response size limit')
  return raw

def run(token,opener=None,evidence_dir=None):
 if not SITE.startswith("https://") or any(c in SITE for c in ["@", "?", "#"]):raise ValueError("Configure an HTTPS service origin")
 if not isinstance(token,str) or not token or len(token)>16000:raise ValueError('Supported private service access required')
 headers={'OAI-Sites-Authorization':'Bearer '+token,'X-Wealth-Request':'1','Content-Type':'application/json','User-Agent':'WEALTH-OS-Public-Collector/1.0'}
 def call(path,body=None):return json.loads(retrieve(SITE+'/api/service/public-macro'+path,body,headers,limit=4000000,opener=opener))
 lease=call('/collector/begin',{});diagnostic=None;started=datetime.datetime.now(datetime.timezone.utc);window=lease.get('request',{'startyear':str(started.year-1),'endyear':str(started.year)});payload={'seriesid':SERIES,'startyear':window['startyear'],'endyear':window['endyear']}
 if payload['endyear']!=str(started.year) or payload['startyear']!=str(started.year-1):raise ValueError('Only bounded current/previous-year revision overlap is supported for routine collection')
 try:
  raw=None;source_attempts=0
  for attempt in range(2):
   try:
    source_attempts+=1
    raw=retrieve(SOURCE,payload,{'Content-Type':'application/json','User-Agent':'WEALTH-OS-Public-Collector/1.0'},limit=60000,opener=opener);break
   except urllib.error.HTTPError as e:
    if e.code<500 or attempt:raise
    time.sleep(.5)
  result=json.loads(raw)
  if result.get('status')!='REQUEST_SUCCEEDED':raise ValueError('Official API rejected query')
  s=result.get('Results',{}).get('series',[])
  if len(s)!=3 or {x['seriesID'] for x in s}!=set(SERIES):raise ValueError('Series mismatch')
  for item in s:
   if not 1<=len(item.get('data',[]))<=130:raise ValueError('Observation limit')
   if any(not str(x.get('year','')).isdigit() or not int(payload['startyear'])<=int(x['year'])<=int(payload['endyear']) for x in item['data']):raise ValueError('Source exceeded requested incremental year window')
  retrieved=datetime.datetime.now(datetime.timezone.utc).isoformat();fingerprint=hashlib.sha256(raw).hexdigest()
  envelope={'jobId':lease['jobId'],'raw':raw.decode(),'retrievedAt':retrieved}
  if evidence_dir:
   folder=pathlib.Path(evidence_dir);folder.mkdir(parents=True,exist_ok=True);(folder/'public-source-envelope.json').write_text(json.dumps(envelope)+'\n')
  written=call('/collector/complete',envelope)
  if written.get('sha256')!=fingerprint:raise ValueError('Source fingerprint mismatch on writer')
  for item in s:
   dates={x['year']+'-'+x['period'][1:]+'-01':None if x['value']=='-' else x['value'] for x in item['data'] if x['period'].startswith('M') and 1<=int(x['period'][1:])<=12}
   after=str(int(payload['startyear'])-1)+'-12-31';stored={};cutoff=None;pages=0
   while True:
    query={'seriesId':item['seriesID'],'after':after,'limit':100}
    if cutoff:query['asOf']=cutoff
    page=call('/warehouse/history?'+urllib.parse.urlencode(query));pages+=1
    if pages>3:raise ValueError('Bounded monthly readback exceeded3pages')
    cutoff=page['asOf'];stored.update({x['observation_date']:x['value_text'] for x in page['items']});after=page.get('nextCursor')
    if not after:break
   if any(stored.get(date,'absent')!=value for date,value in dates.items()):raise ValueError('Persisted source value mismatch')
  reports=[]
  for language in ['ar','en']:
   report=call('/economic-briefing',{'language':language}) if written['inserted'] else call('/economic-briefing?language='+language)
   if not report.get('available',True):report=call('/economic-briefing',{'language':language})
   if not report.get('id') or report.get('language')!=language:raise ValueError('Persisted bilingual report identity mismatch')
   reports.append(report)
  return {'reports':[{'id':r['id'],'language':r['language'],'readbackVerified':bool(r.get('id') and r.get('language') in ['ar','en'])} for r in reports],'sourceRequestCount':source_attempts,'reportMode':'generated-from-changed-observations' if written['inserted'] else 'cached-no-observation-change','status':'succeeded','verificationScope':'Actual authorized official acquisition and private public-only writer/readback; no portfolio access.','jobId':lease['jobId'],'source':SOURCE,'method':'POST','sha256':fingerprint,'retrievedAt':retrieved,'observations':written['observations'],'inserted':written['inserted'],'duplicates':written['duplicates'],'missing':written['missing'],'directWorkerDiagnostic':diagnostic,'readbackVerified':True,'trainingEligible':False}
 except Exception as e:
  if evidence_dir and isinstance(e,urllib.error.HTTPError):
   try:
    detail=json.loads(e.read(4096));safe={k:detail[k] for k in ['status','code','title','validation'] if k in detail};pathlib.Path(evidence_dir,'safe-failure.json').write_text(json.dumps(safe)+'\n')
   except Exception:pass
  category='http-'+str(e.code) if isinstance(e,urllib.error.HTTPError) else 'tls' if isinstance(e,ssl.SSLError) else 'timeout' if isinstance(e,(TimeoutError,socket.timeout)) else 'transport-or-validation'
  try:call('/collector/fail',{'jobId':lease['jobId'],'errorCategory':category})
  except Exception:pass
  raise RuntimeError('Collector failed: '+category+'; cache preserved') from None
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--output');parser.add_argument('--evidence-dir');args=parser.parse_args();print('Ready for supported service credential on hidden stdin.',flush=True)
 try:
  line=sys.stdin.readline(20000);credentials=json.loads(line);result=run(credentials.get('token'),evidence_dir=args.evidence_dir)
  if args.output:pathlib.Path(args.output).write_text(json.dumps(result,indent=2)+'\n')
  print(json.dumps(result),flush=True)
 except Exception as e:print(json.dumps({'status':'failed','errorCategory':type(e).__name__,'message':str(e) if isinstance(e,RuntimeError) else 'Credential, response or policy validation failed.'}),flush=True);sys.exit(1)
