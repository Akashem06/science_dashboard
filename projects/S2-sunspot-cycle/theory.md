# The Physics Behind the Sunspot Cycle

## The Big Idea

Astronomers have counted sunspots since Galileo. When the counts are plotted, they rise and fall with a period of about 11 years: from almost no spots at solar minimum to over 200 at maximum. The cycle shapes space weather (S1), satellite drag and the brightness of the Sun itself.

The key claim is this:

> The sunspot record is a **quasi-periodic signal**: a clear cycle, but with a period and amplitude that wander. A periodogram finds the average period, and fitting a standard **cycle shape** to the early rise of each cycle predicts its peak years ahead.

---

## Step 1: Counting Sunspots

The **Wolf number** (relative sunspot number) is defined as:

```
R = k * (10 * g + s)
```

where `g` is the number of sunspot groups, `s` the number of individual spots, and `k` a correction for the observer and telescope. Groups are weighted heavily because they are more reliably counted. SILSO (Royal Observatory of Belgium) publishes the recalibrated version 2.0 series: daily since 1818, monthly since 1749.

---

## Step 2: The Periodogram

For evenly spaced monthly data, the periodogram is:

```
P(f) = (1/N) * | sum over n of  (x_n - mean) * exp(-2π i f n) |^2
```

The largest peak is near `f = 1/11 yr^-1`. Because the period varies between about 9 and 14 years, the peak is broad, not a sharp line like a tidal constituent (O3).

For unevenly sampled data (early records with gaps), use the **Lomb-Scargle periodogram**, which is equivalent to fitting a sinusoid at each trial frequency by least squares:

```
P(f) = (1/2σ^2) * [ (sum x cos ω(t-τ))^2 / sum cos^2 ω(t-τ)
                   + (sum x sin ω(t-τ))^2 / sum sin^2 ω(t-τ) ]
```

with offset `τ` chosen to make the sine and cosine terms orthogonal.

Secondary peaks appear near 100 years (the **Gleissberg cycle**) and harmonics at 5.5 years, because the cycle shape is not sinusoidal: it rises fast and decays slowly.

---

## Step 3: Smoothing

Monthly counts are noisy. The traditional smoothing is the **13-month running mean**, with half weight on the end months:

```
R_smooth(t) = (1/24) * [ R(t-6) + 2 * sum over k=-5..5 of R(t+k) + R(t+6) ]
```

Solar maximum and minimum dates are defined from this smoothed series.

---

## Step 4: Cycle Shape

Each cycle has a similar asymmetric shape. Hathaway, Wilson and Reichmann (1994) fitted:

```
R(t) = a * (t - t0)^3 / ( exp( (t - t0)^2 / b^2 ) - c )
```

where:
- `t0` = start time of the cycle
- `a` = amplitude
- `b` = rise time (related to time to maximum)
- `c` ≈ 0.71, fixed

The cubic dominates early (fast rise), the Gaussian dominates late (slow decay). Fit `a`, `b`, `t0` with nonlinear least squares (`scipy.optimize.curve_fit`).

---

## Step 5: The Waldmeier Effect and Forecasting

Large cycles rise faster than small ones (the **Waldmeier effect**). This links `a` and `b`, so the shape can be reduced to essentially two parameters: start time and amplitude.

Forecasting procedure:
1. Identify the start of the current cycle from the minimum of the smoothed series.
2. Fit the shape to the first 2 to 3 years of the rising phase.
3. Extrapolate to find the predicted maximum amplitude and date.

Compare with **precursor methods**, which use the strength of the Sun's polar magnetic field at minimum to predict the next maximum. Polar field precursors have been the most successful predictors historically.

Cycle 25 began in December 2019. Official forecasts called for a weak peak around 115. The actual cycle came in noticeably stronger, which makes a good test case.

---

## Why the Sun Has a Cycle

The Sun's magnetic field is produced by a **dynamo** in its interior. Two processes alternate:

- **Omega effect**: differential rotation (the equator spins faster than the poles) stretches north-south field lines into an east-west **toroidal** field. Buoyant loops of this field rise and puncture the surface as sunspot pairs.
- **Alpha effect** (Babcock-Leighton): tilted sunspot pairs decay, and their remnant flux is carried poleward, reversing the **poloidal** field.

The full magnetic cycle is 22 years (the Hale cycle): polarity flips every 11. Sunspots appear at mid-latitudes early in a cycle and migrate toward the equator, which shows up as the **butterfly diagram** when you plot spot latitude against time.

---

## What the Analysis Cannot Capture

| Limitation            | Why                                                     |
|-----------------------|---------------------------------------------------------|
| Grand minima          | The Maunder Minimum (1645 to 1715) had almost no spots |
| Calibration history   | Older observers counted differently; version 2.0 revised it |
| Hemispheric asymmetry | North and south can peak at different times            |
| Physical forecasting  | Shape fitting is empirical, not a dynamo model         |

---

## The One-Line Summary

**The Sun's cycle is regular enough to fit and irregular enough to surprise.** A periodogram finds the 11-year beat, a fitted cycle shape forecasts each peak, and the misses are where the dynamo shows its chaos.
