# Economic Data Automation

A deterministic public-data collector with guarded GitHub Actions execution and an optional private ingestion service.

## Structure

- `automation/run.py`: admission checks, bounded requests and orchestration.
- `automation/schedule_plan.py`: finite calendar-based schedule planning.
- `scripts/public-collector.py`: public economic-data collection.
- `tests/`: isolated fixtures for request boundaries and budget controls.

## Configuration

Set `WEALTH_SITE_URL` to the authorized HTTPS service origin through repository configuration. Store the service token using the repository secret `WEALTH_SITE_SERVICE_TOKEN`; do not commit credentials. The workflow also requires the explicit budget/admission variables listed in its job conditions. A finite cron plan is now present after the successful manual test; admission remains blocked by the initial one-run ceiling until the owner changes the two variables below.

```sh
python3 -m unittest discover -s tests -v
```

Unit tests do not contact the ingestion service or prove a successful live collection. Activation and scheduling are separate operational decisions.


## Verified manual test — 2026-12-26

[Run51988597605](https://github.com/Yaz001/wealth-os-automation/actions/runs/51988597605) succeeded on tested source `727eb56865139dbe15876f6826255d98622584fe`. Actual standard Linux job duration15seconds, collector11.041seconds; exact billed minutes unavailable. Private Site authentication succeeded. One BLS request returned69records including3missing values;0inserted/69duplicates. Stored value readback and both existing AR/EN report identities verified. Cached reports were correctly reused. This proves the unchanged-data branch from GitHub, not a new-row insertion or fresh report generation from GitHub. Evidence: `docs/manual-test-2026-12-26.json`. Do not repeat the successful manual test.

The owner confirmed GitHub Free/included compute, $0additional spending and Usage blocked. No billing setting was changed. No credentials printed/read back. GitHub Variables administration still returns403 from the connector; workflow dispatch/read is available. No routine LLM or Codex agent call exists in the collector. Initial development/activation in this conversation is separate from routine execution.

## Finite schedule and exactly two remaining variable changes

The existing workflow now contains five morning slots for **27–31December2026 at07:00Asia/Muscat(03:00UTC)**, following manual acceptance. GitHub cron is best-effort. No secondary slot is installed without a verified significant-event time; none was newly verified in this batch. No announcement clock is invented.

The current tested admission settings permit only the completed test. They are not overridden in source. In repository Actions Variables change:

| Name | Current tested value | Value for this finite plan |
|---|---|---|
| `WEALTH_RESERVED_FREE_MINUTES` | `4` | `24` |
| `WEALTH_RUN_NUMBER_CEILING` | `1` | `6` |

Keep `WEALTH_RUN_NUMBER_START=1`, `WEALTH_BUDGET_MONTH=2026-12`, the current service URL and all confirmed free/auth/zero-spending flags. Retain the account's $0additional-spending block. Maximum plan6jobs(manual+5primary) ×4reserved minutes=24minutes. This is a conservative reservation, not a measured bill or account allowance guarantee. Usage is shared with other workflows. No second manual test is needed.

Without those updates, scheduled workflow records can be skipped before allocating a collector runner. **Actual unattended scheduled acquisition remains unverified** until a genuine scheduled run succeeds with persistence/readback/report evidence. The existing ChatGPT task stays paused. The Site/database, owner records, models and provider keys were not changed; no Site rebuild or redeployment.

Review/remove or regenerate this date-specific cron after31December2026; GitHub cron has no year field. The finite run-number ceiling limits total admissions and the runtime month check stops acquisition after expiry. Do not silently renew or increase limits. Secondary event slots require reviewed official cached event times and a matching free reservation. Runner permissions remain read-only, checkout pinned/no persisted credential, concurrency protected,3minute timeout, redirects rejected.
