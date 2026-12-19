"""Deploy the flows to the dagster-dogfood workspace's managed work pool.

Run once, while logged in to that workspace (`prefect cloud login`):

    python deploy.py

The managed pool pulls the flow's code from this repo's default branch at the start of each run.
"""

from prefect import flow

REPO = "https://github.com/clnoll/byoe.git"
WORK_POOL = "dagster-dogfood-managed"

if __name__ == "__main__":
    flow.from_source(source=REPO, entrypoint="flows/dogfood_timer.py:dogfood_timer").deploy(
        name="dogfood", work_pool_name=WORK_POOL
    )
