# Direction–Breadth Factor (DBF)

**Direction–Breadth Factor** is an experimental, order-invariant descriptor of
the signed direction and effective magnitude breadth of a periodic PnL series.
It is bounded in `[-1, 1]`, has no hyperparameters, and is intended to be read
with CAGR and path-aware risk measures—not as a universal ranking statistic.

[Read on QINVIA](https://qinvia.com/research/direction-breadth-factor) ·
[Leer en QINVIA](https://qinvia.com/es/research/direction-breadth-factor) ·
[Versión en español](README_ES.md) ·
[English notebook](notebooks/dbf_direction_breadth_factor_en.ipynb) ·
[Spanish notebook](notebooks/dbf_direction_breadth_factor_es.ipynb)

> Technical/Discovery Note 0.1 · Not peer reviewed.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22179928.svg)](https://doi.org/10.5281/zenodo.22179928)

## Definition

For periodic log returns `r_t` and `N` observations:

```text
D±    = Σr_t / Σ|r_t|
J     = (Σ|r_t|)² / (N · Σr_t²)
DBF±  = D± · J
DBF   = |DBF±|
```

`D±` describes signed direction and cancellation. `J` is Jain's index applied
to return magnitudes and equals the effective fraction `N₂/N`. `DBF±` is their
signed product. For an all-zero series, this implementation defines all three
quantities as zero.

With periodic Sharpe `S`, zero risk-free rate, and population standard
deviation, the exact identity is:

```text
DBF± = √J · S / √(1 + S²)
```

Holding `J` fixed, DBF is therefore a bounded monotonic transformation of
Sharpe. Any potential incremental content resides in `J` and has not yet been
validated out of sample.

When periodic variance is exactly zero, Sharpe is undefined. Deterministic
one-direction curves are displayed as `∞`, and the Sharpe–J–DBF identity is
interpreted at that boundary by continuity as variance tends to zero.

## Python

```python
import numpy as np
from qinvia_direction_breadth_factor import dbf

pnls = np.array([120.0, -40.0, 90.0, 35.0])
result = dbf(pnls, initial_capital=100_000.0)

print(result)
```

The result contains `cagr`, `direction`, `breadth`, `dbf_signed`, and `dbf`.
The package also exposes `dbf_returns(log_returns)` when log returns are already
available.

## What DBF does—and does not—describe

DBF describes the observed multiset of periodic contributions:

- sign and net directional efficiency;
- cancellation between positive and negative movements;
- effective magnitude breadth across the selected observational universe.

DBF does **not** measure path order, drawdown, tail risk, absolute economic
severity, persistence, statistical significance, or future alpha. A smooth
−0.05% loss and a smooth −90% loss can both have `DBF± = −1`; CAGR retains the
economic difference.

Frequency, window length, zero-padding, and the choice between daily and
trade-level PnL are part of the estimand and must be declared in advance.

## Research status

This repository establishes a public, reproducible formulation, terminology,
and implementation. It does not contain the future paper's estimator theory,
moment-matched witness, power analysis, dependence-aware inference, or real
out-of-sample panel.

No claim is made that DBF replaces Sharpe, predicts returns, is
manipulation-proof, or is novel in its underlying components. The documented
contribution is the signed synthesis, its terminology, implementation, and
joint interpretation.

Nothing in this repository is investment advice.

## Repository layout

```text
notebooks/     Executed reproducible notebooks
src/           Minimal Python reference implementation
tests/         Algebraic and boundary-condition tests
```

## Reproduce the tests

```bash
python -m pip install -r requirements.txt -r requirements_dev.txt
python -m pytest
```

The notebooks require the additional packages listed in
`requirements_notebook.txt`.

## Citation

Citation metadata is available in [`CITATION.cff`](CITATION.cff). Cite release
`v0.1.1` using [10.5281/zenodo.22179928](https://doi.org/10.5281/zenodo.22179928).
The concept DOI
[10.5281/zenodo.22179927](https://doi.org/10.5281/zenodo.22179927) resolves the
complete version family.

## Licensing

The reference software in `src/` and `tests/` is licensed under the
[MIT License](licenses/mit.txt). The README files, changelog, citation metadata,
and notebooks are licensed under
[CC BY 4.0](licenses/cc_by_4_0.txt). The exact scope is defined in the root
[`LICENSE`](LICENSE) file.

GitHub is the technical record for code, notebooks, tests, and citation
metadata. The long-form editorial editions live on Qinvia. Automated cloud
workflows are intentionally not used; maintainers run verification locally.

