# The Math Behind the Gutenberg-Richter Law

## The Big Idea

California has a magnitude 2 earthquake roughly every hour, a magnitude 5 every few months, and a magnitude 7 every decade or so. For every step up in magnitude, there are about ten times fewer quakes. This holds from tiny lab fractures to the largest earthquakes on Earth.

The key claim is this:

> The number of earthquakes falls off **exponentially with magnitude**, which means it falls as a **power law with energy**. Fitting the slope, the b-value, looks trivial, but doing it right requires maximum likelihood and a careful choice of where the catalogue is complete.

---

## Step 1: The Law

Gutenberg and Richter (1944):

```
log10 N(≥ M) = a - b * M
```

where:
- `N(≥ M)` = number of quakes with magnitude at least `M`
- `a` = overall productivity of the region
- `b` = slope, almost always close to 1

`b = 1` means: ten times fewer M5s than M4s, ten times fewer M6s than M5s.

---

## Step 2: Why It Is a Power Law

Magnitude is logarithmic in energy and seismic moment. Moment magnitude is defined as:

```
Mw = (2/3) * log10(M0) - 6.07          (M0 in N·m)
```

where `M0 = μ * A * D` (shear modulus × fault area × average slip). Substituting:

```
N(≥ M0) ∝ M0^(-β),       β = (2/3) * b ≈ 0.67
```

A straight line on a log-magnitude plot is a power law in physical size. Power laws mean **no characteristic size**: the same process makes small and large quakes.

---

## Step 3: Completeness

Small earthquakes are missed when they are too small for enough stations to record them. Below the **completeness magnitude** `Mc`, the catalogue undercounts and the curve rolls over.

Simple estimate, **maximum curvature**: bin the magnitudes and take the bin with the most events (the peak of the non-cumulative histogram), plus a correction of about +0.2.

Better, **goodness-of-fit** (Wiemer and Wyss): for each candidate `Mc`, fit `b` to events above it, compute the synthetic distribution, and choose the smallest `Mc` where the fit explains at least 95% of the observed counts.

In the Bay Area, `Mc` is around 1.0 to 1.5 in recent decades.

---

## Step 4: Why Not Least Squares

Fitting a line to `log10 N(≥ M)` vs `M` is the obvious approach and it is **wrong**:

- cumulative counts are not independent: each point includes all the points above it
- the errors are not Gaussian and get much larger at high magnitude where counts are small
- a few large events dominate the fit

The result is biased and the error bars are meaningless.

---

## Step 5: Maximum Likelihood (Aki 1965)

Above `Mc`, the Gutenberg-Richter law means magnitudes follow an exponential distribution:

```
f(M) = β * exp(-β (M - Mc)),       β = b * ln(10),     M ≥ Mc
```

Log-likelihood for `n` events:

```
log L(β) = n log β - β * sum_i (M_i - Mc)
```

Setting the derivative to zero gives a closed form, the **Aki estimator**:

```
b_hat = log10(e) / ( mean(M) - Mc )
```

Catalogue magnitudes are rounded to bins of width `ΔM` (usually 0.1). Utsu's correction:

```
b_hat = log10(e) / ( mean(M) - (Mc - ΔM/2) )
```

Uncertainty (Shi and Bolt 1982):

```
σ_b = 2.3 * b^2 * sqrt( sum (M_i - mean(M))^2 / (n (n-1)) )
```

roughly `b / sqrt(n)`. You need a few hundred events for `b` to ±0.05.

---

## Step 6: Pitfalls

| Pitfall                     | What happens                                          |
|-----------------------------|-------------------------------------------------------|
| Mc too low                  | b biased low (missing small quakes)                   |
| Mixing magnitude types      | ML, Md and Mw scales differ; spurious kinks           |
| Aftershock sequences        | Mc is temporarily higher after a big quake (see E2)   |
| Fitting only a few events   | Huge uncertainty, apparent b-value "anomalies"        |
| Extrapolating to big M      | The law must roll over somewhere (finite fault size)  |

Mapping `b` in space or time is popular, and real variations exist (lower `b` has been linked to higher stress), but most published anomalies vanish when Mc and sample size are handled properly.

---

## Why Small Quakes Vastly Outnumber Big Ones

One explanation is **self-organized criticality**. The crust is loaded slowly and fails in sudden slips. Each slip redistributes stress to neighbouring patches, which may fail in turn, like a sandpile. Such systems naturally produce avalanches of all sizes with a power-law distribution. Whether a rupture stays small or cascades into a great quake depends on the stress state of the whole fault, which is why the distribution has no preferred size.

---

## What the Analysis Cannot Capture

| Limitation           | Why                                                        |
|----------------------|------------------------------------------------------------|
| Maximum magnitude    | The law does not say where the curve stops                |
| Characteristic quakes| Some faults may produce more big events than predicted    |
| Timing               | The law is a frequency distribution, not a forecast of when |
| Short records        | Big quakes are rare; their rate is poorly known          |

---

## The One-Line Summary

**Ten times smaller, ten times more often.** Find where the catalogue is complete, use the Aki maximum likelihood estimator instead of a line fit, and the b-value comes out near 1.
