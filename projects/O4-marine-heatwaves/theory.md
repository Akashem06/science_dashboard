# The Math Behind Detecting Marine Heatwaves

## The Big Idea

From 2013 to 2016 a patch of the northeast Pacific stayed 2 to 3 C warmer than normal for months. Fishermen called it "the Blob". It caused toxic algal blooms, closed the Dungeness crab fishery and starved sea lions.

The key claim is this:

> A marine heatwave is **unusually warm water that lasts**. "Unusual" means above a high percentile of what that place sees on that date. "Lasts" means at least five days in a row. With those two rules, heatwaves become discrete events you can count, measure and compare.

---

## Step 1: The Hobday Definition

Hobday et al. (2016) proposed the definition now used worldwide. For each location and calendar day `d`:

1. **Climatology**: the mean SST on day `d` over a 30-year baseline
2. **Threshold**: the 90th percentile of SST on day `d` over the same baseline
3. **Event**: SST above the threshold for at least 5 consecutive days
4. **Merging**: two events separated by 2 days or fewer are joined into one

Using a percentile that varies with the calendar day means a heatwave is relative to the season. A 15 C day can be a heatwave in March and normal in September.

---

## Step 2: Computing a Seasonal Threshold

For calendar day `d`, pool all SST values within a window of ±5 days across all baseline years:

```
pool(d) = { SST(year, d') : all years, |d' - d| ≤ 5 }        (11 days × 30 years = 330 values)

clim(d)   = mean(pool(d))
thresh(d) = 90th percentile of pool(d)
```

Then smooth both curves with a 31-day moving average to remove day-to-day sampling noise. Handle leap years by mapping 29 February to its neighbours.

---

## Step 3: Finding Events

Make a boolean series and find its runs:

```
hot(t) = SST(t) > thresh(doy(t))
```

Find the start and end index of each run of `True` values (a diff on the boolean array gives +1 at starts and -1 at ends). Keep runs of length ≥ 5. Merge any two kept runs whose gap is ≤ 2 days.

---

## Step 4: Describing Each Event

For an event from `t_start` to `t_end`:

```
Duration           D = t_end - t_start + 1                     [days]
Max intensity      I_max = max over event of (SST - clim)       [C]
Mean intensity     I_mean = mean over event of (SST - clim)
Cumulative intensity  I_cum = sum over event of (SST - clim)    [C days]
Onset rate         (I_max) / (t_peak - t_start)                 [C per day]
```

Hobday et al. (2018) added **categories** based on how many multiples of the threshold-climatology gap the peak reaches:

```
Δ = thresh - clim
category = floor( I_max / Δ )
```

| Category | Peak anomaly       |
|----------|--------------------|
| I        | 1 to 2 × Δ (Moderate) |
| II       | 2 to 3 × Δ (Strong)   |
| III      | 3 to 4 × Δ (Severe)   |
| IV       | > 4 × Δ (Extreme)     |

---

## Step 5: Mapping and Trends

Run the detection independently on every grid cell of NOAA OISST (0.25 degree, daily since 1981). Then for each cell and year compute:

```
frequency(year)      = number of events
total_days(year)     = sum of durations
```

Fit a linear trend with least squares:

```
total_days(year) = a + b * year + ε
```

Test the slope with a permutation test or Mann-Kendall test, since the counts are not normally distributed and nearby years may be correlated.

---

## Why Fixed or Moving Baselines Matter

If SST is warming steadily, a fixed 1983 to 2012 baseline means the recent ocean is above the 90th percentile more and more often. Eventually some regions are in a "permanent heatwave". That is a true statement about change relative to the past.

A **detrended** or moving baseline instead asks whether today's ocean is unusual relative to the recent normal. Both are valid but answer different questions: one measures climate change, the other measures extreme variability on top of it. State which one you use.

---

## Why the Blob Formed

In winter 2013 to 2014 a persistent high-pressure ridge sat over the northeast Pacific. Weaker winds meant less heat lost from the ocean to the air and less mixing of cold deep water into the surface. The heat budget of the upper ocean, roughly:

```
ρ c_p h * dT/dt = Q_net - (entrainment cooling) - (advection)
```

tilted toward warming for months. Once warm, the shallow mixed layer stayed warm, and the anomaly spread to the California coast.

---

## What the Analysis Cannot Capture

| Limitation               | Why                                                  |
|--------------------------|------------------------------------------------------|
| Subsurface heat          | Satellites see only the top millimetres              |
| Cloud gaps               | OISST fills gaps by interpolation                    |
| Biological impact        | Ecosystems respond to depth and duration, not SST alone |
| Spatial events           | Per-pixel detection ignores that events are connected regions |

---

## The One-Line Summary

**A heatwave is hot relative to the season, for long enough to matter.** A percentile threshold plus a five-day rule turns a noisy temperature record into a list of events with sizes and dates.
