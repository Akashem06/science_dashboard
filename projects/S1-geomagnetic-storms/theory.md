# The Physics Behind Geomagnetic Storms

## The Big Idea

The Sun constantly blows a stream of charged particles, the solar wind, past the Earth at 300 to 800 km/s. Earth's magnetic field deflects most of it. But when the solar wind's own magnetic field points **south**, it can connect to Earth's field, pour energy into the magnetosphere, and trigger a geomagnetic storm: aurora, satellite drag, GPS errors and, in extreme cases, power grid failures.

The key claim is this:

> Storm strength is driven mainly by **how fast the solar wind is** and **how far south its magnetic field points**. DSCOVR measures both at the L1 point, about an hour upstream, which gives an hour of warning and a simple forecasting model.

---

## Step 1: The Solar Wind at L1

DSCOVR sits at the Lagrange point L1, 1.5 million km sunward of Earth. It measures:

- solar wind speed `V` (km/s)
- density `n` (particles per cm^3)
- interplanetary magnetic field (IMF) `B = (Bx, By, Bz)` in nT, in GSM coordinates

The travel time from L1 to Earth is:

```
Δt = 1.5 × 10^6 km / V   ≈  30 to 60 minutes
```

That is the forecast lead time.

---

## Step 2: Magnetic Reconnection

Earth's field at the dayside magnetopause points **north**. If the IMF points **south** (`Bz < 0`), the two fields are antiparallel and can reconnect: field lines break and rejoin, linking the solar wind to Earth's magnetosphere. Energy and particles flow in, and are stored in the magnetotail until released in substorms.

When `Bz > 0` (northward), reconnection at the dayside is weak and the magnetosphere stays quiet.

---

## Step 3: Coupling Functions

The rate of energy input is captured by a **coupling function**. The simplest is the dawn-dusk electric field:

```
Ey = -V * Bz       (V in km/s and Bz in nT gives μV/m; divide by 1000 for mV/m)
```

only counted when `Bz < 0`:

```
VBs = V * max(0, -Bz)
```

A widely used refinement (Newell et al. 2007), which also uses `By`:

```
dΦ/dt = V^(4/3) * B_T^(2/3) * sin^(8/3)(θ_c / 2)

B_T = sqrt(By^2 + Bz^2),      θ_c = atan2(By, Bz)     (clock angle)
```

`θ_c = 180°` (pure southward) gives maximum coupling. `θ_c = 0` gives none.

---

## Step 4: Measuring the Storm, Dst

During a storm, energetic ions drift around Earth in a **ring current**, producing a magnetic field that opposes Earth's field at the equator. The **Dst index** measures this as the average horizontal field depression at four low-latitude observatories:

| Dst (nT)      | Storm level  |
|---------------|--------------|
| -30 to -50    | Weak         |
| -50 to -100   | Moderate     |
| -100 to -250  | Intense      |
| < -250        | Superstorm   |

The March 1989 storm that blacked out Quebec reached Dst ≈ -589 nT. **Kp** is a 3-hourly 0 to 9 planetary index used more for aurora forecasts.

---

## Step 5: The Burton Model

Burton, McPherron and Russell (1975) wrote Dst evolution as an injection minus a decay:

```
dDst*/dt = Q(t) - Dst* / τ
```

where:
- `Dst* = Dst - b * sqrt(P_dyn) + c` is pressure-corrected Dst (removing the magnetopause current effect)
- `P_dyn = n * m_p * V^2` is solar wind dynamic pressure
- `Q(t) = a * (VBs - E_c)` when `VBs > E_c`, otherwise 0
- `τ` is the ring current decay time, around 7 to 10 hours

Discretize in time (hourly):

```
Dst*(t+1) = Dst*(t) + Δt * ( Q(t) - Dst*(t) / τ )
```

Fit `a`, `τ`, `E_c` by least squares against observed Dst. With roughly 4 parameters this simple model explains most of the variance in Dst for typical storms.

---

## Step 6: Lagged Correlation and Forecast Skill

Before fitting, find the response lag by cross-correlating `VBs(t)` with `dDst/dt(t + τ)` for a range of lags. The peak typically sits near the L1 propagation time plus a magnetospheric response time.

To evaluate the forecast, compare against **persistence** (Dst one hour from now = Dst now), the hardest baseline to beat at short lead times. Use the skill score from A5:

```
skill = 1 - MSE_model / MSE_persistence
```

Persistence is excellent during quiet times; the model earns its skill during the main phase of storms, when Dst drops fast.

---

## Why Some Storms Are Huge and Others Fizzle

The biggest storms come from **coronal mass ejections** (CMEs): billion-tonne clouds of plasma with their own strong, organized magnetic field. If a CME's field happens to point south when it hits, it can drive a severe storm. If it points north, even a fast CME may do little. The orientation is hard to predict until DSCOVR measures it, which is why CME arrival can be forecast days ahead but storm intensity only an hour ahead.

---

## What the Analysis Cannot Capture

| Limitation            | Why                                                    |
|-----------------------|--------------------------------------------------------|
| L1 is not Earth       | Solar wind structures can evolve or miss Earth         |
| Substorms             | Sudden releases from the tail are not in the Burton model |
| Local effects         | Dst is a global average; currents in the ground vary by region |
| Lead time             | Under an hour; longer needs solar observations         |

---

## The One-Line Summary

**Southward field times speed equals storm.** Measure the solar wind an hour upstream, compute the coupling, and integrate an injection-decay equation to forecast how deeply the ring current will grow.
