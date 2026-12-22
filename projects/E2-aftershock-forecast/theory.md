# The Math Behind Forecasting Aftershocks

## The Big Idea

After a big earthquake, the ground keeps shaking with thousands of smaller quakes for weeks to years. Their timing is not random: the rate starts high and decays in a remarkably regular way. The USGS uses this to publish aftershock forecasts within hours of a major quake.

The key claim is this:

> Aftershock rate decays as a **power law in time** (Omori's law). Treat the quakes as a point process with that rate, fit its parameters by maximum likelihood, and you can give the probability of a damaging aftershock in the next day, week or year.

---

## Step 1: Omori's Law

Fusakichi Omori noticed in 1894 that aftershock rate falls roughly as `1/t`. The modern **Omori-Utsu law** is:

```
λ(t) = K / (t + c)^p
```

where:
- `t` = time since the mainshock
- `K` = productivity (how many aftershocks)
- `c` = small time offset (minutes to hours), avoids infinity at `t = 0`
- `p` = decay exponent, usually 0.9 to 1.3

Expected number of aftershocks between `t1` and `t2`:

```
N(t1, t2) = ∫ λ(t) dt = K / (1 - p) * [ (t2 + c)^(1-p) - (t1 + c)^(1-p) ]      (p ≠ 1)
          = K * ln( (t2 + c) / (t1 + c) )                                       (p = 1)
```

---

## Step 2: Adding Magnitudes

Magnitudes follow the Gutenberg-Richter law (see E3), independent of time. Combining gives the **Reasenberg-Jones model**:

```
λ(t, M) = 10^(a + b*(Mm - M)) * (t + c)^(-p)
```

for aftershocks of magnitude `≥ M` after a mainshock of magnitude `Mm`. Generic California values: `a ≈ -1.67, b ≈ 0.91, p ≈ 1.08, c ≈ 0.05 days`.

---

## Step 3: A Point Process

Aftershocks are a **non-homogeneous Poisson process**: in any small interval `dt`, the probability of one event is `λ(t) dt`, independent of other intervals. The probability of at least one event in `[t1, t2]` is:

```
P(at least one) = 1 - exp( -N(t1, t2) )
```

This is the number the USGS reports: "the chance of a M5+ aftershock in the next week is 12%".

---

## Step 4: Maximum Likelihood

We observe aftershock times `t_1, ..., t_n` in a window `[S, T]`. For a Poisson process, the log-likelihood is:

```
log L(K, c, p) = sum_i log λ(t_i)  -  ∫ from S to T of λ(t) dt
```

The first term rewards a rate that is high where events actually happened. The second penalises predicting events where none occurred.

Plug in Omori:

```
log L = n*log(K) - p * sum_i log(t_i + c) - N(S, T; K, c, p)
```

`K` has a closed-form maximum (set `∂ log L / ∂K = 0`):

```
K_hat = n / ∫ from S to T of (t + c)^(-p) dt
```

and `c, p` are found numerically (`scipy.optimize.minimize` on `-log L`). Uncertainty comes from the inverse of the Hessian of `-log L` at the optimum, or from profile likelihood.

---

## Step 5: Catalogue Incompleteness

Right after a big quake, seismograms are swamped and small aftershocks are missed. The **completeness magnitude** `Mc(t)` is high at first and falls over hours to days. Helmstetter et al. (2006):

```
Mc(t) = Mm - 4.5 - 0.75 * log10(t)       (t in days)
```

Fit only events above `Mc(t)`, or start the fitting window late enough that the catalogue is complete. Missing early events biases `c` upward and is the main reason `c` is hard to interpret physically.

---

## Step 6: Testing the Forecast

Fit on the first day, forecast the next week, then compare. The **N-test** checks whether the observed count `n_obs` is consistent with the forecast:

```
δ1 = P(N ≥ n_obs | forecast)
δ2 = P(N ≤ n_obs | forecast)
```

If either is below 0.025, the forecast fails at 95% confidence.

---

## Why Aftershocks Trigger More Aftershocks

Omori assumes every aftershock is caused by the mainshock. In reality, aftershocks have their own aftershocks. The **ETAS model** (epidemic-type aftershock sequence) adds a contribution from every past event:

```
λ(t) = μ + sum over past events j of  K * 10^(α (M_j - M0)) / (t - t_j + c)^p
```

where `μ` is the background rate. ETAS explains why some sequences have secondary bursts, and why a moderate quake occasionally turns out to be a foreshock of a bigger one (about 5% of the time in California).

---

## What the Analysis Cannot Capture

| Limitation             | Why                                                    |
|------------------------|--------------------------------------------------------|
| Location               | Omori says when, not where; spatial models are separate |
| Early incompleteness   | Biases parameters if ignored                           |
| Mainshock or foreshock | No model can say if the biggest quake has happened yet  |
| Physical cause         | Static stress change, fluids, afterslip are not modelled |

---

## The One-Line Summary

**Aftershocks decay as a power law, and a power law can be fitted.** Model the rate with Omori, maximise the Poisson likelihood, and the integral of the fitted rate is the forecast.
