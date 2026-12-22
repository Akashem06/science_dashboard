import numpy as np
import pandas as pd
import pytest

from lib.timeseries import decompose, trend

MONTHS = pd.date_range("1950-01-01", periods=600, freq="MS")


def ar1_noise(n, phi, sigma, rng):
    e = np.zeros(n)
    w = rng.normal(0, sigma, n)
    e[0] = w[0] / np.sqrt(1 - phi ** 2)
    for i in range(1, n):
        e[i] = phi * e[i - 1] + w[i]
    return e


def synthetic(rate=0.002, phi=0.6, sigma=0.03, seed=0):
    rng = np.random.default_rng(seed)
    years = np.arange(len(MONTHS)) / 12
    return pd.Series(rate * years + ar1_noise(len(MONTHS), phi, sigma, rng), index=MONTHS)


def test_trend_recovers_rate_and_phi():
    fit = trend(synthetic())
    assert fit["rate"] == pytest.approx(0.002, abs=0.0005)
    assert fit["phi"] == pytest.approx(0.6, abs=0.08)
    assert fit["n_eff"] < fit["n"] / 3


def test_white_noise_error_is_too_small_ar1_is_honest():
    # The real spread of fitted rates across many records, against what each method claims
    fits = [(trend(synthetic(seed=s), "white"), trend(synthetic(seed=s))) for s in range(200)]
    spread = np.std([a["rate"] for _, a in fits])
    claimed_white = np.mean([w["rate_se"] for w, _ in fits])
    claimed_ar1 = np.mean([a["rate_se"] for _, a in fits])
    assert claimed_white < 0.6 * spread
    assert claimed_ar1 == pytest.approx(spread, rel=0.2)


def test_trend_handles_gaps():
    s = synthetic().drop(MONTHS[100:160])
    assert trend(s)["rate"] == pytest.approx(0.002, abs=0.0006)


def test_quadratic_finds_acceleration():
    years = np.arange(len(MONTHS)) / 12
    s = pd.Series(0.001 * years + 0.5 * 0.0001 * years ** 2, index=MONTHS)
    fit = trend(s, "white", degree=2)
    assert fit["accel"] == pytest.approx(0.0001, rel=0.01)


def test_decompose_removes_annual_cycle():
    years = np.arange(len(MONTHS)) / 12
    s = pd.Series(0.002 * years + 0.1 * np.cos(2 * np.pi * years), index=MONTHS)
    d = decompose(s)
    assert abs(d["seasonal"].mean()) < 1e-9
    assert np.allclose(d["anomaly"], 0.002 * years + d["anomaly"].iloc[0], atol=1e-3)
