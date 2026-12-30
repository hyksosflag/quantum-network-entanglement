import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.network import direct_rate_analytic, eta, simulate_rate


def test_zero_length_is_lossless():
    assert eta(0.0) == pytest.approx(1.0)


def test_transmittance_is_ten_db_per_fifty_km_at_point_two():
    # 0.2 dB/km over 50 km is 10 dB, a transmittance of 0.1
    assert eta(50.0) == pytest.approx(0.1)


def test_direct_monte_carlo_matches_analytic_rate():
    rng = np.random.default_rng(1)
    mc = simulate_rate(40.0, 1, attempts_per_s=1e6, n_successes=20000, rng=rng)
    an = direct_rate_analytic(40.0, 1e6)
    assert mc == pytest.approx(an, rel=0.05)


def test_repeater_count_must_be_a_power_of_two():
    with pytest.raises(ValueError):
        simulate_rate(100.0, 3, rng=np.random.default_rng(0))
