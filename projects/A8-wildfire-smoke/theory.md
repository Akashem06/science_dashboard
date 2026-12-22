# The Physics Behind Tracking Wildfire Smoke

## The Big Idea

On 9 September 2020, San Francisco woke up under an orange sky. Smoke from fires hundreds of kilometres away was riding above the marine layer, so thick that it blocked blue light, while the air at ground level was briefly cleaner than you would expect.

The key claim is this:

> Satellites see smoke **from above**, ground sensors breathe it **from below**. Neither alone tells you what people are inhaling. Combining the two, while correcting each for its biases, gives the real picture.

---

## Step 1: What Smoke Is

Wildfire smoke is mostly fine particles: organic carbon, black carbon, and condensed gases. The health-relevant measure is **PM2.5**, the mass concentration of particles smaller than 2.5 micrometres:

```
PM2.5  in  μg/m^3
```

These particles are small enough to reach deep into the lungs. The US Air Quality Index converts PM2.5 to a 0 to 500 scale with piecewise linear breakpoints:

```
AQI = (I_hi - I_lo) / (C_hi - C_lo) * (C - C_lo) + I_lo
```

| PM2.5 (24 h, μg/m^3) | AQI       | Category                 |
|----------------------|-----------|--------------------------|
| 0 to 9.0             | 0 to 50   | Good                     |
| 9.1 to 35.4          | 51 to 100 | Moderate                 |
| 35.5 to 55.4         | 101 to 150| Unhealthy for sensitive  |
| 55.5 to 125.4        | 151 to 200| Unhealthy                |

---

## Step 2: How Satellites See Smoke

Satellites measure **aerosol optical depth (AOD)**, how much light is removed passing vertically through the atmosphere:

```
I = I_0 * exp(-τ / cos(θ))         (Beer-Lambert law)
τ = ∫ σ_ext(z) dz
```

where `σ_ext` is the extinction coefficient. NOAA's Hazard Mapping System (HMS) has analysts draw smoke polygons on GOES imagery and classify them as light, medium or heavy.

AOD is a column total. It cannot tell you whether the smoke is at the surface or 4 km up. In SF that matters: the marine layer often separates a smoky layer aloft from cleaner air below.

Converting AOD to surface PM2.5 needs an assumption about the vertical profile:

```
PM2.5_surface ≈ AOD * η
η = (surface fraction) / (mixing height * mass extinction efficiency)
```

`η` is what you have to estimate, ideally from data.

---

## Step 3: Ground Sensors and Their Biases

**EPA AirNow** monitors are accurate (federal reference methods) but sparse, a few dozen in the Bay Area.

**PurpleAir** sensors are cheap laser particle counters, thousands of them, but they overestimate PM2.5, especially at high humidity, because particles absorb water and look bigger. The EPA's national correction is approximately:

```
PM2.5_corrected = 0.52 * PA_cf1 - 0.086 * RH + 5.75
```

with a different fit at very high concentrations. You can also fit your own correction by regressing PurpleAir readings against co-located AirNow monitors:

```
AirNow_i = β0 + β1 * PA_i + β2 * RH_i + ε_i
```

Each PurpleAir has two channels (A and B). Discard readings where they disagree by more than about 50%, since one laser is likely failing.

---

## Step 4: Fusing Into a Map

To estimate PM2.5 between sensors, use **inverse distance weighting** as a simple baseline:

```
z_hat(x) = sum_i w_i * z_i / sum_i w_i
w_i = 1 / d(x, x_i)^p        (p typically 2)
```

Better is **kriging** (Gaussian process regression), which estimates how quickly correlation decays with distance from the data itself:

```
cov(z(x), z(x')) = σ^2 * exp(-|x - x'| / L)
```

and returns both a prediction and an uncertainty at every point. A satellite smoke mask or AOD field can be added as a covariate (universal kriging or regression kriging), so the map follows the plume where sensors are sparse.

---

## Step 5: Transport

Smoke moves with the wind and slowly settles and disperses. The governing equation is advection-diffusion:

```
∂c/∂t + u·∇c = ∇·(K ∇c) + S - c/τ_removal
```

where `S` is fire emissions and `τ_removal` is the lifetime (days to weeks for fine particles). You do not need to solve this here. A back-trajectory from HYSPLIT or simply following the 850 hPa wind can tell you which fire a plume came from.

---

## Why the Sky Turned Orange

Light passing through smoke is scattered and absorbed. Small particles scatter short wavelengths (blue) more than long ones (red), with an **Ångström exponent** describing the wavelength dependence:

```
τ(λ) ∝ λ^(-α)
```

With extremely high optical depth, almost all blue and green light was removed before reaching the ground, leaving only orange and red. Because the smoke was above the marine layer, the surface PM2.5 that morning was elevated but well below what the sky suggested.

---

## What the Analysis Cannot Capture

| Limitation                | Why                                                   |
|---------------------------|-------------------------------------------------------|
| Vertical profile          | Column AOD cannot locate the smoke in height          |
| Indoor exposure           | Sensors outdoors, people mostly indoors               |
| Cloud cover               | Satellites cannot see smoke through clouds            |
| Sensor siting             | Backyard sensors near grills and chimneys             |

---

## The One-Line Summary

**Satellites see the column, sensors see the breath.** Correct the cheap sensors against the good ones, use the satellite plume to fill the gaps, and you get a map of the air people actually breathe.
