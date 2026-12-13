# WEALTH OS — Automation

A Python-based public economic data collector prepared for guarded GitHub Actions execution.

## Repository map

| Path | Purpose |
| --- | --- |
| `automation/run.py` | Guarded runner and service verification |
| `automation/schedule_plan.py` | Finite schedule planning |
| `scripts/public-collector.py` | Public-data collector |
| `.github/workflows/wealth-os.yml` | Actions workflow |
| `tests/test_automation.py` | Fixture-based verification |

## Operational documentation

The existing activation requirements, budget controls and verification status are retained below. This documentation update does not activate a workflow or schedule.


Status: prepared, **not scheduled or operationally verified**. The private Site and its database remain authoritative. Existing ChatGPT automation `Automation_a8672257fd0c81918792c92c0c5e3841` stays paused.

## Authentication and current boundary

Sites officially supports non-interactive private service access with a SIWC bypass bearer in `OAI-Sites-Authorization`. See https://learn.chatgpt.com/docs/sites/data . This credential grants no visitor identity or owner-vault access in this application. The copied collector uses only the existing public-data service routes and BLS; it never reads owner holdings, provider keys or private documents. Reject redirects; never send the Site bearer to BLS or GitHub API.

On 2026-12-10 the connected GitHub integration could read this private repository, workflows and runs, but returned **HTTP403 Resource not accessible by integration** for Actions Secrets public-key, Variables, Actions permissions and account billing usage endpoints. No Site bearer has been transferred to GitHub. No manual workflow dispatch or schedule has been executed. Actual remaining free runner allowance and zero-spending configuration are unverified.

## Secure activation gate

A repository administrator needs supported access to Actions Secrets/Variables and account usage/spending controls. Never paste credentials in chat, source, logs, command arguments or issues. Configure the Site service bearer directly as repository Actions Secret `WEALTH_SITE_SERVICE_TOKEN` through supported secret storage. Use the existing supported service credential, not owner session cookies, provider keys or an exported vault. Rotation replaces the Site token and can affect other consumers; do not rotate unnecessarily.

Confirm a shared **free standard Linux runner** reservation and a hard zero-spending configuration before setting any enabling variables. Public GitHub plan allowances are not proof of this account's remaining entitlement.

Repository Actions variables (not set by this implementation):

| Variable | Required value |
|---|---|
| `WEALTH_FREE_ACTIONS_CONFIRMED` | `true` only after actual account allowance verification |
| `WEALTH_ZERO_SPENDING_CONFIRMED` | `true` only after account hard zero-spending controls verified |
| `WEALTH_SITE_AUTH_CONFIGURED` | `true` only after the secret is stored |
| `WEALTH_BUDGET_MONTH` | Current UTC month `YYYY-MM`, renewed explicitly |
| `WEALTH_RESERVED_FREE_MINUTES` | Confirmed free reservation, 4–300 minutes, shared with other repository workflows |
| `WEALTH_RUN_NUMBER_START` | First admitted workflow run number |
| `WEALTH_RUN_NUMBER_CEILING` | Last admitted run number; range ×4 must fit reserved minutes |

Initially admit **one run only**. Dispatch `wealth-os.yml` once through GitHub Actions. The job must prove external private access, real BLS acquisition, validation, persistence, value readback and bilingual report identity readback. Review sanitized output and full job timestamps; process duration is not billed runner duration. A skipped/failed job is not success. Do not enable scheduling before this actual test passes.

## Schedule after acceptance, not installed yet

Primary intended time: 07:00 Asia/Muscat =03:00 UTC. GitHub cron is best-effort and can be delayed; it is not an exact-time SLA. `automation/schedule_plan.py` generates a finite, date-specific plan from cached official calendar events. Secondary collection is limited to significant CPI/PPI/jobs/GDP/PCE release days, 15 minutes after a published release time, at most once per Muscat day, preserving the server's six-hour cooldown. No fabricated announcement times. The plan does not enable itself.

After manual acceptance, review a bounded monthly schedule, retain job admission guards, and renew confirmed free allowance explicitly. GitHub cron has no year field, so date-specific cron alone is not an expiry control. The month and finite run-number ceiling stop collection; do not leave stale cron indefinitely. No duplicate ChatGPT automation, paid fallback, automatic billing or routine LLM/Codex execution.

## Budgets and actual evidence

Maximum illustrative 31 primaries +31 significant-day secondaries +1 manual test =63 jobs. At a conservative **4 reserved minutes per admitted job** (3-minute job timeout plus rounding/overhead reserve), reserve252 free minutes. The repository cap is300 and must be lowered to confirmed available allowance; unrelated usage is shared. This is a planning reservation, **not a GitHub billing measurement or account guarantee**. No actual runner duration exists until the authorized test can run.

BLS requests use the existing current/previous-year revision overlap, at most one bounded 5xx retry. Atomic server leases, quota enforcement, duplicate prevention and capacity policy remain authoritative. No GoldAPI/FRED/Gemini calls are added. Unchanged data reuses cached reports. Existing free Sites hosting is a separate allowance and does not establish GitHub entitlement.

## Verification

Run `python3 -m unittest discover -s tests -v`. Tests are isolated fixtures, not actual GitHub/Sites/provider execution. `scripts/public-collector.py` is copied unchanged from hosted checkpoint11.14 source `d764111ed811e4276cb1942020a87b875269b338`. Existing application deployment remains `appgdep_6b1ad5455ac8819184d421e3ca2a70f2`; no Site deployment, database migration, owner preference or provider change is required by this prepared repository.

## File review

[Source review and verification](docs/REVIEW.md) · [File inventory](docs/FILES.md)
