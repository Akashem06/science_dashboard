# The Physics Behind Watching the San Andreas With GPS

## The Big Idea

The Pacific plate is moving northwest relative to North America at about 5 cm per year, about the speed your fingernails grow. GPS stations bolted to bedrock across the Bay Area measure their positions to a few millimetres every day. Over years, their tracks reveal the plate boundary slowly bending, and in some places sliding.

The key claim is this:

> A GPS position time series is a sum of a **steady trend** (plate motion), **seasonal wiggles** (water loading), **steps** (earthquakes and equipment changes) and noise. Fit all of them at once with least squares, and the velocities across the fault show how strain is building up.

---

## Step 1: The Time-Series Model

For each component (east, north, up) of a station:

```
x(t) = x0 + v * t
     + A1 * cos(2π t) + B1 * sin(2π t)              (annual)
     + A2 * cos(4π t) + B2 * sin(4π t)              (semi-annual)
     + sum over steps k of  s_k * H(t - t_k)
     + ε(t)
```

where `t` is in years and `H` is the Heaviside step function (0 before, 1 after).

Steps come from two sources:
- **Earthquakes**: coseismic offsets (the 2014 South Napa M6.0 moved nearby stations by centimetres)
- **Equipment changes**: new antenna or receiver, logged in the station's metadata

Large earthquakes may also be followed by **postseismic** motion, modelled as a decaying log or exponential term:

```
+ P * ln(1 + (t - t_eq) / τ) * H(t - t_eq)
```

---

## Step 2: Solving It

Every term except `τ` is linear in its coefficient, so stack them into a design matrix and solve with least squares, exactly as in O3:

```
A * m = x,        m = [x0, v, A1, B1, A2, B2, s_1, ..., s_K]

m_hat = argmin |A m - x|^2
```

If `τ` is unknown, grid-search it or use nonlinear least squares.

The **noise** is not white. Like sea level (O5), GPS series have flicker noise (`P(f) ∝ 1/f`) on top of white noise. Velocity uncertainties from white-noise formulas are too small by a factor of 3 to 10. Use a noise model (Hector, or the simple correction of Williams 2003) when reporting `σ_v`.

---

## Step 3: Velocities Relative to North America

Raw velocities from the Nevada Geodetic Lab are in a global frame (IGS14 or ITRF). Convert to a North America-fixed frame by subtracting the rotation of the plate:

```
v_rel = v - ω × r
```

where `ω` is the North American plate's angular velocity (an Euler pole, see E7) and `r` is the station position. Now stations far inland are near zero and stations on the Pacific plate (Point Reyes, Farallon Islands) move about 4 to 5 cm/yr toward the northwest.

---

## Step 4: Elastic Rebound and the Arctangent Profile

The fault is locked near the surface but slides freely at depth. Savage and Burford (1973) modelled it as a screw dislocation: below a locking depth `D`, the fault creeps at the long-term rate `V`. The surface velocity parallel to the fault, at distance `x` from it, is:

```
v(x) = (V / π) * arctan(x / D)
```

Plot fault-parallel velocity against distance across the fault. The data trace an S-shaped curve:

- far from the fault: ±V/2 (full plate motion split on each side)
- near the fault: a smooth gradient over a width of a few times `D`

Fit `V` and `D` with nonlinear least squares. For the Bay Area faults combined, `V ≈ 35 to 40 mm/yr` and `D ≈ 10 to 15 km`.

The strain building up across that gradient is what will be released in the next big earthquake. That is **elastic rebound** (Reid, after 1906).

---

## Step 5: Fault Creep

Some faults are not fully locked at the surface. The **Hayward fault** creeps at about 4 to 9 mm/yr, and the **Calaveras** and the central San Andreas near Hollister creep too. In the profile model, surface creep adds a step at `x = 0`:

```
v(x) = (V / π) * arctan(x / D) + (C / 2) * sign(x)
```

where `C` is the surface creep rate. Stations straddling a creeping fault show a sharp offset instead of a smooth curve. Creep releases some strain aseismically, but not all, which is why the Hayward fault is still considered one of the most dangerous in the US.

---

## Why the Seasonal Signal Is There

GPS stations move up and down by up to 1 cm every year. In winter, rain and snow load the crust and push it down. In summer, the water drains and the crust rebounds. California's drought from 2012 to 2015 actually caused the Sierra Nevada to **rise** by several millimetres as the crust lost water weight. The annual terms in the model are not noise; they are measuring the water cycle.

---

## What the Analysis Cannot Capture

| Limitation               | Why                                                   |
|--------------------------|-------------------------------------------------------|
| Earthquake timing        | Strain accumulation does not say when release happens |
| Unknown offsets          | Undocumented steps bias the velocity                  |
| 3D fault geometry        | The arctangent model assumes a single vertical fault  |
| Local monument motion    | Soil, landslides and groundwater move some stations   |

---

## The One-Line Summary

**A GPS track is a trend, a season, some steps, and noise.** Fit them all at once, rotate into the North America frame, and the velocities across the fault trace the arctangent curve of a plate boundary storing up its next earthquake.
