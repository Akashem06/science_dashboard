import warnings

import numpy as np
import pandas as pd
import pytest

from lib.signal import (CONSTITUENTS, find_high_low, harmonic_fit, harmonic_predict,
                        rayleigh_check, tidal_form_factor)

TRUTH = {"M2": (0.58, 210.0), "S2": (0.13, 40.0), "K1": (0.37, 115.0), "O1": (0.23, 300.0)}


def synthetic(days=60, noise=0.02, seed=0):
    times = pd.date_range("2023-01-01", periods=days * 240, freq="6min", tz="UTC")
    t = (times - pd.Timestamp("2000-01-01", tz="UTC")) / pd.Timedelta(hours=1)
    h = np.full(len(t), 1.0)
    for name, (amp, phase) in TRUTH.items():
        h += amp * np.cos(np.deg2rad(CONSTITUENTS[name] * np.asarray(t) - phase))
    return times, h + np.random.default_rng(seed).normal(0, noise, len(t))


def test_fit_recovers_constituents():
    times, h = synthetic()
    fit = harmonic_fit(h, times, list(TRUTH))
    assert fit["Z0"] == pytest.approx(1.0, abs=0.005)
    for name, (amp, phase) in TRUTH.items():
        c = fit["constituents"][name]
        assert c["amplitude"] == pytest.approx(amp, abs=0.005)
        assert (c["phase_deg"] - phase + 180) % 360 - 180 == pytest.approx(0, abs=2)
    assert fit["residual_rms"] == pytest.approx(0.02, abs=0.002)


def test_predict_reproduces_signal():
    times, h = synthetic(noise=0.0)
    fit = harmonic_fit(h, times, list(TRUTH))
    assert np.allclose(harmonic_predict(fit, times), h, atol=1e-6)


def test_fit_ignores_nans():
    times, h = synthetic()
    h[::7] = np.nan
    fit = harmonic_fit(h, times, list(TRUTH))
    assert fit["constituents"]["M2"]["amplitude"] == pytest.approx(0.58, abs=0.005)


def test_rayleigh_flags_k1_p1_over_30_days():
    with pytest.warns(UserWarning):
        assert ("K1", "P1") in rayleigh_check(["K1", "P1"], 30 * 24)


def test_rayleigh_passes_over_a_year():
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        assert rayleigh_check(["K1", "P1"], 365 * 24) == []


def _fit_with(m2, s2, k1, o1):
    amps = {"M2": m2, "S2": s2, "K1": k1, "O1": o1}
    return {"constituents": {k: {"amplitude": v} for k, v in amps.items()}}


@pytest.mark.parametrize("amps,label", [
    ((1.0, 0.3, 0.1, 0.1), "semidiurnal"),
    ((0.55, 0.14, 0.40, 0.27), "mixed, mainly semidiurnal"),
    ((0.2, 0.1, 0.35, 0.3), "mixed, mainly diurnal"),
    ((0.05, 0.02, 0.2, 0.15), "diurnal"),
])
def test_form_factor_labels(amps, label):
    assert tidal_form_factor(_fit_with(*amps))[1] == label


def m2_curve(wiggle=0.0):
    times = pd.date_range("2023-01-01", periods=2 * 24 * 60, freq="min", tz="UTC")
    t = np.arange(len(times)) / 60.0
    h = 0.5 * np.sin(np.deg2rad(CONSTITUENTS["M2"] * t)) + wiggle * np.sin(2 * np.pi * t / 0.2)
    return times, h


def test_high_low_alternate_on_m2():
    times, h = m2_curve()
    events = find_high_low(times, h)
    assert list(events["type"]) == ["H", "L"] * 4
    highs = events[events["type"] == "H"]
    assert highs["height"].to_numpy() == pytest.approx(0.5, abs=1e-3)
    gaps = highs.index.to_series().diff().dropna() / pd.Timedelta(hours=1)
    assert gaps.to_numpy() == pytest.approx(360 / CONSTITUENTS["M2"], abs=0.02)


def test_high_low_ignores_small_wiggles():
    times, h = m2_curve(wiggle=0.005)
    assert list(find_high_low(times, h)["type"]) == ["H", "L"] * 4
