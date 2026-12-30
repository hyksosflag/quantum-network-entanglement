"""Monte Carlo of entanglement distribution over a lossy fibre link, with and without repeaters.

Idealised model (stated in REPORT.md):
- Each elementary link of length L_seg succeeds per attempt with probability
  eta(L_seg) = 10^(-alpha * L_seg / 10), the fibre transmittance (alpha in dB/km).
- Elementary links are attempted in parallel; a round waits for the slowest link.
- Entanglement swapping at each of log2(n) tree levels succeeds with probability q.
  A failed round restarts (no quantum memory, so no decoherence and no cutoff).
- Attempts happen at a fixed clock rate (attempts_per_s).

This is a photon-loss abstraction. It does not model superconducting circuits or
microwave-optical transduction.
"""

import numpy as np


def eta(length_km: float, alpha_db_per_km: float = 0.2) -> float:
    """Fibre transmittance over a length in km."""
    return 10.0 ** (-alpha_db_per_km * length_km / 10.0)


def direct_rate_analytic(length_km: float, attempts_per_s: float = 1e6,
                         alpha_db_per_km: float = 0.2) -> float:
    """Rate of a single-link, no-repeater distribution: attempts * transmittance."""
    return attempts_per_s * eta(length_km, alpha_db_per_km)


def simulate_rate(length_km: float, n_segments: int, *, attempts_per_s: float = 1e6,
                  q_swap: float = 0.5, n_successes: int = 2000, alpha_db_per_km: float = 0.2,
                  rng: np.random.Generator) -> float:
    """Monte Carlo estimate of end-to-end entanglement rate (successes per second)."""
    if n_segments < 1 or (n_segments & (n_segments - 1)) != 0:
        raise ValueError("n_segments must be a power of two")
    seg_len = length_km / n_segments
    p_seg = eta(seg_len, alpha_db_per_km)
    levels = int(np.log2(n_segments))
    p_round = q_swap ** levels

    # number of rounds needed for each success: geometric with success p_round
    rounds_per_success = rng.geometric(p_round, size=n_successes)
    total_rounds = int(rounds_per_success.sum())

    # each round: all segments attempted in parallel until each succeeds; wait for the slowest
    if n_segments == 1:
        attempts_per_round = rng.geometric(p_seg, size=total_rounds)
    else:
        draws = rng.geometric(p_seg, size=(total_rounds, n_segments))
        attempts_per_round = draws.max(axis=1)

    total_time = attempts_per_round.sum() / attempts_per_s
    return n_successes / total_time

