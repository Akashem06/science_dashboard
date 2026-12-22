# The Math Behind Measuring Sea-Level Rise

## The Big Idea

The San Francisco tide gauge has recorded water level since 1854. Average it over each month and a slow upward creep appears beneath the tides and storms: about 2 mm per year, 30 cm since the gauge was installed.

The key claim is this:

> Sea-level rise is a **trend buried in noise that remembers itself**. Fitting a straight line is easy. Getting an honest error bar on its slope requires accounting for the fact that this month's anomaly is correlated with last month's.

---

## Step 1: What Makes Sea Level Rise

Global mean sea level rises for two main reasons:

| Cause                    | Rate (recent decades) |
|--------------------------|-----------------------|
| Thermal expansion        | ~1.3 mm/yr            |
| Glaciers                 | ~0.7 mm/yr            |
| Greenland ice sheet      | ~0.6 mm/yr            |
| Antarctic ice sheet      | ~0.4 mm/yr            |

Global total is about 3.3 mm/yr since 1993 and accelerating. A tide gauge does not measure only that. It measures water relative to the land it is bolted to:

```
relative sea level = ocean surface height - land height
```

So vertical land motion counts too. Parts of the Bay Area are subsiding; Alaska is rising after its glaciers melted.

---

## Step 2: Preparing the Series

Start with monthly mean sea level (NOAA already removes the tides by averaging). Then:

1. Subtract the monthly climatology to remove the seasonal cycle (or fit annual and semi-annual sinusoids as in O3)
2. Optionally remove the **inverted barometer** effect, since sea level drops about 1 cm for every 1 hPa rise in air pressure

```
η_IB = -(p_atm - p_ref) / (ρ * g)
```

---

## Step 3: The Naive Fit

Fit a line by ordinary least squares:

```
y(t) = a + b*t + ε(t)
```

The slope estimate and its standard error are:

```
b_hat = sum (t - t_mean)(y - y_mean) / sum (t - t_mean)^2

SE(b_hat) = σ_ε / sqrt( sum (t - t_mean)^2 )
```

This formula assumes each residual `ε(t)` is independent. For sea level that is badly wrong.

---

## Step 4: Correlated Noise

Sea level anomalies persist. An El Niño can raise West Coast sea level by 10 to 20 cm for a whole winter. Residuals look like a **red noise** (AR(1)) process:

```
ε(t) = φ * ε(t-1) + w(t),       w(t) ~ white noise
```

Estimate `φ` as the lag-1 autocorrelation of the OLS residuals. Positive `φ` means fewer independent pieces of information than data points. The **effective sample size** is:

```
N_eff ≈ N * (1 - φ) / (1 + φ)
```

With `φ = 0.6`, 1,000 monthly values are worth only 250 independent ones. A simple correction inflates the standard error:

```
SE_corrected ≈ SE_OLS * sqrt( (1 + φ) / (1 - φ) )
```

---

## Step 5: Doing It Properly

Better approaches:

**Generalized least squares.** Write the noise covariance matrix explicitly, `Σ_ij = σ^2 * φ^|i-j| / (1 - φ^2)`, and solve:

```
β_hat = (X^T Σ^-1 X)^-1  X^T Σ^-1 y
Cov(β_hat) = (X^T Σ^-1 X)^-1
```

Fit `φ` and `β` together by maximum likelihood (`statsmodels` GLSAR or ARIMA with a trend).

**Power-law noise.** Geodesists often find noise with spectrum `P(f) ∝ f^(-κ)`, which has even longer memory than AR(1) and gives larger error bars. Tools like Hector fit this.

**Acceleration.** Add a quadratic term to test whether the rate is changing:

```
y(t) = a + b*(t - t0) + (c/2)*(t - t0)^2 + ε
```

The acceleration `c` is very sensitive to correlated noise and to decadal cycles, so it needs the corrected errors most.

---

## Step 6: Separating Land Motion

Nearby GPS stations (see E4) measure vertical land motion directly. Subtracting it gives the ocean's contribution:

```
absolute sea level rate = relative rate (tide gauge) + land uplift rate (GPS)
```

Satellite altimetry since 1993 measures absolute sea surface height from orbit, giving a third independent check.

---

## Why SF's Rate Is Below the Global Average

The San Francisco gauge shows about 2 mm/yr over its full record, below the recent global rate of over 3 mm/yr. Part of this is that the global rate has accelerated since the early 1900s. Part is the **Pacific Decadal Oscillation**: from about 1980 to 2010, winds piled water up in the western Pacific and held West Coast sea level down. When that pattern reversed around 2011, West Coast sea level jumped. The long record averages over these swings, which is why short records give unreliable trends.

---

## What the Analysis Cannot Capture

| Limitation             | Why                                                     |
|------------------------|---------------------------------------------------------|
| Datum changes          | Gauge moves and re-levelling can create artificial steps |
| Decadal variability    | Looks like a trend over 20 to 30 years                  |
| Future rates           | Extrapolating a line ignores acceleration from ice sheets |
| Local land motion      | Not measured at every gauge                             |

---

## The One-Line Summary

**The slope is easy, the error bar is the science.** Sea-level noise remembers itself, so honest uncertainty needs a noise model, and honest attribution needs to know what the land is doing.
