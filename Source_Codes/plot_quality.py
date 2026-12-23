"""Plot of the results of quality_test.py (needs matplotlib)."""
import csv
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RESULTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Experiment_Results")

ratios = {}
with open(os.path.join(RESULTS, "quality_results.csv")) as f:
    for row in csv.DictReader(f):
        ratios.setdefault(int(row["n"]), []).append(float(row["ratio"]))

sizes = sorted(ratios)
means = [sum(ratios[n]) / len(ratios[n]) for n in sizes]
fig, ax = plt.subplots(figsize=(6.6, 3.6))
for n in sizes:
    count = len(ratios[n])
    xs = [n - 0.18 + 0.36 * i / (count - 1) for i in range(count)]
    ax.plot(xs, ratios[n], "o", color="#257de0", ms=5, alpha=0.45, mec="none",
            label="one instance" if n == sizes[0] else None)
ax.plot(sizes, means, "-D", color="#f47230", lw=2, ms=7, mec="white", label="mean of 30 instances")
ax.set_xlabel("number of points n")
ax.set_ylabel("heuristic area / optimal area")
ax.set_ylim(0.85, None)
ax.grid(True, axis="y", color="#e6e6e3", lw=0.8)
ax.set_axisbelow(True)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.legend(frameon=False, loc="upper right")
fig.tight_layout()
fig.savefig(os.path.join(RESULTS, "quality_plot.png"), dpi=200)
