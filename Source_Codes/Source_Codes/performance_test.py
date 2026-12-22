"""Running time of the heuristic (Section 5).
python performance_test.py          -> random points
python performance_test.py worst    -> worst-case family (k^2, (-1)^k * k)"""
import csv
import os
import statistics
import sys
import time
from generator import generate_points
from heuristic import heuristic

RUNS = 30
T_VALUE = 1.699  # Student t, 90% confidence (two-sided), RUNS - 1 = 29 degrees of freedom
RESULTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Experiment_Results")


def random_instance(n, run):
    return generate_points(n, seed=run)


def worst_case_instance(n, run):
    return [(k * k, (-1) ** k * k) for k in range(1, n + 1)]


def measure(sizes, make_instance, name):
    raw_path = os.path.join(RESULTS, name + "_raw.csv")
    summary_path = os.path.join(RESULTS, name + "_summary.csv")
    with open(raw_path, "w", newline="") as f1, open(summary_path, "w", newline="") as f2:
        raw = csv.writer(f1)
        summary = csv.writer(f2)
        raw.writerow(["n", "run", "seconds"])
        summary.writerow(["n", "runs", "mean_s", "stdev_s", "std_error_s", "ci_low_s", "ci_high_s", "b_over_a"])
        for n in sizes:
            times = []
            for run in range(1, RUNS + 1):
                pts = make_instance(n, run)
                start = time.perf_counter()
                heuristic(pts)
                times.append(time.perf_counter() - start)
                raw.writerow([n, run, times[-1]])
            a = statistics.mean(times)
            sd = statistics.stdev(times)
            se = sd / RUNS ** 0.5
            b = T_VALUE * se
            summary.writerow([n, RUNS, a, sd, se, a - b, a + b, b / a])
            f1.flush()
            f2.flush()
            print(f"n={n}: mean={a:.6f} s, 90% CI=[{a - b:.6f}, {a + b:.6f}], b/a={b / a:.4f}", flush=True)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "worst":
        measure([25, 50, 100, 200, 400], worst_case_instance, "performance_worst_case")
    else:
        measure([10, 20, 50, 100, 200, 400, 800, 1600, 3200], random_instance, "performance_random")
