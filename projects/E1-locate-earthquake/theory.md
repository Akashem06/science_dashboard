# The Math Behind Locating an Earthquake

## The Big Idea

When a fault slips under the Bay Area, it sends out two kinds of waves. The P wave (primary) is a compression wave and arrives first. The S wave (secondary) is a shear wave and arrives later. Seismometers across Northern California record both.

The key claim is this:

> The time gap between P and S at a station tells you **how far** the earthquake is. Several stations together tell you **where**. Finding the exact location is an inverse problem: guess a location, predict the arrival times, compare with what was observed, and adjust until they match.

---

## Step 1: Two Waves, Two Speeds

In the upper crust:

```
P wave speed  Vp ≈ 6.0 km/s
S wave speed  Vs ≈ 3.5 km/s        (Vp / Vs ≈ 1.73)
```

S waves are slower because rock resists shearing less than it resists compression.

For a station at distance `D` from the source:

```
t_P = t0 + D / Vp
t_S = t0 + D / Vs

t_S - t_P = D * (1/Vs - 1/Vp)       ->    D ≈ 8 km × (t_S - t_P in seconds)
```

With three stations you could draw three circles and find where they cross. That is the classic textbook method, and also a good starting guess.

---

## Step 2: Cleaning the Signal

Raw seismograms contain ocean microseisms (see E5), traffic and wind. Apply a **bandpass filter**, usually a Butterworth filter between about 1 and 20 Hz for a local earthquake:

```
|H(f)|^2 = 1 / (1 + (f / fc)^(2n))       (low-pass prototype, order n)
```

Use a zero-phase filter (filter forward, then backward, `scipy.signal.sosfiltfilt`) so it does not shift the arrival time you are trying to measure.

---

## Step 3: Picking Arrivals

The **STA/LTA** detector compares the short-term average of signal energy to the long-term average:

```
STA(t) = mean of x^2 over the last 0.5 s
LTA(t) = mean of x^2 over the last 10 s

trigger when STA / LTA > 3 to 5
```

When a P wave arrives, the short window fills with energy before the long one notices, and the ratio spikes.

For a sharper pick, the **AIC picker** finds the point that best splits a window into "noise" before and "signal" after:

```
AIC(k) = k * log(var(x[1..k])) + (N - k - 1) * log(var(x[k+1..N]))
pick = argmin AIC(k)
```

S waves are clearest on the horizontal components because their motion is perpendicular to the direction of travel.

---

## Step 4: The Forward Problem

Unknowns: hypocentre `(x, y, z)` and origin time `t0`, four parameters `m`. For station `i` at `(x_i, y_i, z_i)` with a uniform velocity `V`, the predicted arrival is:

```
t_i^pred(m) = t0 + sqrt( (x - x_i)^2 + (y - y_i)^2 + (z - z_i)^2 ) / V
```

This is **nonlinear** in `x, y, z`. Real codes use a layered velocity model, but the idea is the same.

---

## Step 5: Linearize and Iterate (Geiger's Method)

Start from a guess `m0`. Expand the predicted times to first order:

```
t_i^pred(m0 + Δm) ≈ t_i^pred(m0) + sum_j (∂t_i / ∂m_j) * Δm_j
```

The partial derivatives form the **Jacobian** `G`:

```
∂t_i/∂x = (x - x_i) / (V * R_i)
∂t_i/∂y = (y - y_i) / (V * R_i)
∂t_i/∂z = (z - z_i) / (V * R_i)
∂t_i/∂t0 = 1
```

where `R_i` is the distance from the guess to station `i`. Then solve a linear least-squares problem for the correction:

```
G * Δm = r,        r_i = t_i^obs - t_i^pred(m0)

Δm = (G^T G)^-1 G^T r
m1 = m0 + Δm
```

Repeat until `Δm` is tiny. This is Gauss-Newton, the same least squares as the tides (O3), applied iteratively to a nonlinear problem. If it oscillates, use damping (Levenberg-Marquardt): `(G^T G + λ I) Δm = G^T r`.

---

## Step 6: Uncertainty

If picks have uncertainty `σ_t`, the covariance of the solution is:

```
Cov(m) = σ_t^2 * (G^T G)^-1
```

Its square-rooted diagonal gives error bars on `x`, `y`, `z`, `t0`. The 2D horizontal covariance gives an error ellipse.

**Depth is almost always the worst-constrained parameter.** All stations are at the surface, so moving the quake deeper changes every arrival time in nearly the same way as moving the origin time earlier. Those columns of `G` are nearly parallel. A station very close to the epicentre, or S-wave picks, break the trade-off.

---

## Why the Station Layout Matters

If all stations are to one side of the quake, `G^T G` becomes nearly singular in one direction, and the location can slide along that direction with little change in fit. Seismologists check the **azimuthal gap**, the largest angle around the epicentre with no station. A gap over 180 degrees means the location is poorly constrained.

---

## What the Analysis Cannot Capture

| Limitation              | Why                                                   |
|-------------------------|-------------------------------------------------------|
| Velocity model errors   | Real crust is not uniform; biases the location        |
| Picking errors          | Emergent arrivals are hard to time to 0.01 s          |
| Fault size              | A M6 rupture is 10+ km long; the hypocentre is just where it started |
| Local minima            | Gauss-Newton can converge to the wrong solution from a bad start |

---

## The One-Line Summary

**S minus P gives distance, many stations give location.** Pick the arrivals, predict them from a guess, and let least squares walk the guess to where predictions and observations agree.
