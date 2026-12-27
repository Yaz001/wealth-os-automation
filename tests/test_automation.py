import contextlib,datetime as dt,importlib.util,io,json,pathlib,types,unittest
from unittest.mock import patch
ROOT=pathlib.Path(__file__).resolve().parents[1]
def module(name):
 s=importlib.util.spec_from_file_location(name,ROOT/'automation'/(name+'.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);
 if name=='run':m.SITE='https://example.invalid'
 return m
class Tests(unittest.TestCase):
 def test_clock_event_dates_only(self):
  p=module('schedule_plan');r=p.plan([{'id':'gdp','titleEn':'GDP (Third Estimate)','scheduledAt':'2026-12-23T13:30:00Z','source':'https://www.bea.gov/news/schedule'},{'id':'duplicate','titleEn':'Personal Income and Outlays','scheduledAt':'2026-12-23T13:30:00Z'},{'id':'unknown','titleEn':'Employment Situation','scheduledAt':None}],'2026-12-20','2026-12-31');self.assertEqual(len(r['primary']),12);self.assertIn('T03:00:00',r['primary'][0]['utc']);self.assertEqual(len(r['secondary']),1);self.assertIn('T13:45:00',r['secondary'][0]['utc']);self.assertFalse(r['scheduleEnabled']);self.assertEqual(len(r['unassigned']),1)
 def test_budget_no_paid_fallback(self):
  p=module('run');env={'GITHUB_REPOSITORY':p.REPO,'GITHUB_REF':'refs/heads/main','GITHUB_RUN_ATTEMPT':'1','GITHUB_RUN_NUMBER':'1','WEALTH_BUDGET_MONTH':'2026-12','WEALTH_RESERVED_FREE_MINUTES':'300','WEALTH_RUN_NUMBER_START':'1','WEALTH_RUN_NUMBER_CEILING':'63'};self.assertEqual(p.budget(env,dt.datetime(2026,12,10))['conservativeMinutesPerRun'],4)
  for patch in [{'WEALTH_RESERVED_FREE_MINUTES':'0'},{'WEALTH_BUDGET_MONTH':'2027-01'},{'GITHUB_RUN_ATTEMPT':'2'},{'GITHUB_REPOSITORY':'other/repo'},{'WEALTH_RUN_NUMBER_CEILING':'100'}]:
   with self.assertRaises(ValueError):p.budget({**env,**patch},dt.datetime(2026,12,10))
 def test_bounded_workflow_and_least_privilege(self):
  s=(ROOT/'.github/workflows/wealth-os.yml').read_text();self.assertIn("cron: '13 3 28-31 12 *'",s);self.assertIn("cron: '49 6 27 12 *'",s);self.assertEqual(s.count('cron:'),2);self.assertIn('workflow_dispatch:',s);self.assertIn("vars.WEALTH_RUN_NUMBER_CEILING || '0'",s);self.assertIn('timeout-minutes: 3',s);self.assertNotIn('pull_request',s);self.assertIn('contents: read',s);self.assertIn('actions: read',s);self.assertNotIn('write',s);self.assertNotIn('id-token',s)
 def test_wrapper_success_and_secret_destination_isolation(self):
  p=module('run');calls=[];now=dt.datetime.now(dt.timezone.utc)
  env={'GITHUB_REPOSITORY':p.REPO,'GITHUB_REF':'refs/heads/main','GITHUB_RUN_ATTEMPT':'1','GITHUB_RUN_ID':'fixture','GITHUB_RUN_NUMBER':'1','WEALTH_BUDGET_MONTH':now.strftime('%Y-%m'),'WEALTH_RESERVED_FREE_MINUTES':'4','WEALTH_RUN_NUMBER_START':'1','WEALTH_RUN_NUMBER_CEILING':'1','WEALTH_SITE_SERVICE_TOKEN':'fixture-site-secret','GITHUB_TOKEN':'fixture-github-secret'}
  def request(url,headers):
   calls.append((url,headers));return {'storedObservations':19176} if url.startswith(p.SITE) else {'total_count':1,'workflow_runs':[{'run_attempt':1}]}
  collector=types.SimpleNamespace(run=lambda token:{'status':'succeeded','readbackVerified':token=='fixture-site-secret'})
  spec=types.SimpleNamespace(loader=types.SimpleNamespace(exec_module=lambda m:None));out=io.StringIO()
  with patch.dict(p.os.environ,env,clear=True),patch.object(p,'request',side_effect=request),patch.object(p.importlib.util,'spec_from_file_location',return_value=spec),patch.object(p.importlib.util,'module_from_spec',return_value=collector),contextlib.redirect_stdout(out):
   self.assertEqual(p.main(),0)
  self.assertEqual(calls[0][1]['OAI-Sites-Authorization'],'Bearer fixture-site-secret');self.assertNotIn('Authorization',calls[0][1]);self.assertEqual(calls[1][1]['Authorization'],'Bearer fixture-github-secret');self.assertNotIn('OAI-Sites-Authorization',calls[1][1]);self.assertTrue(json.loads(out.getvalue())['readbackVerified']);self.assertNotIn('fixture-site-secret',out.getvalue());self.assertNotIn('fixture-github-secret',out.getvalue())
 def test_redirect_and_unexpected_destination_rejected(self):
  p=module('run')
  with self.assertRaises(ValueError):p.NoRedirect().redirect_request(None,None,None,None,None,None)
  with self.assertRaises(ValueError):p.request('https://untrusted.example/',{})
 def test_missing_budget_stops_before_network(self):
  p=module('run');out=io.StringIO()
  with patch.dict(p.os.environ,{},clear=True),patch.object(p,'request') as request,contextlib.redirect_stdout(out):
   self.assertEqual(p.main(),1);request.assert_not_called()
  self.assertEqual(json.loads(out.getvalue())['stage'],'budget')
if __name__=='__main__':unittest.main()
