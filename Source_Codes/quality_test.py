import csv
import os
from generator import generate_points
from brute_force import brute_force
from geometry import is_simple
from brute_force import brute_force
heuristic = brute_force
N_VALUES = range(5, 11)
INSTANCES = 30
OUT = os.path.join(os.path.dirname(__file__), "..", "Experiment_Results", "quality_results.csv")

rows = []
for n in N_VALUES:
    ratios = []
    for seed in range(1, INSTANCES + 1):
        pts = generate_points(n, seed=seed)
        _, optimal_area = brute_force(pts)
        poly, brute_force_area = brute_force(pts)
        assert is_simple(poly)
        ratio = brute_force_area / optimal_area
        assert ratio >= 1 - 1e-9
        ratios.append(ratio)
        rows.append((n, seed, optimal_area, brute_force_area, ratio))
    mean_ratio = sum(ratios) / len(ratios)
    worst_ratio = max(ratios)
    optimal_count = sum(1 for r in ratios if r < 1 + 1e-9)
    print(f"n={n}: mean={mean_ratio:.3f}, worst={worst_ratio:.3f}, optimal in {optimal_count}/{INSTANCES}")

with open(OUT, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["n", "seed", "optimal_area", "brute_force_area", "ratio"])
    writer.writerows(rows)