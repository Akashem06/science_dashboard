# The Physics Behind Weather on Mars

## The Big Idea

Curiosity has been measuring the weather in Gale Crater since 2012, and Perseverance in Jezero Crater since 2021. Mars has seasons, daily temperature swings of 80 C, dust devils, and planet-wide dust storms that can blot out the Sun for months.

The key claim is this:

> Mars weather can be analysed with exactly the same tools as Earth weather (A1): **a climatology and anomalies**. What changes is the calendar (a Martian year is 687 Earth days) and the physics behind the numbers: a thin CO2 atmosphere that heats and cools fast, and freezes onto the poles every winter.

---

## Step 1: The Martian Calendar

A Martian solar day, a **sol**, is 24 h 39 min 35 s. A Martian year is 668.6 sols.

Seasons are tracked by **solar longitude** `Ls`, the angle of Mars around its orbit measured from the northern spring equinox:

```
Ls = 0     northern spring equinox
Ls = 90    northern summer solstice
Ls = 180   northern autumn equinox
Ls = 270   northern winter solstice
```

Mars's orbit is quite eccentric (`e = 0.093` vs Earth's 0.017), so seasons have unequal lengths and Mars is closest to the Sun (perihelion) near `Ls = 251`, during southern summer. Sunlight at perihelion is about 45% stronger than at aphelion.

Martian years are numbered from MY1, starting 11 April 1955. Curiosity landed in MY31.

Use **local mean solar time** (LMST) or **local true solar time** (LTST) for the time of day, not Earth hours. Convert with the Allison and McEwen (2000) algorithm, or read the values directly from PDS labels.

---

## Step 2: Climatology in Ls

Same idea as A1, different coordinate:

```
clim(Ls_bin, hour_bin) = mean of x over all Mars years, in that Ls bin and LMST bin
anom = x - clim(Ls, LMST)
```

Bin `Ls` in steps of 5 to 10 degrees. With only a few Martian years of data, the climatology is noisy, so check how many sols contribute to each bin.

If the A1 code is written against a generic "season coordinate", this project is a direct reuse with `Ls` in place of day of year.

---

## Step 3: Why the Daily Swing Is So Large

The surface energy balance:

```
(1 - albedo) * S_down + ε σ T_atm^4 = ε σ T_s^4 + G + H + LE
```

On Mars:
- the atmosphere is about 1% as dense as Earth's (surface pressure ~6 to 9 hPa), so `H` (sensible heat to the air) is small and the air has little heat capacity
- there is almost no water, so `LE` (evaporation) is near zero
- the ground (dust, sand) has low thermal inertia

The **thermal inertia** `I = sqrt(k ρ c)` controls how quickly the surface responds. The diurnal surface temperature amplitude scales roughly as:

```
ΔT_s ∝ S / I
```

Low inertia plus a thin atmosphere gives ground temperatures from about +20 C at noon to -80 C before dawn.

---

## Step 4: The Pressure Cycle

The REMS and MEDA pressure sensors show a striking seasonal swing of about 25 to 30%. In each hemisphere's winter, so much CO2 freezes onto the polar cap that the whole atmosphere loses mass. Surface pressure is a direct measure of column mass:

```
p_s = M_atm * g / A
```

Two minima appear each year (one for each polar winter), unequal because of the eccentric orbit. The southern winter minimum (around `Ls = 150`) is deeper because the southern winter is longer and colder.

Daily pressure also oscillates with large **thermal tides**: atmospheric waves forced by solar heating, with periods of one sol and half a sol. Fit them exactly as in O3, with frequencies of 1 and 2 cycles per sol:

```
p(t) = p0 + sum over k=1..3 of [ a_k cos(2π k t) + b_k sin(2π k t) ]       (t in sols)
```

Their amplitude increases sharply when dust is in the atmosphere, because dust absorbs sunlight and heats the air directly.

---

## Step 5: Detecting Dust Devils

A passing convective vortex shows up as a short, sharp **pressure drop** of 0.5 to a few Pa over 10 to 60 seconds, sometimes with a brief dip in sunlight if it is carrying dust. Detection:

1. Detrend pressure with a running mean of a few minutes
2. Flag drops below a threshold (for example 0.3 Pa)
3. Fit a Lorentzian profile to estimate depth and duration:

```
Δp(t) = -Δp0 / (1 + ((t - t0) / (Γ/2))^2)
```

Dust devils cluster around midday, when the ground is hottest and convection strongest.

---

## Why Mars Has Global Dust Storms

Dust absorbs sunlight and warms the air, which strengthens winds, which lift more dust. That is a positive feedback. Near perihelion, sunlight is strongest and the feedback can run away, turning regional storms into planet-encircling ones. The 2018 global dust storm (MY34) ended the Opportunity rover's mission because its solar panels were starved. Curiosity, powered by a radioisotope generator, kept measuring and recorded the daily temperature range collapsing as dust blocked sunlight by day and trapped heat at night.

---

## What the Analysis Cannot Capture

| Limitation              | Why                                                  |
|-------------------------|------------------------------------------------------|
| Few Mars years          | Climatology is poorly sampled; interannual variability unknown |
| Single location         | Crater topography drives local slope winds           |
| Sensor degradation      | REMS wind sensor was damaged on landing              |
| Upper atmosphere        | Surface stations miss the vertical structure         |

---

## The One-Line Summary

**Same tools, different planet.** Swap day-of-year for solar longitude, compute climatology and anomalies, and the thin CO2 atmosphere shows its huge daily swings, its freezing winters and its runaway dust storms.
