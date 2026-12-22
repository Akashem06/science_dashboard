# The Math Behind Kelp Forest Collapse and Recovery

## The Big Idea

Bull kelp forests along the Northern California coast collapsed by more than 90% between 2014 and 2016. A marine heatwave (O4) weakened the kelp, a disease wiped out the sunflower sea stars that eat urchins, and purple urchin populations exploded and grazed the remaining kelp to bare rock. Years later, much of that coast is still an **urchin barren**.

The key claim is this:

> Some ecosystems have **two stable states** (kelp forest and urchin barren). A shock can push the system from one to the other, and it may not return when the shock ends. Detect these **regime shifts** in satellite time series with change-point methods.

---

## Step 1: Measuring Kelp From Space

Kelp canopy floats at the surface and reflects strongly in the near-infrared (NIR) while water absorbs NIR. Landsat has imaged the California coast every 16 days since 1984 at 30 m resolution. Kelpwatch uses **spectral unmixing**: each pixel is modelled as a mix of kelp and water:

```
reflectance_pixel = f * reflectance_kelp + (1 - f) * reflectance_water
```

solved for the kelp fraction `f`, which is converted to canopy area or biomass. Summarise by region and season (kelp canopy peaks in late summer and autumn).

---

## Step 2: Two Stable States

A minimal model of kelp `K` and urchin grazing pressure:

```
dK/dt = r K (1 - K / C) - g U K / (K_h + K)
```

Urchins in a healthy forest mostly eat drifting kelp fragments and hide in crevices. When kelp is scarce, they emerge and graze actively. So grazing **pressure** depends on kelp itself. If urchin grazing increases as kelp declines, the system can have:

- a high kelp equilibrium (kelp forest)
- a low kelp equilibrium (barren)
- an unstable equilibrium in between (the tipping point)

Plot the equilibrium kelp level against a driver (urchin density, temperature): you get an S-shaped fold. Between the two fold points, both states are stable.

---

## Step 3: Hysteresis

Because of the fold, the system shows **hysteresis**:

```
kelp collapses when urchin density rises above U_high
kelp recovers only when urchin density falls below U_low  <  U_high
```

Simply returning to pre-collapse conditions is not enough. Urchins in barrens can survive for years in a starved, low-energy state, so they keep the barren locked in. Recovery needs urchins to be removed, by predators, disease, or divers.

---

## Step 4: Detecting a Shift, Change-Point Analysis

Given a time series `y_1, ..., y_n` (annual kelp canopy area), a **change point** at `τ` means the mean differs before and after:

```
y_t ~ N(μ1, σ^2) for t ≤ τ,      y_t ~ N(μ2, σ^2) for t > τ
```

For a single change in mean, scan every candidate `τ` and compute the reduction in squared error:

```
cost(τ) = sum over t ≤ τ of (y_t - mean_1)^2  +  sum over t > τ of (y_t - mean_2)^2
τ_hat = argmin cost(τ)
```

**CUSUM** is a quick visual: the cumulative sum of deviations from the overall mean:

```
S_t = sum over i=1..t of (y_i - mean(y))
```

`S_t` climbs while values are above average and falls while below. A sharp peak marks the change.

For multiple change points, **PELT** (pruned exact linear time) minimises:

```
sum over segments of cost(segment)  +  β * (number of change points)
```

with a penalty `β` (for example BIC, `β = 2 log n` times the number of parameters per segment) that stops it from splitting at every noise blip. `ruptures` in Python implements PELT and binary segmentation.

Test significance of a single change by permutation: shuffle the series, recompute the best cost reduction, and see how often it is as large as the real one. Note that autocorrelation (see O5) inflates false positives.

---

## Step 5: Is It a Tipping Point or Just a Shock?

A change point says the mean shifted. It does not prove two stable states. Additional evidence:

**Early warning signals.** As a system approaches a tipping point, it recovers more slowly from small disturbances (**critical slowing down**). In a rolling window, that shows up as rising variance and rising lag-1 autocorrelation:

```
AR1(window) = corr(y_t, y_{t-1}) within the window
```

Test the trend in AR1 with Kendall's tau.

**Bimodality.** Across many sites, if kelp cover is either high or near zero with few sites in between, that is consistent with alternative stable states.

**Persistence.** If drivers (temperature) return to normal and kelp does not, that is hysteresis.

---

## Why the Sea Star Matters

The sunflower sea star (*Pycnopodia helianthoides*) was a major urchin predator along the West Coast. Sea star wasting disease, spreading from 2013, killed over 90% of them and it is now critically endangered. Southern California, which still has spiny lobsters and sheephead fish eating urchins, and central California, where sea otters eat urchins, fared much better than Northern California, where the sea star was the main predator left. That geographic pattern is itself evidence that predation sets which state the system is in.

---

## What the Analysis Cannot Capture

| Limitation               | Why                                                 |
|--------------------------|-----------------------------------------------------|
| Below the surface        | Satellites see canopy, not understory or urchins    |
| Cloud and tides          | Gaps and changing canopy exposure add noise         |
| Mechanism                | Change points find when, not why                    |
| Short records            | Few cycles of collapse and recovery to learn from   |

---

## The One-Line Summary

**Some ecosystems flip, and do not flip back.** Measure kelp from orbit, find where the mean jumped with change-point methods, and look for slowing recovery and hysteresis to tell a tipping point from a passing shock.
