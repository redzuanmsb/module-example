# triangulator.py
import time
from concurrent.futures import ThreadPoolExecutor

_executor = ThreadPoolExecutor(max_workers=1)
QUEUE_WARNING_THRESHOLD = 5

def _calculate(points):
    # dummy heavy work
    time.sleep(2)
    result = {"centroid": (sum(p[0] for p in points) / len(points),
                           sum(p[1] for p in points) / len(points))}
    return result

def _queue_size():
    return _executor._work_queue.qsize()

def _log_queue_warning(pending):
    if pending > QUEUE_WARNING_THRESHOLD:
        print(
            f"WARNING: triangulator_v1 queue length is high ({pending} pending tasks). "
        )

def submit(points, callback):
    pending = _queue_size()
    _log_queue_warning(pending)
    future = _executor.submit(_calculate, points)
    future.add_done_callback(lambda f: callback(f.result()))

def shutdown():
    _executor.shutdown(wait=True)
