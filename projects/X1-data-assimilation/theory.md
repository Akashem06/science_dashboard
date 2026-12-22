# The Math Behind Data Assimilation

## The Big Idea

A weather model (A4) needs a starting state: temperature, wind and pressure everywhere. Observations are sparse, noisy and at the wrong places. The model's own previous forecast covers everywhere but has drifted. Neither is the truth.

The key claim is this:

> The best estimate of the current state is a **weighted average** of the forecast and the observations, with weights set by how uncertain each one is. The **Kalman filter** does this optimally for linear problems, and its **ensemble** version scales it to weather models with a billion variables.

---

## Step 1: Combining Two Measurements

Two noisy estimates of the same quantity, `x_f` (forecast) with variance `σ_f^2` and `y` (observation) with variance `σ_o^2`. The minimum variance combination is:

```
x_a = x_f + K (y - x_f),        K = σ_f^2 / (σ_f^2 + σ_o^2)
σ_a^2 = (1 - K) σ_f^2
```

- `y - x_f` is the **innovation**: how much the observation surprised you
- `K` is the **Kalman gain**: trust the observation more when the forecast is uncertain
- `σ_a^2` is always smaller than either input variance

This is the whole idea. Everything below is the same thing in many dimensions.

---

## Step 2: The State-Space Model

The system state `x_k` (a vector) evolves and is observed:

```
x_k = M x_{k-1} + w_k,      w_k ~ N(0, Q)       (model, with model error)
y_k = H x_k + v_k,          v_k ~ N(0, R)       (observations, with observation error)
```

`M` is the model (a matrix, for now), `H` maps the state to what is observed (for example, picks out the grid point nearest a weather station).

---

## Step 3: The Kalman Filter

Alternate two steps.

**Forecast** (predict):

```
x_f = M x_a(previous)
P_f = M P_a M^T + Q
```

**Analysis** (update with observations):

```
K   = P_f H^T (H P_f H^T + R)^-1
x_a = x_f + K (y - H x_f)
P_a = (I - K H) P_f
```

`P` is the error covariance matrix. It carries not just how uncertain each variable is, but how errors are correlated, which lets an observation of one variable correct another. A pressure observation can correct the wind, because the covariance knows they are linked.

For linear models with Gaussian errors, this is exactly optimal: it gives the mean and covariance of the true posterior.

---

## Step 4: The Extended Kalman Filter

Real models are nonlinear: `x_k = m(x_{k-1})`. The EKF linearizes around the current estimate:

```
x_f = m(x_a)
M   = ∂m/∂x  evaluated at x_a           (the Jacobian, or tangent linear model)
P_f = M P_a M^T + Q
```

and similarly for a nonlinear observation operator `h(x)`.

Problems: for a weather model with `n = 10^9` variables, `P` has `10^18` entries, which cannot be stored, and computing `M` is very hard. Linearization also fails when errors grow quickly in a chaotic system.

---

## Step 5: The Ensemble Kalman Filter

Evensen (1994): represent the uncertainty by an **ensemble** of `N` model states (typically 20 to 100) instead of a covariance matrix.

**Forecast**: run each member through the full nonlinear model:

```
x_f^(i) = m(x_a^(i)) + noise,      i = 1..N
```

**Sample covariance** from the ensemble:

```
x̄_f = mean of members
X_f = [x_f^(1) - x̄_f, ..., x_f^(N) - x̄_f] / sqrt(N - 1)
P_f ≈ X_f X_f^T                    (never formed explicitly)
```

**Analysis**: update each member with the Kalman gain, using **perturbed observations** `y^(i) = y + ε^(i)`, `ε ~ N(0, R)`, so that the analysis ensemble has the right spread:

```
K = X_f (H X_f)^T [ (H X_f)(H X_f)^T + R ]^-1
x_a^(i) = x_f^(i) + K (y^(i) - h(x_f^(i)))
```

Only `N × N` and `N × p` matrices appear, not `n × n`. Deterministic variants (the ensemble square-root filter, ETKF) avoid perturbing observations.

---

## Step 6: Making It Work, Localization and Inflation

With 50 members estimating correlations between a billion variables, sampling noise creates fake long-range correlations. A station in SF would spuriously update the weather in Tokyo.

**Localization**: multiply the covariance element-wise by a function that tapers to zero with distance (Gaspari-Cohn, a compactly supported approximation to a Gaussian):

```
P_f,loc = ρ ∘ P_f
```

**Inflation**: small ensembles underestimate their own spread, so the filter becomes overconfident and ignores observations. Multiply the anomalies by a factor slightly above 1:

```
X_f ← λ X_f,       λ ≈ 1.01 to 1.1
```

---

## Testing It: The Lorenz-96 Model

Before using a real model, test on **Lorenz-96**, a toy atmosphere with `n` variables on a ring:

```
dx_j/dt = (x_{j+1} - x_{j-2}) x_{j-1} - x_j + F
```

With `n = 40` and `F = 8`, it is chaotic. Run a "truth" simulation, generate noisy observations of some variables, then compare the filter's estimate to the truth. **RMSE vs truth** should fall below the observation error, and should match the ensemble spread if the filter is well calibrated.

The same framework applies to the other projects: the tiny weather model (A4), Dst forecasting from the solar wind (S1), and GPS position tracking (E4), where the Kalman filter estimates position and velocity together.

---

## Why Forecasts Improved So Much

Between 1980 and today, forecast skill improved by roughly one day per decade: a 5-day forecast now is as good as a 3-day forecast in the 1990s. Better models and faster computers helped, but much of the gain came from data assimilation: using satellite radiances (millions per hour), better background covariances, and ensemble-variational hybrids that combine EnKF covariances with 4D-Var, the variational method used by ECMWF.

---

## What the Analysis Cannot Capture

| Limitation           | Why                                                   |
|----------------------|-------------------------------------------------------|
| Non-Gaussian errors  | Kalman methods track only mean and covariance         |
| Model error          | Q is hard to know and often tuned by hand             |
| Small ensembles      | Need localization and inflation, which are ad hoc     |
| Observation bias     | Systematic errors violate the zero-mean assumption    |

---

## The One-Line Summary

**Weight what you predicted against what you measured, by how much you trust each.** The Kalman filter does this exactly for linear systems, and an ensemble of model runs lets it scale to the atmosphere.
