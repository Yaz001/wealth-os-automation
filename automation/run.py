"""Deterministic GitHub runner. Public Site service access only; never owner identity/vault/LLM."""
import datetime as dt,hashlib,importlib.util,json,os,pathlib,sys,time,urllib.request
ROOT=pathlib.Path(__file__).resolve().parents[1]
SITE=os.environ.get('WEALTH_SITE_URL', '').rstrip('/')
REPO='Yaz001/wealth-os-automation'
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a,**kw):raise ValueError('Redirect refused')
def request(url,headers):
 if not SITE.startswith("https://") or any(c in SITE for c in ["@", "?", "#"]):raise ValueError("Configure an HTTPS service origin")
 if not url.startswith((SITE+'/api/service/public-macro/','https://api.github.com/repos/'+REPO+'/')):raise ValueError('Fixed destination required')
 with urllib.request.build_opener(NoRedirect()).open(urllib.request.Request(url,headers=headers),timeout=20) as r:
  raw=r.read(500001)
  if r.status!=200 or len(raw)>500000:raise ValueError('Unexpected bounded response')
  return json.loads(raw)
def budget(env,now):
 if env.get('GITHUB_REPOSITORY')!=REPO or env.get('GITHUB_REF')!='refs/heads/main' or env.get('GITHUB_RUN_ATTEMPT')!='1':raise ValueError('Reviewed repository/main/first attempt required')
 if env.get('WEALTH_BUDGET_MONTH')!=now.strftime('%Y-%m'):raise ValueError('Current month free allowance reservation required')
 reserved=int(env.get('WEALTH_RESERVED_FREE_MINUTES','0'));first=int(env.get('WEALTH_RUN_NUMBER_START','1'));last=int(env.get('WEALTH_RUN_NUMBER_CEILING','0'));current=int(env.get('GITHUB_RUN_NUMBER','0'))
 if reserved<4 or reserved>300 or not first<=current<=last or (last-first+1)*4>reserved:raise ValueError('Finite pre-run ceiling must fit confirmed reserved free minutes; no paid fallback')
 return {'reservedFreeMinutes':reserved,'firstRun':first,'lastRun':last,'conservativeMinutesPerRun':4}
def main():
 began=time.monotonic();stage='budget';now=dt.datetime.now(dt.timezone.utc)
 try:
  bounds=budget(os.environ,now);token=os.environ.get('WEALTH_SITE_SERVICE_TOKEN','')
  if not token or len(token)>16000:raise ValueError('GitHub Actions Secret WEALTH_SITE_SERVICE_TOKEN is required')
  stage='external-site-authentication';capacity=request(SITE+'/api/service/public-macro/capacity',{'OAI-Sites-Authorization':'Bearer '+token,'User-Agent':'WEALTH-OS-GitHub-Collector/1.0','Accept':'application/json'})
  if capacity.get('storedObservations') is None:raise ValueError('Private Site public-data readback contract mismatch')
  stage='repository-minute-guard';month=now.strftime('%Y-%m-01');runs=request('https://api.github.com/repos/'+REPO+'/actions/runs?per_page=100&created=%3E%3D'+month,{'Authorization':'Bearer '+os.environ['GITHUB_TOKEN'],'Accept':'application/vnd.github+json','X-GitHub-Api-Version':'2022-11-28','User-Agent':'WEALTH-OS-GitHub-Collector/1.0'})
  if runs.get('total_count',101)>100:raise ValueError('Repository monthly run history exceeds bounded audit window')
  attempts=sum(max(1,int(r.get('run_attempt',1))) for r in runs.get('workflow_runs',[]))
  if attempts*4>bounds['reservedFreeMinutes']:raise ValueError('Repository usage exceeds confirmed free-minute reservation')
  stage='verified-public-ingestion';spec=importlib.util.spec_from_file_location('public_collector',ROOT/'scripts/public-collector.py');collector=importlib.util.module_from_spec(spec);spec.loader.exec_module(collector);result=collector.run(token)
  result.update({'externalSiteAuthVerified':True,'runnerProcessSeconds':round(time.monotonic()-began,3),'githubRunId':os.environ['GITHUB_RUN_ID'],'scope':'Actual runner process, not full GitHub job billing duration. No owner vault/visitor headers/LLM calls.','budget':bounds,'existingChatGPTAutomationModified':False})
  print(json.dumps(result),flush=True)
  if os.environ.get('GITHUB_STEP_SUMMARY'):pathlib.Path(os.environ['GITHUB_STEP_SUMMARY']).write_text('## WEALTH OS manual verification\n\n```json\n'+json.dumps(result,indent=2)+'\n```\n')
 except Exception as e:
  print(json.dumps({'status':'BLOCKED','stage':stage,'errorCategory':type(e).__name__,'httpStatus':getattr(e,'code',None),'message':'Auth/budget/collection verification incomplete. No secrets printed; never infer successful persistence or enable schedule from this failure.'}),flush=True);return 1
 return 0
if __name__=='__main__':sys.exit(main())
