from __future__ import annotations

import numpy as np
import pytest

from qinvia_direction_breadth_factor import dbf, dbf_returns


INITIAL = 100_000.0


def pnls(log_returns, initial=INITIAL):
    values = np.asarray(log_returns, dtype=float)
    equity = initial * np.exp(np.r_[0.0, np.cumsum(values)])
    return np.diff(equity)


def test_all_zero_convention():
    result = dbf_returns(np.zeros(20))
    assert result == {
        "direction": 0.0,
        "breadth": 0.0,
        "dbf_signed": 0.0,
        "dbf": 0.0,
    }


@pytest.mark.parametrize(("sign", "expected"), [(1.0, 1.0), (-1.0, -1.0)])
def test_smooth_one_direction_limits(sign, expected):
    result = dbf_returns(np.full(252, sign * 0.001))
    assert result["direction"] == pytest.approx(expected)
    assert result["breadth"] == pytest.approx(1.0)
    assert result["dbf_signed"] == pytest.approx(expected)


@pytest.mark.parametrize(("sign", "expected"), [(1.0, 1.0), (-1.0, -1.0)])
def test_single_impulse_has_minimum_breadth(sign, expected):
    values = np.zeros(50)
    values[17] = sign * 0.20
    result = dbf_returns(values)
    assert result["direction"] == pytest.approx(expected)
    assert result["breadth"] == pytest.approx(1.0 / 50)
    assert result["dbf_signed"] == pytest.approx(expected / 50)


def test_exact_cancellation():
    result = dbf_returns(np.tile([0.01, -0.01], 20))
    assert result["direction"] == pytest.approx(0.0)
    assert result["breadth"] == pytest.approx(1.0)
    assert result["dbf_signed"] == pytest.approx(0.0)


def test_order_invariance():
    values = np.array([0.04, -0.03, 0.01, 0.0, 0.02, -0.01])
    permuted = values[[5, 2, 0, 4, 1, 3]]
    assert dbf_returns(values) == pytest.approx(dbf_returns(permuted))


def test_positive_scale_invariance_and_negative_scale_sign():
    values = np.array([0.04, -0.03, 0.01, 0.02])
    base = dbf_returns(values)
    scaled = dbf_returns(37.0 * values)
    reflected = dbf_returns(-values)
    assert base == pytest.approx(scaled)
    assert reflected["dbf_signed"] == pytest.approx(-base["dbf_signed"])
    assert reflected["dbf"] == pytest.approx(base["dbf"])


def test_zero_padding_is_part_of_the_estimand():
    active = np.full(12, 0.01)
    padded = np.r_[active, np.zeros(240)]
    result = dbf_returns(padded)
    assert result["direction"] == pytest.approx(1.0)
    assert result["breadth"] == pytest.approx(12.0 / 252)
    assert result["dbf_signed"] == pytest.approx(12.0 / 252)


def test_cagr_preserves_severity_that_dbf_does_not():
    tiny = dbf(pnls(np.full(252, np.log(0.9995) / 252)), INITIAL)
    severe = dbf(pnls(np.full(252, np.log(0.10) / 252)), INITIAL)
    assert tiny["dbf_signed"] == pytest.approx(-1.0)
    assert severe["dbf_signed"] == pytest.approx(-1.0)
    assert severe["cagr"] < tiny["cagr"] < 0.0


def test_monetary_scale_invariance():
    values = np.array([200.0, -50.0, 110.0, 40.0, -15.0, 75.0])
    base = dbf(values, INITIAL)
    scaled = dbf(37.0 * values, 37.0 * INITIAL)
    assert base == pytest.approx(scaled)


@pytest.mark.parametrize(
    "values",
    [[], [1.0, np.nan], [[1.0, 2.0], [3.0, 4.0]]],
)
def test_invalid_arrays_raise(values):
    with pytest.raises(ValueError):
        dbf_returns(values)


def test_non_positive_equity_raises():
    with pytest.raises(ValueError, match="equity"):
        dbf([-60_000.0, -50_000.0], INITIAL)


@pytest.mark.parametrize("periods_per_year", [0.0, -1.0, np.nan, np.inf])
def test_invalid_frequency_raises(periods_per_year):
    with pytest.raises(ValueError, match="periods_per_year"):
        dbf([1.0, 2.0], INITIAL, periods_per_year=periods_per_year)

