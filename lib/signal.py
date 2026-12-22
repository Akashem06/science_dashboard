"""
Signal processing utilities. Added project by project.

Planned functions:
  - harmonic_fit()         Least-squares tidal constituent fit  (O3)
  - harmonic_predict()     Reconstruct from fitted constituents (O3)
  - tidal_form_factor()    Semidiurnal vs diurnal classification (O3)
  - find_high_low()        High and low tide times and heights   (O3)
  - bandpass()             Butterworth bandpass filter          (E1)
  - spectrogram()          Short-time Fourier spectrogram       (E5, L2)
  - psd()                  Power spectral density               (O7)
  - cross_correlate()      Normalised cross-correlation         (E5)
  - whiten()               Noise whitening for matched filter   (S6)
  - matched_filter()       Matched filtering                    (S6)
"""

import warnings

import numpy as np
import pandas as pd

# NOAA constituent speeds in degrees per hour.
CONSTITUENTS = {
    "M2": 28.9841042,
    "S2": 30.0000000,
    "N2": 28.4397295,
    "K2": 30.0821373,
    "K1": 15.0410686,
    "O1": 13.9430356,
    "P1": 14.9589314,
    "Q1": 13.3986609,
    "M4": 57.9682084,
    "MS4": 58.9841042,
    "M6": 86.9523127,
}

DEFAULT_EPOCH = pd.Timestamp("2000-01-01", tz="UTC")


def _to_utc(times):
    idx = pd.DatetimeIndex(times)
    return idx.tz_localize("UTC") if idx.tz is None else idx.tz_convert("UTC")


def _hours_since(times, epoch=DEFAULT_EPOCH):
    return np.asarray((_to_utc(times) - epoch) / pd.Timedelta(hours=1), dtype=float)


def _design_matrix(t_hours, speeds):
    omega = np.deg2rad(np.asarray(speeds))[None, :]
    phase = t_hours[:, None] * omega
    cols = [np.ones((len(t_hours), 1))]
    for k in range(omega.shape[1]):
        cols += [np.cos(phase[:, k:k + 1]), np.sin(phase[:, k:k + 1])]
    return np.hstack(cols)


def rayleigh_check(names, duration_hours):
    """Warn about constituent pairs too close in frequency to separate.

    Two constituents are resolvable when their frequency difference exceeds
    1 / duration (the Rayleigh criterion). Returns the list of unresolved pairs.
    """
    unresolved = []
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            df_cph = abs(CONSTITUENTS[a] - CONSTITUENTS[b]) / 360.0
            if df_cph * duration_hours < 1.0:
                unresolved.append((a, b))
    if unresolved:
        warnings.warn(f"Record too short to separate: {unresolved}", stacklevel=2)
    return unresolved


def harmonic_fit(series, times, constituents, epoch=DEFAULT_EPOCH):
    """Least-squares fit of named tidal constituents to a time series.

    Args:
        series:       array-like, observed water levels.
        times:        DatetimeIndex (naive times are treated as UTC).
        constituents: list of constituent names, e.g. ["M2", "S2", "N2"].
        epoch:        reference time for phases.

    Returns:
        dict with "Z0", "epoch", "residual_rms" and "constituents", where
        "constituents" maps name to {"amplitude", "phase_deg", "speed"}.
        Phases are relative to the epoch, not Greenwich phase lags.

    Implemented in: O3-sf-tides
    """
    y = np.asarray(series, dtype=float)
    t = _hours_since(times, epoch)
    ok = np.isfinite(y)
    y, t = y[ok], t[ok]
    rayleigh_check(list(constituents), t.max() - t.min())

    speeds = [CONSTITUENTS[name] for name in constituents]
    A = _design_matrix(t, speeds)
    x, *_ = np.linalg.lstsq(A, y, rcond=None)

    fitted = {}
    for k, name in enumerate(constituents):
        a, b = x[1 + 2 * k], x[2 + 2 * k]
        fitted[name] = {
            "amplitude": float(np.hypot(a, b)),
            "phase_deg": float(np.degrees(np.arctan2(b, a)) % 360),
            "speed": speeds[k],
        }
    resid = y - A @ x
    return {
        "Z0": float(x[0]),
        "epoch": epoch,
        "constituents": fitted,
        "residual_rms": float(np.sqrt(np.mean(resid ** 2))),
    }


def harmonic_predict(fit_result, times):
    """Reconstruct tide from harmonic_fit() output at arbitrary times.

    Args:
        fit_result: dict from harmonic_fit().
        times:      DatetimeIndex (naive times are treated as UTC).

    Returns:
        numpy.ndarray of predicted water levels.

    Implemented in: O3-sf-tides
    """
    t = _hours_since(times, fit_result["epoch"])
    h = np.full(len(t), fit_result["Z0"])
    for c in fit_result["constituents"].values():
        h += c["amplitude"] * np.cos(np.deg2rad(c["speed"] * t - c["phase_deg"]))
    return h


def find_high_low(times, heights, min_change=0.02):
    """High and low tides in a predicted curve.

    A high is only confirmed once the water has dropped min_change (m) below
    it, and a low once it has risen min_change above it, so small wiggles
    from overtides are ignored. Turning points at the very first sample are
    dropped because the curve may have started mid-peak.

    Returns:
        pandas.DataFrame indexed by time with "height" and "type" ("H" or "L").

    Implemented in: O3-sf-tides
    """
    h = np.asarray(heights, dtype=float)
    kept, hi, lo, direction = [], 0, 0, 0
    for i in range(1, len(h)):
        hi = i if h[i] > h[hi] else hi
        lo = i if h[i] < h[lo] else lo
        if direction >= 0 and h[hi] - h[i] > min_change:
            kept.append((hi, "H"))
            direction, lo = -1, i
        elif direction <= 0 and h[i] - h[lo] > min_change:
            kept.append((lo, "L"))
            direction, hi = 1, i
    kept = [(i, k) for i, k in kept if i > 0]
    idx = [i for i, _ in kept]
    return pd.DataFrame({"height": h[idx], "type": [k for _, k in kept]},
                        index=pd.DatetimeIndex(times)[idx].rename("time"))


def tidal_form_factor(fit_result):
    """Form factor F = (K1 + O1) / (M2 + S2) and its tide-type label.

    Labels follow Courtier (1938): below 0.25 semidiurnal, 0.25 to 1.5 mixed
    mainly semidiurnal, 1.5 to 3 mixed mainly diurnal, above 3 diurnal.
    """
    amp = {k: v["amplitude"] for k, v in fit_result["constituents"].items()}
    F = (amp["K1"] + amp["O1"]) / (amp["M2"] + amp["S2"])
    for limit, label in ((0.25, "semidiurnal"), (1.5, "mixed, mainly semidiurnal"),
                         (3.0, "mixed, mainly diurnal")):
        if F < limit:
            return F, label
    return F, "diurnal"
