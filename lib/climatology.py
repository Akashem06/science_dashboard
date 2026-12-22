"""
Climatology utilities. Added project by project.

Planned functions:
  - seasonal_cycle()       Monthly or daily climatological mean (A1)
  - anomaly()              Deviation from climatological mean   (A1, O1, O4)
  - percentile_threshold() Rolling percentile baseline         (O4)
"""


def seasonal_cycle(da, freq="month"):
    """Compute climatological mean by calendar month or day-of-year.

    Args:
        da:   xarray.DataArray or pandas.Series with DatetimeIndex.
        freq: "month" or "doy" (day of year).

    Returns:
        Same type as input, indexed by month (1–12) or day-of-year (1–366).

    Implemented in: A1-sf-fog
    """
    raise NotImplementedError("Implement in A1-sf-fog")


def anomaly(da, baseline=None, freq="month"):
    """Subtract climatological mean to get anomaly.

    Args:
        da:       xarray.DataArray or pandas.Series.
        baseline: Optional pre-computed seasonal_cycle(); computed if None.
        freq:     Passed to seasonal_cycle() if baseline is None.

    Returns:
        Anomaly with same shape as da.

    Implemented in: A1-sf-fog
    """
    raise NotImplementedError("Implement in A1-sf-fog")
