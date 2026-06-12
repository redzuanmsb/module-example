# triangulator_v2.py
import time
from concurrent.futures import ThreadPoolExecutor

class Triangulator:
    def __init__(self, max_workers=1, queue_warning_threshold=5):
        self._executor = ThreadPoolExecutor(max_workers=max_workers)
        self.last_result = None
        self._queue_warning_threshold = queue_warning_threshold

    def _calculate(self, points):
        # dummy heavy work
        time.sleep(2)
        result = {"centroid": (sum(p[0] for p in points) / len(points),
                               sum(p[1] for p in points) / len(points))}
        return result

    def _queue_size(self):
        return self._executor._work_queue.qsize()

    def _log_queue_warning(self, pending):
        if pending > self._queue_warning_threshold:
            print(
                f"WARNING: Triangulator queue length is high ({pending} pending tasks). "
            )

    def submit(self, points, callback=None):
        pending = self._queue_size()
        self._log_queue_warning(pending)
        future = self._executor.submit(self._calculate, points)
        if callback:
            future.add_done_callback(lambda f: callback(f.result()))
        return future # not needed for this example, but could be useful for caller to track/inspect the future

    def shutdown(self):
        self._executor.shutdown(wait=True)
