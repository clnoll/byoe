"""A Prefect flow for Dagster's dogfood `suspended_runs` code location.

It waits `seconds`, then finishes, or raises if `fail` is set, so a Dagster run that launched it
suspends, resumes when it ends, and materializes or fails. `as_of` is the partition key a
one-partition Dagster run passes; the flow only logs it.
"""

import time

from prefect import flow, get_run_logger


@flow(name="dogfood-timer")
def dogfood_timer(seconds: int = 120, fail: bool = False, as_of: str | None = None) -> dict:
    logger = get_run_logger()
    logger.info(f"Waiting {seconds}s for partition {as_of}" if as_of else f"Waiting {seconds}s")
    time.sleep(seconds)
    if fail:
        raise RuntimeError("Failed because the run asked for fail=True")
    return {"seconds": seconds, "as_of": as_of}
