# byoe

Prefect flows that Dagster's dogfood `suspended_runs` code location launches as external runs.

| Deployment | Flow | Parameters |
| --- | --- | --- |
| `dogfood-timer/dogfood` | `flows/dogfood_timer.py` | `seconds` (default 120), `fail` (default false), `as_of` (a partition key, logged only) |

The deployment runs on the `dagster-dogfood-managed` work pool (Prefect Managed) in the
`dagster-dogfood` account. To create or update it, log in to that workspace and run
`python deploy.py`. Each run pulls the code from this repo's default branch, so a push changes
the next run without redeploying.
