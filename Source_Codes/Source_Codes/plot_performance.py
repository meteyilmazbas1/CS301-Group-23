"""Log-log plot and fitted lines for the results of performance_test.py (needs numpy and matplotlib)."""
import csv
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RESULTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Experiment_Results")


def load(name):
    with open(os.path.join(RESULTS, name + "_summary.csv")) as f:
        rows = list(csv.DictReader(f))
    n = np.array([int(r["n"]) for r in rows])
    mean = np.array([float(r["mean_s"]) for r in rows])
    half = np.array([float(r["ci_high_s"]) for r in rows]) - mean
    return n, mean, half


def fit(n, t):
    "Least-squares line log10(t) = slope * log10(n) + c. Returns slope, 10^c, R^2."
    x, y = np.log10(n), np.log10(t)
    slope, c = np.polyfit(x, y, 1)
    residual = y - (slope * x + c)
    r2 = 1 - (residual ** 2).sum() / ((y - y.mean()) ** 2).sum()
    return slope, 10 ** c, r2


if __name__ == "__main__":
    fig, ax = plt.subplots(figsize=(6.6, 4.2))
    series = [("performance_random", "random points", "#257de0", "o"),
              ("performance_worst_case", "worst-case family", "#f47230", "s")]
    for name, label, color, marker in series:
        n, mean, half = load(name)
        slope, c, r2 = fit(n, mean)
        print(f"{label}: T(n) = {c:.3e} * n^{slope:.3f}, R^2 = {r2:.4f}")
        ax.plot(n, c * n ** slope, color=color, lw=2)
        ax.errorbar(n, mean, yerr=half, fmt=marker, color=color, ms=7, capsize=3, mec="white",
                    label=f"{label}: slope {slope:.2f}")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("number of points n (log scale)")
    ax.set_ylabel("mean running time in seconds (log scale)")
    ax.grid(True, color="#e6e6e3", lw=0.8)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(frameon=False, loc="upper left")
    fig.tight_layout()
    fig.savefig(os.path.join(RESULTS, "performance_plot.png"), dpi=200)
