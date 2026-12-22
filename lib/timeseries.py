"""
Time-series analysis utilities.

Planned functions:
  - decompose()   Seasonal cycle + anomaly for monthly series  (O5, E4, S3)
  - trend()       Linear trend with correlated (AR(1)) noise   (O5)
  - detect_steps() Jump/step detection (e.g. GPS offsets)      (E4)
"""

import numpy as np
import pandas as pd


def _decimal_year(index):
    idx = pd.DatetimeIndex(index)
    return np.asarray(idx.year + (idx.day_of_year - 0.5) / (365 + idx.is_leap_year), dtype=float)


def _month_number(index):
    idx = pd.DatetimeIndex(index)
    return np.asarray(idx.year * 12 + idx.month, dtype=float)


def decompose(series):
    """Split a monthly series into its average seasonal cycle and the anomaly.

    The seasonal cycle is the mean of each calendar month after removing a
    straight line, shifted to average zero, so the trend is not mistaken for
    a season when the record starts or ends partway through a year.

    Returns:
        pandas.DataFrame with "value", "seasonal" and "anomaly" columns.

    Implemented in: O5-sea-level-rise
    """
    s = pd.Series(series).dropna()
    t = _decimal_year(s.index)
    detrended = s - np.polyval(np.polyfit(t, s, 1), t)
    by_month = detrended.groupby(s.index.month).mean()
    seasonal = by_month.loc[s.index.month].to_numpy() - by_month.mean()
    return pd.DataFrame({"value": s, "seasonal": seasonal, "anomaly": s - seasonal}, index=s.index)


def _lag1(resid, months):
    """Lag-1 autocorrelation using only pairs exactly one month apart."""
    one = np.diff(months) == 1
    a, b = resid[:-1][one], resid[1:][one]
    return float(np.sum(a * b) / np.sqrt(np.sum(a * a) * np.sum(b * b)))


def _whiten(A, phi, gaps):
    """Turn AR(1) noise into independent noise (Prais-Winsten, allowing gaps).

    Each row after the first becomes (row - phi^gap * previous row), scaled
    by 1 / sqrt(1 - phi^(2 gap)), which is what is left of a month once the
    part predictable from the previous observed month is removed.
    """
    if phi == 0:
        return A
    keep = phi ** gaps
    scale = np.sqrt(1 - keep ** 2)
    rest = (A[1:] - keep.reshape(-1, *[1] * (A.ndim - 1)) * A[:-1]) / scale.reshape(-1, *[1] * (A.ndim - 1))
    return np.concatenate([A[:1], rest])


def trend(series, noise_model="ar1", degree=1, iterations=10):
    """Linear (or quadratic) trend with an honest standard error.

    Args:
        series:      pandas Series with a monthly DatetimeIndex (gaps allowed).
        noise_model: "white" (ordinary least squares) or "ar1" (generalized
                     least squares with noise that remembers last month).
        degree:      1 for a line, 2 to also fit an acceleration.

    Returns:
        dict with "rate" and "rate_se" (series units per year, at the record's
        middle "t0"), "phi", "n", "n_eff" and, for degree 2, "accel" and
        "accel_se" (units per year squared). "predict" evaluates the fit at
        decimal years.

    Implemented in: O5-sea-level-rise
    """
    s = pd.Series(series).dropna()
    y = s.to_numpy(dtype=float)
    t = _decimal_year(s.index)
    months = _month_number(s.index)
    t0 = float(t.mean())
    X = np.vander(t - t0, degree + 1, increasing=True)

    gaps = np.diff(months)
    phi = 0.0
    for _ in range(iterations if noise_model == "ar1" else 1):
        Xw, yw = _whiten(X, phi, gaps), _whiten(y, phi, gaps)
        beta, *_ = np.linalg.lstsq(Xw, yw, rcond=None)
        resid = y - X @ beta
        if noise_model == "ar1":
            phi = max(_lag1(resid, months), 0.0)

    resid_w = yw - Xw @ beta
    sigma2 = float(resid_w @ resid_w) / (len(y) - X.shape[1])
    cov = sigma2 * np.linalg.inv(Xw.T @ Xw)
    out = {
        "rate": float(beta[1]), "rate_se": float(np.sqrt(cov[1, 1])),
        "phi": phi, "n": len(y), "n_eff": len(y) * (1 - phi) / (1 + phi), "t0": t0,
        "predict": lambda years: np.vander(np.asarray(years, dtype=float) - t0,
                                           degree + 1, increasing=True) @ beta,
    }
    if degree == 2:
        out["accel"], out["accel_se"] = 2 * float(beta[2]), 2 * float(np.sqrt(cov[2, 2]))
    return out


def detect_steps(series):
    """Jump/step detection (e.g. GPS offsets).

    Implemented in: E4-san-andreas-gps
    """
    raise NotImplementedError("Implement in E4-san-andreas-gps")
