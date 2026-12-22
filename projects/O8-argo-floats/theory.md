# The Math Behind Mapping the Ocean With Argo Floats

## The Big Idea

About 4,000 robotic floats drift through the world ocean. Every 10 days each one sinks to 2,000 m, rises to the surface measuring temperature and salinity, sends its data by satellite, and sinks again. Together they have produced over 2.5 million profiles, the main reason we know how much heat the ocean has absorbed.

The key claim is this:

> Argo samples the ocean at **scattered points**, not on a grid. To compute ocean heat content you must interpolate onto a regular map, and the honest way to do that is **objective analysis**, which weights each observation by how well it should predict the target point and reports its own uncertainty.

---

## Step 1: What a Profile Measures

Each profile gives temperature `T(p)`, salinity `S(p)` and pressure `p` at around 100 to 1,000 levels. Convert pressure to depth and compute **density** with the equation of state (TEOS-10, via the `gsw` package):

```
ρ = ρ(S_A, Θ, p)
```

using absolute salinity `S_A` and conservative temperature `Θ`.

---

## Step 2: Stratification

How strongly the ocean is layered is measured by the **buoyancy frequency** (Brunt-Väisälä frequency):

```
N^2 = -(g / ρ0) * ∂ρ/∂z
```

`N^2 > 0` is stable (light water over dense water). Large `N^2` marks the thermocline. A parcel displaced vertically oscillates with frequency `N`.

The **mixed layer depth** is where density first exceeds its surface value by a threshold:

```
MLD = shallowest z where  ρ(z) - ρ(10 m) > 0.03 kg/m^3
```

---

## Step 3: Interpolating Onto Regular Levels

Profiles have irregular vertical spacing. First interpolate each profile onto standard depths (for example every 10 m) using linear or monotone (PCHIP) interpolation. PCHIP avoids overshoot near sharp thermoclines, where a cubic spline can invent temperatures colder or warmer than any measurement.

---

## Step 4: Horizontal Mapping, Objective Analysis

At each standard depth we now have scattered values `d_i` at locations `x_i`. We want the field at grid point `x0`. **Optimal interpolation** (also called objective analysis, or simple kriging) writes the estimate as a weighted sum of anomalies from a background `b`:

```
θ_hat(x0) = b(x0) + sum_i  w_i * (d_i - b(x_i))
```

The weights minimise the expected squared error:

```
w = C_dd^-1 * c_0d
```

where:
- `C_dd[i, j] = C(x_i, x_j) + σ_noise^2 * δ_ij` is the covariance between observations, plus noise
- `c_0d[i] = C(x0, x_i)` is the covariance between the target and each observation

A common covariance model is Gaussian with separate length scales in longitude, latitude and time:

```
C(Δx, Δy, Δt) = σ^2 * exp( -(Δx/Lx)^2 - (Δy/Ly)^2 - (Δt/Lt)^2 )
```

with typical scales `Lx ≈ 300 to 500 km` (larger in the tropics, where features stretch east-west), `Ly ≈ 200 to 300 km`, `Lt ≈ 30 to 60 days`.

The error variance of the estimate comes for free:

```
σ_hat^2(x0) = σ^2 - c_0d^T * C_dd^-1 * c_0d
```

Where floats are dense the error is small. In a gap, it rises back toward the background variance `σ^2`.

---

## Step 5: Ocean Heat Content

With a gridded temperature field, the heat content per unit area above depth `H` is:

```
OHC = ρ0 * c_p * ∫ from -H to 0 of  T(z) dz          [J/m^2]
```

Using anomalies `T'` gives the change relative to a climatology. Sum over all grid cells weighted by area to get the global value in joules. Since 2005, upper 2,000 m ocean heat content has increased by roughly 0.5 to 0.7 W/m^2 averaged over Earth's surface, which is about 90% of the planet's energy imbalance.

---

## Why Salinity Matters as Much as Temperature

Seawater density depends on both temperature and salinity. In the high latitudes, where water is cold, salinity often controls stratification. Argo has shown that salty regions are getting saltier and fresh regions fresher, an amplification of the global water cycle: more evaporation where it is already dry, more rain where it is already wet. The ocean acts as a giant rain gauge.

---

## What the Analysis Cannot Capture

| Limitation           | Why                                                        |
|----------------------|------------------------------------------------------------|
| Deep ocean           | Core Argo stops at 2,000 m; about half the ocean volume is deeper |
| Ice-covered seas     | Floats cannot surface under sea ice                         |
| Boundary currents    | Narrow currents are smaller than the mapping length scales |
| Sensor drift         | Salinity sensors drift; delayed-mode QC corrects this      |

---

## The One-Line Summary

**Scattered profiles, weighted by covariance, become a map with error bars.** Interpolate each float's profile, map it with optimal interpolation, and integrate the temperature to see how much heat the ocean is storing.
