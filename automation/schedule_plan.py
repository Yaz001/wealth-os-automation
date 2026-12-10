"""Deterministic finite calendar plan. Generates a plan, never installs/enables schedules."""
import datetime as dt
from zoneinfo import ZoneInfo
ZONE=ZoneInfo('Asia/Muscat')
SIGNIFICANT=('consumer price index','producer price index','employment situation','personal income and outlays','gdp')
def plan(events,start,end):
 start=dt.date.fromisoformat(start);end=dt.date.fromisoformat(end)
 if end<start or (end-start).days>30:raise ValueError('At most31days per confirmed budget window')
 primary=[];secondary={};missing=[]
 day=start
 while day<=end:
  instant=dt.datetime.combine(day,dt.time(7),ZONE).astimezone(dt.timezone.utc)
  primary.append({'muscatDate':day.isoformat(),'utc':instant.isoformat(),'cron':f'{instant.minute} {instant.hour} {instant.day} {instant.month} *'})
  day+=dt.timedelta(days=1)
 for e in events:
  title=(e.get('titleEn') or e.get('name') or '').lower()
  if not any(t in title for t in SIGNIFICANT) or e.get('cancelled') or str(e.get('status','')).startswith(('cancelled','removed')):continue
  if not e.get('scheduledAt'):
   missing.append({'id':e.get('id'),'reason':'No published announcement clock; no time invented'});continue
  at=dt.datetime.fromisoformat(e['scheduledAt'].replace('Z','+00:00'))
  if at.tzinfo is None:raise ValueError('Source event timestamp must include timezone')
  at+=dt.timedelta(minutes=15);local=at.astimezone(ZONE);day=local.date()
  if not start<=day<=end:continue
  morning=dt.datetime.combine(day,dt.time(7),ZONE);tomorrow=morning+dt.timedelta(days=1)
  if (local-morning).total_seconds()<21600 or (tomorrow-local).total_seconds()<21600:
   missing.append({'id':e.get('id'),'reason':'Six-hour shared source cooldown conflict; no extra request'});continue
  key=day.isoformat()
  if key not in secondary or at>secondary[key]['at']:secondary[key]={'at':at,'eventId':e.get('id'),'source':e.get('source')}
 slots=[]
 for day,e in sorted(secondary.items()):
  at=e['at'].astimezone(dt.timezone.utc);slots.append({'muscatDate':day,'utc':at.isoformat(),'cron':f'{at.minute} {at.hour} {at.day} {at.month} *','eventId':e['eventId'],'source':e['source']})
 return {'requestedTimezone':'Asia/Muscat','primary':primary,'secondary':slots,'unassigned':missing,'scheduleEnabled':False,'warning':'GitHub cron has no year field. Install only after successful manual verification; finite pre-job run ceiling, confirmed budget month and expiry gates are mandatory. Regenerate/review monthly; no indefinite polling.'}
