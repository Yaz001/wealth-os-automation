# Economic Data Automation

A deterministic public-data collector with guarded GitHub Actions execution and an optional private ingestion service.

## Structure

- `automation/run.py`: admission checks, bounded requests and orchestration.
- `automation/schedule_plan.py`: finite calendar-based schedule planning.
- `scripts/public-collector.py`: public economic-data collection.
- `tests/`: isolated fixtures for request boundaries and budget controls.

## Configuration

Set `WEALTH_SITE_URL` to the authorized HTTPS service origin through repository configuration. Store the service token using the repository secret `WEALTH_SITE_SERVICE_TOKEN`; do not commit credentials. The workflow also requires the explicit budget/admission variables listed in its job conditions. A finite cron plan is now present after the successful manual test; the owner confirmed the bounded admission update described below; scheduled business execution is still awaiting evidence.

```sh
python3 -m unittest discover -s tests -v
```

Unit tests do not contact the ingestion service or prove a successful live collection. Activation and scheduling are separate operational decisions.


## Verified manual test — 2026-12-26

[Run51988597605](https://github.com/Yaz001/wealth-os-automation/actions/runs/51988597605) succeeded on tested source `727eb56865139dbe15876f6826255d98622584fe`. Actual standard Linux job duration15seconds, collector11.041seconds; exact billed minutes unavailable. Private Site authentication succeeded. One BLS request returned69records including3missing values;0inserted/69duplicates. Stored value readback and both existing AR/EN report identities verified. Cached reports were correctly reused. This proves the unchanged-data branch from GitHub, not a new-row insertion or fresh report generation from GitHub. Evidence: `docs/manual-test-2026-12-26.json`. Do not repeat the successful manual test.

The owner confirmed GitHub Free/included compute, $0additional spending and Usage blocked. No billing setting was changed. No credentials printed/read back. GitHub Variables administration still returns403 from the connector; workflow dispatch/read is available. No routine LLM or Codex agent call exists in the collector. Initial development/activation in this conversation is separate from routine execution.

## Finite schedule and admission confirmation

The existing workflow now contains five morning slots for **27–31December2026 at07:13Asia/Muscat(03:13UTC)**, following manual acceptance. GitHub cron is best-effort. No secondary slot is installed without a verified significant-event time; none was newly verified in this batch. No announcement clock is invented.

The manual test used the one-run values below. The owner subsequently confirmed the finite-plan values were saved. These are owner-confirmed, not a new Variables API readback; connector administration remains403. Source does not override these settings:

| Name | Initial manual-test value | Owner-confirmed finite-plan value |
|---|---|---|
| `WEALTH_RESERVED_FREE_MINUTES` | `4` | `24` |
| `WEALTH_RUN_NUMBER_CEILING` | `1` | `6` |

Keep `WEALTH_RUN_NUMBER_START=1`, `WEALTH_BUDGET_MONTH=2026-12`, the current service URL and all confirmed free/auth/zero-spending flags. Retain the account's $0additional-spending block. Maximum plan6jobs(manual+5primary) ×4reserved minutes=24minutes. This is a conservative reservation, not a measured bill or account allowance guarantee. Usage is shared with other workflows. No second manual test is needed.

Without those updates, scheduled workflow records can be skipped before allocating a collector runner. **Actual unattended scheduled acquisition remains unverified** until a genuine scheduled run succeeds with persistence/readback/report evidence. The existing ChatGPT task stays paused. The Site/database, owner records, models and provider keys were not changed; no Site rebuild or redeployment.

Review/remove or regenerate this date-specific cron after31December2026; GitHub cron has no year field. The finite run-number ceiling limits total admissions and the runtime month check stops acquisition after expiry. Do not silently renew or increase limits. Secondary event slots require reviewed official cached event times and a matching free reservation. Runner permissions remain read-only, checkout pinned/no persisted credential, concurrency protected,3minute timeout, redirects rejected.


## Scheduled-run investigation — 2026-12-27

Checked at about06:35UTC(10:35Asia/Muscat), using read-only GitHub APIs:

- Default branch: `main`; workflow448704235 is `active`, present on that branch.
- Current cron: `13 3 27-31 12 *`, valid daily03:13UTC/07:13Muscat within the existing December window.
- Run history contains only successful manual run51988597605 from26December; no scheduled, skipped, failed or queued run exists in the returned complete history(total_count1).
- Original schedule was committed26December18:20:58UTC, before the missed27December03:00UTC slot.
- Cron-change commit `6204626b3fe28df112387a09c60c82496a23ea20` was made27December06:33:25UTC(10:33:25Muscat), **after both03:00 and03:13UTC that day**. It cannot retroactively create the missed morning execution. The next eligible slot is **28December2026,03:13UTC/07:13Muscat**, with best-effort delivery.
- Failure is located before creation of a scheduled run. No job log exists for the missed event; there is no evidence that collector code, Site authentication or its in-job budget checks ran and failed. Job admission failures would be distinguishable from an absent run.
- Exact GitHub scheduler-side cause of the original missing event is **unverified**. [Official schedule documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) describes delays and possible dropped work at heavy load, especially the start of an hour; this is a plausible explanation, not incident-specific proof. Workflow is active and repository activity is recent, so60-day inactivity disablement is not indicated. Repository currently reports public visibility; this investigation did not change visibility.
- Kept the already corrected off-hour cron; no redundant workflow, extra scheduled probe, catch-up dispatch, credential rotation, billing change, Site deployment, limit increase, removal of expiry, or broad research/test repetition.
- Corrected the existing regression assertion still expecting minute0 and the README still showing07:00/claiming the owner's variable update was pending.
- In-memory static checks verify the UTC/Muscat conversion, cutover after today's slot, next future slot, preserved workflow guards and corrected test literal. **Python tests were not executed in this investigation:** the selected Cloud environment reports failed executor configuration. Previous Python passes are not represented as a fresh run.

Next verification: inspect the first genuine `event=schedule` run after28December07:13Muscat (allow GitHub scheduling delay). Only then verify job admission, actual quota use, acquisition, persisted-value readback and bilingual reports. Do not mark unattended operation resolved solely because this configuration is valid. If a second due slot also produces no run, retain this evidence and escalate the scheduler-delivery issue through GitHub support; do not silently add polling/duplicates or rerun the successful manual test. Keep the existing $0additional-spending block, month guard and finite run ceiling unchanged.
