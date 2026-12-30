"""Entanglement rate versus distance: direct link vs repeater chains (Monte Carlo).

Writes results/rates.csv (one row per distance and repeater count) and results/rates.png.

Usage:
    python run_network.py              # about a minute
    python run_network.py --quick      # fewer distances and successes, a few seconds
"""

import argparse
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from src.network import direct_rate_analytic, simulate_rate

SEGMENTS = [1, 2, 4, 8]
ATTEMPTS_PER_S = 1e6
Q_SWAP = 0.5


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--out", type=Path, default=Path("results"))
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    lengths = np.arange(20, 201, 20.0) if not args.quick else np.array([40.0, 120.0])
    n_succ = 2000 if not args.quick else 200
    rng = np.random.default_rng(2026)

    # check: Monte Carlo for the direct link should match attempts * eta(L)
    for L in [40.0, 120.0]:
        mc = simulate_rate(L, 1, attempts_per_s=ATTEMPTS_PER_S, n_successes=20000, rng=rng)
        an = direct_rate_analytic(L, ATTEMPTS_PER_S)
        print(f"check L={L} km: MC {mc:.4g} Hz, analytic {an:.4g} Hz, ratio {mc / an:.4f}")

    rows = []
    for L in lengths:
        for n in SEGMENTS:
            r = simulate_rate(L, n, attempts_per_s=ATTEMPTS_PER_S, q_swap=Q_SWAP,
                              n_successes=n_succ, rng=rng)
            rows.append({"length_km": L, "n_segments": n, "rate_hz": r})
    with (args.out / "rates.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    fig, ax = plt.subplots(figsize=(6, 4.5))
    for n in SEGMENTS:
        sub = [r for r in rows if r["n_segments"] == n]
        ax.semilogy([r["length_km"] for r in sub], [r["rate_hz"] for r in sub], marker="o", ms=4,
                    label=f"{n} segment{'s' if n > 1 else ''}")
    analytic = [direct_rate_analytic(L, ATTEMPTS_PER_S) for L in lengths]
    ax.semilogy(lengths, analytic, ls=":", color="#6B6B6B", lw=1, label="direct, analytic check")
    ax.set_xlabel("total distance (km)")
    ax.set_ylabel("entanglement rate (pairs per second)")
    ax.set_title("Entanglement distribution over lossy fibre")
    ax.grid(True, which="both", alpha=0.3)
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(args.out / "rates.png", dpi=150)
    print(f"Wrote {len(rows)} rows to results/rates.csv and rates.png")


if __name__ == "__main__":
    main()
