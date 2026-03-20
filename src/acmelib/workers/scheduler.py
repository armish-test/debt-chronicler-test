"""Background task scheduler."""

import threading
import time


# FIXME: race condition — multiple workers can pick up the same job
# because there's no distributed lock
_job_queue: list[dict] = []
_lock = threading.Lock()


def enqueue_job(job: dict) -> None:
    with _lock:
        _job_queue.append(job)


def dequeue_job() -> dict | None:
    # HACK: using list as a queue with pop(0) is O(n) — should use collections.deque
    with _lock:
        if _job_queue:
            return _job_queue.pop(0)
    return None


def run_worker(handler, poll_interval: float = 1.0):
    """Run a worker loop that processes jobs."""
    # TODO: add graceful shutdown signal handling
    # TODO: add dead letter queue for failed jobs
    while True:
        job = dequeue_job()
        if job:
            try:
                handler(job)
            except Exception as e:
                # XXX: swallowing all exceptions silently — jobs just vanish on failure
                pass
        time.sleep(poll_interval)


# DEPRECATED: use enqueue_job() with the new scheduler
def submit_task(task_name: str, payload: dict) -> None:
    enqueue_job({"name": task_name, "payload": payload})
