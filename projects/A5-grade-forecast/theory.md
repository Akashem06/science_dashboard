# The Math Behind Grading a Forecast

## The Big Idea

"The forecast was wrong" is not a measurement. To know whether a forecast is good, you need a score, a baseline to compare against, and enough cases to tell skill from luck.

The key claim is this:

> A forecast has **skill** only if it beats a cheap reference, like climatology or "tomorrow will be like today". Proper scoring rules measure that skill honestly, and plotting skill against lead time shows exactly where predictability runs out.

---

## Step 1: Scoring a Single-Number Forecast

For a deterministic forecast `f_i` and observation `o_i` over `N` cases:

```
Bias = (1/N) * sum (f_i - o_i)
MAE  = (1/N) * sum |f_i - o_i|
RMSE = sqrt( (1/N) * sum (f_i - o_i)^2 )
```

RMSE splits into a systematic part and a random part:

```
RMSE^2 = Bias^2 + Var(f - o)
```

A constant bias (the model always runs 1 C warm) is easy to correct. The variance part is the real limit.

---

## Step 2: Skill Scores

Raw errors depend on the variable and season, so we compare against a reference forecast:

```
Skill = 1 - Score_forecast / Score_reference
```

- `Skill = 1`: perfect
- `Skill = 0`: no better than the reference
- `Skill < 0`: worse than the reference

Common references are **climatology** (the long-term average for that date, see A1) and **persistence** (the current observation carried forward).

For gridded fields like 500 hPa height, forecasters use the **anomaly correlation coefficient**:

```
ACC = sum (f' * o') / sqrt( sum f'^2 * sum o'^2 )
```

where `f' = f - clim` and `o' = o - clim`. By convention a forecast with ACC below 0.6 is no longer useful.

---

## Step 3: Scoring a Probability, the Brier Score

"40% chance of rain" cannot be right or wrong on one day. Over many days, it can be scored. For forecast probability `p_i` and binary outcome `o_i` (1 if it rained):

```
BS = (1/N) * sum (p_i - o_i)^2
```

The Brier score is **proper**: you minimise your expected score only by reporting your true belief. Hedging toward 50% or exaggerating toward 0 or 1 is penalised.

Murphy's decomposition explains where the score comes from:

```
BS = Reliability - Resolution + Uncertainty

Reliability = (1/N) * sum over bins k of  n_k * (p_k - ō_k)^2
Resolution  = (1/N) * sum over bins k of  n_k * (ō_k - ō)^2
Uncertainty = ō * (1 - ō)
```

where forecasts are grouped into probability bins `k`, `ō_k` is the observed frequency in bin `k`, and `ō` is the overall base rate.

- **Reliability**: when you say 30%, does it rain 30% of the time? (smaller is better)
- **Resolution**: do your forecasts separate rainy days from dry ones? (bigger is better)

Plotting `ō_k` against `p_k` gives the **reliability diagram**. A perfect forecast falls on the diagonal.

---

## Step 4: Scoring an Ensemble, the CRPS

The GFS ensemble (GEFS) gives 31 forecasts of, say, temperature. Treat them as a probability distribution `F`. The **continuous ranked probability score** compares the forecast CDF with a step function at the observation:

```
CRPS(F, o) = ∫ [ F(x) - H(x - o) ]^2 dx
```

where `H` is the Heaviside step. For an ensemble with members `x_1..x_M` there is an exact formula:

```
CRPS = (1/M) * sum_i |x_i - o|  -  (1/(2*M^2)) * sum_i sum_j |x_i - x_j|
```

The first term rewards being close to the truth. The second rewards spread, so an ensemble is not penalised for honestly admitting uncertainty. For a single deterministic forecast, CRPS reduces to MAE, so the two can be compared directly.

---

## Step 5: Skill vs Lead Time

Score every forecast at every lead time (day 1, 2, ..., 16) against the same observations and plot:

```
skill(lead) = 1 - CRPS_forecast(lead) / CRPS_climatology
```

The curve falls from near 1 to zero. The **predictability horizon** is where it crosses zero, the point at which the forecast is no better than looking up the historical average.

Use bootstrap resampling over forecast dates to put confidence bands on the curve, since consecutive days are correlated and the effective sample size is smaller than `N`.

---

## Why Forecasts Fail After About 10 Days

Small errors in the initial state (from sparse observations, see X1) grow exponentially in a chaotic system (see A4). Errors double roughly every 1.5 days at the large scales. Starting from a small initial error, it takes about 10 to 14 days for the error to saturate, meaning a random draw from climatology would do as well. That is a property of the atmosphere, not a flaw in the model, and better computers only push it out slowly.

---

## What the Analysis Cannot Capture

| Limitation               | Why                                                  |
|--------------------------|------------------------------------------------------|
| Representativeness       | A grid box average vs a point station measurement    |
| Rare events              | Too few extremes to score reliably                   |
| Observation error        | The "truth" is itself noisy                          |
| Value vs skill           | A skilful forecast may not change anyone's decision  |

---

## The One-Line Summary

**Skill is always relative.** Score forecasts with a proper rule, compare against climatology, and the lead time where skill hits zero is the edge of predictability.
