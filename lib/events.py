"""
Discrete-event detection and tracking utilities.

Planned functions:
  - detect_heatwaves()   Percentile-threshold marine/land heatwaves (O4)
  - track_features()     Connect detected blobs across time steps    (A3, A7)
  - regime_shift()       Rodionov or similar shift-point detection   (L8)
"""


def detect_heatwaves(sst, baseline_pct=90, min_duration_days=5):
    """Detect marine heatwave events using the Hobday et al. definition.

    Implemented in: O4-marine-heatwaves
    """
    raise NotImplementedError("Implement in O4-marine-heatwaves")
