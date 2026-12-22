import pandas as pd

from lib.io import _month_chunks, _parse_monthly, _parse_uhslc


def test_single_month():
    assert _month_chunks("2023-03-10", "2023-03-20") == [
        (pd.Timestamp("2023-03-01"), pd.Timestamp("2023-03-31"))]


def test_spans_year_boundary():
    chunks = _month_chunks("2023-12-15", "2024-01-02")
    assert [a for a, _ in chunks] == [pd.Timestamp("2023-12-01"), pd.Timestamp("2024-01-01")]


def test_leap_february():
    assert _month_chunks("2024-02-01", "2024-02-29")[0][1] == pd.Timestamp("2024-02-29")


def test_full_year_is_twelve_months():
    assert len(_month_chunks("2023-01-01", "2023-12-31")) == 12


def test_parse_uhslc_converts_and_drops_missing():
    raw = pd.DataFrame([[2023, 1, 1, 0, 1500], [2023, 1, 1, 1, -32767], [2023, 1, 1, 2, 1250]])
    df = _parse_uhslc(raw)
    assert list(df["water_level"]) == [1.5, 1.25]
    assert df.index[1] == pd.Timestamp("2023-01-01 02:00", tz="UTC")


def test_parse_monthly_drops_blank_months_and_flags_inferred():
    raw = pd.DataFrame({"Year": [1854, 1854, 1854], "Month": [7, 8, 9],
                        "MSL": [0.781, None, 0.811], "Inferred": [0, 0, 1]})
    df = _parse_monthly(raw)
    assert list(df["msl"]) == [0.781, 0.811]
    assert list(df["inferred"]) == [False, True]
    assert df.index[1] == pd.Timestamp("1854-09-01")
