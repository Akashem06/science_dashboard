"""
Data loading utilities. Added project by project.

Planned loaders:
  - load_coops_tides()     NOAA CO-OPS tide gauge  (O3)
  - load_uhslc_hourly()    UHSLC global tide gauge (O3)
  - load_coops_predictions() NOAA high/low tide table (O3)
  - load_coops_monthly()   NOAA monthly mean sea level (O5)
  - load_noaa_trends()     NOAA published sea-level trends (O5)
  - load_isd_station()     NOAA ISD weather station (A1)
  - load_netcdf_grid()     Generic NetCDF grid      (A1)
  - load_iris_waveform()   Seismic waveform         (E1)
  - load_usgs_catalog()    Earthquake catalog       (E2)
  - load_oisst()           SST gridded data         (O1, O4)
"""

import json
import time
from pathlib import Path
from urllib.request import urlopen

import pandas as pd

CACHE_DIR = Path(__file__).resolve().parents[1] / "data" / "cache"
COOPS_URL = "https://api.tidesandcurrents.noaa.gov/api/prod/datagetter"
UHSLC_URL = "https://uhslc.soest.hawaii.edu/data/csv/fast/hourly/h{:03d}.csv"
UHSLC_MISSING = -32767
TRENDS_URL = "https://api.tidesandcurrents.noaa.gov/dpapi/prod/webapi/product/sealvltrends.json?affil=US"
INCH_PER_DECADE = 2.54  # in mm/yr


def _needs_fetch(path, max_age_days):
    """True when the cache file is missing or older than max_age_days."""
    return not path.exists() or time.time() - path.stat().st_mtime > max_age_days * 86400


def _month_chunks(begin, end):
    """Calendar months covering [begin, end], as (first_day, last_day) pairs."""
    starts = pd.date_range(pd.Timestamp(begin).to_period("M").to_timestamp(),
                           pd.Timestamp(end), freq="MS")
    return [(s, s + pd.offsets.MonthEnd(0)) for s in starts]


def _coops_url(station, first, last, product="water_level", **extra):
    params = {
        "product": product, "application": "python-client",
        "begin_date": first.strftime("%Y%m%d"), "end_date": last.strftime("%Y%m%d"),
        "datum": "MLLW", "station": station, "time_zone": "gmt",
        "units": "metric", "format": "csv", **extra,
    }
    return COOPS_URL + "?" + "&".join(f"{k}={v}" for k, v in params.items())


def _read_coops(url, column, label):
    raw = pd.read_csv(url)
    raw.columns = raw.columns.str.strip()
    if column not in raw.columns:
        raise ValueError(f"CO-OPS error for {label}: {raw.columns[0]}")
    return raw


def _fetch_month(station, first, last, cache_dir):
    # The current month is still filling up, so only finished months are cached
    finished = last < pd.Timestamp.now().normalize()
    path = Path(cache_dir) / f"coops_{station}_{first:%Y%m}.csv"
    if path.exists():
        return pd.read_csv(path, parse_dates=["Date Time"])
    raw = _read_coops(_coops_url(station, first, last), "Water Level", f"{station} {first:%Y-%m}")
    raw = raw[["Date Time", "Water Level"]]
    if finished:
        path.parent.mkdir(parents=True, exist_ok=True)
        raw.to_csv(path, index=False)
    return raw.assign(**{"Date Time": pd.to_datetime(raw["Date Time"])})


def load_coops_tides(station: str, begin: str, end: str, cache_dir=CACHE_DIR):
    """Fetch 6-minute water-level data from NOAA CO-OPS, cached by month.

    Args:
        station:   CO-OPS station ID, e.g. "9414290" for San Francisco.
        begin:     Start date, "YYYY-MM-DD".
        end:       End date, "YYYY-MM-DD" (inclusive).
        cache_dir: Where monthly CSVs are stored.

    Returns:
        pandas.DataFrame with UTC DatetimeIndex and column "water_level" in
        meters above MLLW. Missing samples are dropped.

    Implemented in: O3-sf-tides
    """
    frames = [_fetch_month(station, a, b, cache_dir) for a, b in _month_chunks(begin, end)]
    df = (pd.concat(frames)
            .rename(columns={"Date Time": "time", "Water Level": "water_level"})
            .dropna(subset=["water_level"])
            .set_index("time")
            .sort_index())
    df = df[~df.index.duplicated()]
    df.index = df.index.tz_localize("UTC")
    stop = pd.Timestamp(end, tz="UTC") + pd.Timedelta(days=1)
    return df[(df.index >= pd.Timestamp(begin, tz="UTC")) & (df.index < stop)]


def load_coops_predictions(station: str, begin: str, end: str):
    """Fetch NOAA's official high and low tide predictions (Not cached).

    Args:
        station: CO-OPS station ID.
        begin:   Start date, "YYYY-MM-DD".
        end:     End date, "YYYY-MM-DD" (inclusive).

    Returns:
        pandas.DataFrame with UTC DatetimeIndex, "height" in meters above
        MLLW and "type" ("H" or "L").

    Implemented in: O3-sf-tides
    """
    url = _coops_url(station, pd.Timestamp(begin), pd.Timestamp(end),
                     product="predictions", interval="hilo")
    raw = _read_coops(url, "Prediction", f"{station} predictions")
    index = pd.DatetimeIndex(pd.to_datetime(raw["Date Time"]), tz="UTC", name="time")
    return pd.DataFrame({"height": raw["Prediction"].to_numpy(),
                         "type": raw["Type"].str.strip().to_numpy()}, index=index)


def _parse_uhslc(raw):
    """UHSLC rows of (year, month, day, hour, mm) to a UTC water_level series in m."""
    raw = raw.set_axis(["year", "month", "day", "hour", "mm"], axis=1)
    raw = raw[raw["mm"] != UHSLC_MISSING]
    index = pd.DatetimeIndex(pd.to_datetime(raw[["year", "month", "day", "hour"]]), tz="UTC")
    df = pd.DataFrame({"water_level": raw["mm"].to_numpy() / 1000.0}, index=index)
    return df[~df.index.duplicated()].sort_index()


def load_uhslc_hourly(station_id: int, begin: str, end: str, cache_dir=CACHE_DIR,
                      max_age_days=30):
    """Fetch hourly fast-delivery sea level from the UHSLC, cached per station.

    Args:
        station_id:   UHSLC station number, e.g. 124 for Chittagong.
        begin:        Start date, "YYYY-MM-DD".
        end:          End date, "YYYY-MM-DD" (inclusive).
        cache_dir:    Where the station CSV is stored.
        max_age_days: Re-download the station file once the cache is older than this.

    Returns:
        pandas.DataFrame with UTC DatetimeIndex and column "water_level" in
        meters above the gauge's own zero (not MLLW). Missing hours are dropped.

    Implemented in: O3-sf-tides
    """
    path = Path(cache_dir) / f"uhslc_h{station_id:03d}.csv"
    if _needs_fetch(path, max_age_days):
        path.parent.mkdir(parents=True, exist_ok=True)
        pd.read_csv(UHSLC_URL.format(station_id), header=None).to_csv(path, index=False, header=False)
    df = _parse_uhslc(pd.read_csv(path, header=None))
    stop = pd.Timestamp(end, tz="UTC") + pd.Timedelta(days=1)
    return df[(df.index >= pd.Timestamp(begin, tz="UTC")) & (df.index < stop)]


def _parse_monthly(raw):
    """CO-OPS monthly_mean rows to "msl" and "inferred" indexed by month start."""
    raw = raw.dropna(subset=["MSL"])
    index = pd.DatetimeIndex(pd.to_datetime(dict(year=raw["Year"], month=raw["Month"], day=1)), name="time")
    return pd.DataFrame({"msl": raw["MSL"].to_numpy(dtype=float),
                         "inferred": raw["Inferred"].to_numpy() == 1}, index=index)


def load_coops_monthly(station: str, cache_dir=CACHE_DIR, max_age_days=30):
    """Fetch a station's full record of monthly mean sea level from NOAA CO-OPS.

    Args:
        station:      CO-OPS station ID, e.g. "9414290" for San Francisco.
        cache_dir:    Where the station CSV is stored.
        max_age_days: Re-download once the cache is older than this.

    Returns:
        pandas.DataFrame indexed by month start with "msl" in meters (above
        MLLW, or the station datum where MLLW is not defined) and "inferred"
        (True where NOAA filled the month in). Missing months are dropped.

    Implemented in: O5-sea-level-rise
    """
    path = Path(cache_dir) / f"coops_monthly_{station}.csv"
    if _needs_fetch(path, max_age_days):
        first, last = pd.Timestamp("1850-01-01"), pd.Timestamp.now()
        try:
            raw = _read_coops(_coops_url(station, first, last, product="monthly_mean"), "MSL", station)
        except ValueError:
            raw = _read_coops(_coops_url(station, first, last, product="monthly_mean", datum="STND"),
                              "MSL", station)
        path.parent.mkdir(parents=True, exist_ok=True)
        raw[["Year", "Month", "MSL", "Inferred"]].to_csv(path, index=False)
    return _parse_monthly(pd.read_csv(path))


def load_noaa_trends(cache_dir=CACHE_DIR, max_age_days=30):
    """NOAA's published relative sea-level trend for every US station.

    Returns:
        pandas.DataFrame indexed by station ID with "name", "lat", "lon",
        "trend" and "trend_error" in mm/yr (the error is NOAA's 95% interval),
        "phi" (their AR(1) coefficient), "start", "end" and "note".

    Implemented in: O5-sea-level-rise
    """
    path = Path(cache_dir) / "noaa_sea_level_trends.json"
    if _needs_fetch(path, max_age_days):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(urlopen(TRENDS_URL).read())
    rows = json.loads(path.read_text())["SeaLvlTrends"]
    return pd.DataFrame({
        "name": [r["stationName"] for r in rows],
        "lat": [r["latitude"] for r in rows],
        "lon": [r["longitude"] for r in rows],
        "trend": [r["trend"] * INCH_PER_DECADE for r in rows],
        "trend_error": [r["trendError"] * INCH_PER_DECADE for r in rows],
        "phi": [r["autoregressive"] for r in rows],
        "start": pd.to_datetime([r["startDate"] for r in rows], format="%m/%d/%Y"),
        "end": pd.to_datetime([r["endDate"] for r in rows], format="%m/%d/%Y"),
        "note": [r["annotation"] or "" for r in rows],
    }, index=pd.Index([r["stationId"] for r in rows], name="station"))
