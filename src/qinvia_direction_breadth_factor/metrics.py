"""Reference implementation of the signed Direction–Breadth Factor.

DBF is an order-invariant historical descriptor. It is not a forecast, a tail
risk measure, or a realizable risk-adjusted return.
"""

from __future__ import annotations

from collections.abc import Iterable

import numpy as np
from numpy.typing import NDArray


ArrayLike1D = Iterable[float] | NDArray[np.floating]


def _vector(values: ArrayLike1D, name: str) -> NDArray[np.float64]:
    array = np.asarray(values, dtype=float)
    if array.ndim != 1 or array.size == 0 or not np.all(np.isfinite(array)):
        raise ValueError(f"{name} must be a finite non-empty one-dimensional array")
    return array


def dbf_returns(log_returns: ArrayLike1D) -> dict[str, float]:
    """Calculate DBF components directly from periodic log returns.

    Returns signed direction ``D±``, Jain magnitude breadth ``J``, signed DBF,
    and its unsigned magnitude. The all-zero series is defined as zero for all
    four outputs.
    """
    returns = _vector(log_returns, "log_returns")
    l1 = float(np.sum(np.abs(returns)))
    l2 = float(np.sum(returns**2))

    if l2 == 0.0:
        direction = breadth = signed = 0.0
    else:
        direction = float(np.sum(returns) / l1)
        breadth = float(np.clip(l1**2 / (returns.size * l2), 0.0, 1.0))
        signed = float(np.clip(direction * breadth, -1.0, 1.0))

    return {
        "direction": direction,
        "breadth": breadth,
        "dbf_signed": signed,
        "dbf": abs(signed),
    }


def dbf(
    pnls: ArrayLike1D,
    initial_capital: float,
    periods_per_year: float = 252,
) -> dict[str, float]:
    """Calculate CAGR and DBF from periodic monetary PnLs.

    ``initial_capital`` converts monetary PnL into a strictly positive equity
    curve and periodic log returns. Frequency and inactive observations are
    part of the estimand and should be fixed before analysis.
    """
    pnl = _vector(pnls, "pnls")
    if not np.isfinite(initial_capital) or initial_capital <= 0:
        raise ValueError("initial_capital must be finite and strictly positive")
    if not np.isfinite(periods_per_year) or periods_per_year <= 0:
        raise ValueError("periods_per_year must be finite and strictly positive")

    equity = float(initial_capital) + np.r_[0.0, np.cumsum(pnl)]
    if np.any(equity <= 0):
        raise ValueError("equity must remain strictly positive")

    log_returns = np.diff(np.log(equity))
    result = dbf_returns(log_returns)
    result["cagr"] = float(
        (equity[-1] / equity[0]) ** (periods_per_year / pnl.size) - 1.0
    )
    return {
        "cagr": result["cagr"],
        "direction": result["direction"],
        "breadth": result["breadth"],
        "dbf_signed": result["dbf_signed"],
        "dbf": result["dbf"],
    }

