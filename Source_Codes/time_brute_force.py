import time
from generator import generate_points
from brute_force import brute_force

repeats = 5
for n in range(5, 12):
    pts = generate_points(n, seed=1)
    times = []
    for _ in range(repeats):
        start = time.perf_counter()
        brute_force(pts)
        times.append(time.perf_counter() - start)
    mean = sum(times) / repeats
    print(f"n={n}: mean={mean:.6f} s, min={min(times):.6f} s, max={max(times):.6f} s")