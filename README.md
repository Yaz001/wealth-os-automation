# Economic Data Automation

A deterministic public-data collector with guarded GitHub Actions execution and an optional private ingestion service.

## Structure

- `automation/run.py`: admission checks, bounded requests and orchestration.
- `automation/schedule_plan.py`: finite calendar-based schedule planning.
- `scripts/public-collector.py`: public economic-data collection.
- `tests/`: isolated fixtures for request boundaries and budget controls.

## Configuration

Set `WEALTH_SITE_URL` to the authorized HTTPS service origin through repository configuration. Store the service token using the repository secret `WEALTH_SITE_SERVICE_TOKEN`; do not commit credentials. The workflow also requires the explicit budget/admission variables listed in its job conditions. No cron schedule is enabled by default.

```sh
python3 -m unittest discover -s tests -v
```

Unit tests do not contact the ingestion service or prove a successful live collection. Activation and scheduling are separate operational decisions.
