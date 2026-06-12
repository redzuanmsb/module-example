# main.py
import time
import queue
from services import triangulator_v1, triangulator_v2
import calculator


result_queue = queue.Queue()

def on_result(result):
    result_queue.put(("v1", result))

def on_result_v2(result):
    result_queue.put(("v2", result))

points = [(0,0), (4,0), (2,3)]
triangulator_v1.submit(points, on_result)

triangulator_v2_instance = triangulator_v2.Triangulator(max_workers=2)
triangulator_v2_instance.submit(points, on_result_v2)

i = 0
try:
    while True:
        # drain all pending results without blocking
        while True:
            try:
                source, result = result_queue.get_nowait()
                print(f"[main loop] got result from {source}: {result}")
            except queue.Empty:
                break

        print(f"  main doing stuff... {i}")
        i += 1
        time.sleep(1)
        
        # simulate new input data/operation every 5s
        if i % 5 == 0:
            area = calculator.calc_area_of_circle(i)
            pi = calculator.get_pi()
            print(f"  calculated area of circle with radius {i}: {area} (using PI={pi})")

            new_points = [(p[0]+1, p[1]+1) for p in points]
            print(f"  submitting new triangulation task with points: {new_points}")
            triangulator_v1.submit(new_points, on_result)
            triangulator_v2_instance.submit(new_points, on_result_v2)
except KeyboardInterrupt:
    print("\nmain interrupted, shutting down...")
    triangulator_v1.shutdown()
    triangulator_v2_instance.shutdown()

print("main done")