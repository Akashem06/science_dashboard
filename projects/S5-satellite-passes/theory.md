# The Math Behind Predicting Satellite Passes

## The Big Idea

On a clear evening over SF, the International Space Station can cross the sky in about six minutes, brighter than any star. If you know its orbit, you can predict exactly when it will rise, how high it will climb and when it will vanish into Earth's shadow.

The key claim is this:

> A satellite's orbit is published as a **Two-Line Element set (TLE)**. The **SGP4** model turns that into a position at any time, and a chain of **coordinate transformations** turns that position into an elevation and azimuth above your rooftop.

---

## Step 1: The TLE

CelesTrak publishes TLEs for thousands of objects. A TLE packs these values (among others):

| Field              | Meaning                                      |
|--------------------|----------------------------------------------|
| Epoch              | Time the elements are valid                  |
| Inclination        | Tilt of the orbit relative to the equator   |
| RAAN               | Right ascension of the ascending node        |
| Eccentricity       | Shape (ISS is nearly 0)                      |
| Argument of perigee| Orientation of the ellipse                   |
| Mean anomaly       | Position along the orbit at epoch            |
| Mean motion        | Revolutions per day (ISS ≈ 15.5)            |
| B*                 | Drag term                                    |

These are **mean elements**, averaged in a specific way that only SGP4 understands. Do not plug them into plain Kepler equations.

---

## Step 2: Why Kepler Is Not Enough

For a low Earth orbit, two effects dominate beyond the simple two-body problem:

**Earth's oblateness (J2).** Earth bulges at the equator. The extra mass torques the orbit, making the orbital plane precess:

```
dΩ/dt = -(3/2) * n * J2 * (R_E / p)^2 * cos(i)

J2 = 1.08263 × 10^-3,    p = a (1 - e^2)
```

For the ISS (`i = 51.6°`) the node moves about 5 degrees west per day. **Sun-synchronous** satellites use this, choosing `i ≈ 98°` so the plane precesses once per year, following the Sun.

**Atmospheric drag.** Even at 400 km, the thin atmosphere slows the satellite. Drag acceleration:

```
a_drag = -(1/2) * ρ * (C_D A / m) * v^2
```

Paradoxically, drag makes the satellite **speed up**: it loses energy, drops to a lower orbit, and lower orbits are faster. The ISS loses about 2 km of altitude per month and is reboosted periodically. Atmospheric density rises with solar activity (S2) and geomagnetic storms (S1), which is why forecasts degrade during storms.

---

## Step 3: SGP4

SGP4 (Simplified General Perturbations 4) is an analytical model that includes J2, J3, J4, a drag model using `B*`, and (as SDP4) lunar and solar effects for higher orbits. It returns position and velocity in the **TEME** frame (True Equator, Mean Equinox) at any time since epoch.

Use the `sgp4` Python package (Vallado's reference implementation). Accuracy is roughly 1 km at epoch and degrades by a few km per day, so always use a fresh TLE.

---

## Step 4: Coordinate Frames

To get from TEME to "look up at 40 degrees, toward the northeast":

**1. TEME to Earth-fixed (ECEF).** Rotate by Greenwich sidereal time `θ_GMST`, the angle the Earth has turned:

```
r_ECEF = R_z(θ_GMST) * r_TEME
```

(ignoring small polar motion corrections).

**2. Observer position in ECEF.** For geodetic latitude `φ`, longitude `λ`, height `h` on the WGS84 ellipsoid:

```
N = a / sqrt(1 - e^2 sin^2 φ)
x = (N + h) cos φ cos λ
y = (N + h) cos φ sin λ
z = (N (1 - e^2) + h) sin φ
```

with `a = 6378.137 km`, `e^2 = 0.00669438`.

**3. Range vector to local horizon (ENU).**

```
Δr = r_sat - r_obs

[ e ]   [ -sin λ          cos λ           0     ] 
[ n ] = [ -sin φ cos λ   -sin φ sin λ    cos φ  ]  * Δr
[ u ]   [  cos φ cos λ    cos φ sin λ    sin φ  ]
```

**4. Elevation and azimuth.**

```
elevation = atan2(u, sqrt(e^2 + n^2))
azimuth   = atan2(e, n)             (0 = north, 90 = east)
range     = |Δr|
```

---

## Step 5: Finding Passes

Step through time (say every 30 seconds) and compute elevation. A **pass** starts when elevation crosses above 0 (or 10 degrees, to clear buildings) and ends when it drops below. Refine rise, culmination and set times by bisection or root-finding between steps.

---

## Step 6: Is It Visible?

A satellite is visible to the eye only if:

1. It is above your horizon
2. **You** are in darkness (Sun more than about 6 degrees below your horizon)
3. **It** is in sunlight

For condition 3, check whether the satellite is in Earth's shadow. With a cylindrical shadow model, compute the Sun direction `s` and the satellite position `r` (both geocentric):

```
in shadow if   r · s < 0   and   |r - (r · s) s| < R_E
```

That is: behind the Earth relative to the Sun, and within one Earth radius of the shadow axis. This is why the ISS often "vanishes" mid-sky: it has flown into the Earth's shadow.

---

## Why Passes Cluster in Weeks

The ISS orbit precesses about 5 degrees per day relative to the stars, and the Earth's orbit around the Sun shifts the twilight geometry. For a few weeks, the orbit lines up so that the ISS passes over SF during evening or morning twilight. Then it shifts into daytime or full night (when it is in shadow) and disappears from view until the geometry comes back around.

---

## What the Analysis Cannot Capture

| Limitation             | Why                                                  |
|------------------------|------------------------------------------------------|
| Manoeuvres             | Reboosts change the orbit; old TLEs become wrong     |
| Solar activity         | Drag changes faster than B* captures                 |
| Long-term prediction   | Errors grow by km per day                            |
| Brightness             | Depends on satellite attitude and reflecting surfaces |

---

## The One-Line Summary

**A TLE plus SGP4 gives position; rotations give your view.** Propagate the orbit, rotate into the Earth-fixed frame, project onto your local horizon, and check that you are in darkness while the satellite is in sunlight.
