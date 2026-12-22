# The Math Behind Tidal Prediction

## The Big Idea

Tides are not random. They are caused by the Moon and Sun pulling on the ocean — and since those orbits are perfectly predictable, so are the tides.

The key claim is this:

> The water level at any fixed location is a **sum of sine waves** at known frequencies.

Each sine wave is called a **tidal constituent**. The frequencies come from astronomy (they never change). The amplitudes and phases depend on local geography (they are what we fit from data).

---

## Step 1 — The Model

The water level at time `t` is modelled as:

```
h(t) = Z0 + H1*cos(2π*f1*t - G1)
           + H2*cos(2π*f2*t - G2)
           + ...
           + HN*cos(2π*fN*t - GN)
```

Where:
- `Z0` = mean water level (the vertical offset)
- `Hk` = amplitude of constituent k (how tall that wave is, in meters)
- `fk` = frequency of constituent k (cycles per hour) — **known from astronomy**
- `Gk` = phase of constituent k (the timing shift) — **unknown, must be fitted**

The main constituents for SF Bay:

| Name | What causes it            | Period     |
|------|---------------------------|------------|
| M2   | Moon, twice daily         | 12.42 h    |
| S2   | Sun, twice daily          | 12.00 h    |
| N2   | Moon's elliptical orbit   | 12.66 h    |
| K1   | Moon's tilt (declination) | 23.93 h    |
| O1   | Lunar diurnal             | 25.82 h    |

---

## Step 2 — Turning It Into a Linear Problem

A cosine with an unknown phase `Gk` is not linear — we can't just solve for it directly.

But there's a trig identity that saves us:

```
H*cos(2π*f*t - G)  =  a*cos(2π*f*t)  +  b*sin(2π*f*t)
```

where:
- `a = H*cos(G)`
- `b = H*sin(G)`

Now `a` and `b` enter the equation **linearly** — we can use standard linear algebra to solve for them.

So the model becomes:

```
h(t) = Z0  +  a1*cos(2π*f1*t) + b1*sin(2π*f1*t)
           +  a2*cos(2π*f2*t) + b2*sin(2π*f2*t)
           +  ...
```

For N constituents we have **2N + 1 unknowns** (the a's, the b's, and Z0).

---

## Step 3 — Building the Matrix

We have ~87,000 observations for a year of 6-minute data. For each observation at time `ti` we can write one equation:

```
h(ti) = Z0 + a1*cos(2π*f1*ti) + b1*sin(2π*f1*ti) + a2*cos(2π*f2*ti) + ...
```

Stack all observations into a matrix equation:

```
A * x = y
```

Where:
- `y` is a tall column of observed water levels (87,000 rows)
- `x` is a short column of unknowns [Z0, a1, b1, a2, b2, ...] (17 values for 8 constituents)
- `A` is the design matrix — each row is one timestamp, each column is one of the cosine/sine terms evaluated at that time

```
A =
[ 1,  cos(f1*t1),  sin(f1*t1),  cos(f2*t1),  sin(f2*t1),  ...  ]
[ 1,  cos(f1*t2),  sin(f1*t2),  cos(f2*t2),  sin(f2*t2),  ...  ]
[ 1,  cos(f1*t3),  sin(f1*t3),  cos(f2*t3),  sin(f2*t3),  ...  ]
...
```

(frequencies are scaled by 2π, left out above for readability)

---

## Step 4 — Solving It (Least Squares)

We have 87,000 equations and only 17 unknowns. We can't solve it exactly — but we can find the `x` that **comes closest**, i.e. minimises the total squared error:

```
minimise:  sum of (h_observed - h_predicted)^2
```

This is called **least squares**. The exact solution is:

```
x_hat = (A^T * A)^(-1) * A^T * y
```

In practice NumPy solves this for us with `np.linalg.lstsq()` — we never manually invert the matrix. The result `x_hat` gives us all the `a` and `b` values.

---

## Step 5 — Recovering Amplitude and Phase

Once we have `a` and `b` for each constituent, we convert back to the physically meaningful numbers:

```
Amplitude:  H = sqrt(a^2 + b^2)
Phase:      G = atan2(b, a)
```

These `H` and `G` values are what describe the tides at SF specifically. The same M2 frequency exists everywhere on Earth — but M2 has amplitude 0.6 m in SF Bay and 8 m in the Bay of Fundy (Canada) because the local basin shape amplifies it differently.

---

## Step 6 — Predicting

Once we have the fitted amplitudes and phases, prediction is just plugging new times back into the original formula:

```
h(t_future) = Z0 + H1*cos(2π*f1*t_future - G1)
                 + H2*cos(2π*f2*t_future - G2)
                 + ...
```

We know all the H's and G's. We know the f's (they're fixed astronomy). Just plug in t.

---

## Why the Spring/Neap Cycle Appears

Add just the two biggest constituents (M2 and S2):

```
h(t) = H_M2 * cos(2π*f_M2*t)  +  H_S2 * cos(2π*f_S2*t)
```

Because their frequencies are slightly different (12.42 h vs 12.00 h), they go in and out of phase with each other on a ~14.8-day cycle. When they're in phase (both pushing together) → spring tides (biggest range). When they're 90° apart → neap tides (smallest range).

This 14.8-day beat is not a separate constituent — it **emerges automatically** from the interaction of M2 and S2.

---

## Why SF Has Two Unequal Highs Per Day

Most textbooks say tides have two equal highs per day. SF doesn't. One high is noticeably larger than the other.

This comes from the **diurnal constituents** K1 and O1 (period ~24 h). They add a once-per-day wobble on top of the twice-per-day M2 signal. Depending on where that wobble is in its cycle, one of the two daily highs gets boosted and the other gets suppressed.

The physical cause: the Moon is not orbiting directly above the equator — it's tilted (declination). This tilt creates an asymmetry between the two daily bulges.

---

## Why Tides Differ Around the World

The astronomical forcing is nearly the same everywhere. What changes is how each ocean basin responds to it.

**Resonance.** Every basin has natural sloshing periods, set by its size and depth (a long wave travels at `c = sqrt(g * depth)`). A basin whose natural period is close to 12.4 h amplifies M2. One close to 24 h amplifies K1 and O1. The Mediterranean is small and connects to the Atlantic only through the narrow Strait of Gibraltar, so its tides stay tiny.

**Funnelling and shoaling.** As the tide wave moves into a narrowing, shallowing bay, the same energy is squeezed into less water, so the amplitude grows. That is why Chittagong, at the head of the Bay of Bengal, sees a range of several metres.

**Amphidromic points.** Because the Earth rotates, a tide wave in a basin circles around points where its amplitude is zero. Places near one have small tides of that constituent. Each constituent has its own amphidromic points, so a site can sit near an M2 node but far from a K1 node, which gives it a mostly diurnal tide. This happens in parts of the South China Sea.

**The form factor** summarises the result:

```
F = (K1 + O1) / (M2 + S2)

F < 0.25          semidiurnal                (two equal highs per day)
0.25 <= F < 1.5   mixed, mainly semidiurnal
1.5 <= F < 3      mixed, mainly diurnal
F >= 3            diurnal                    (one high per day)
```

---

## What the Model Cannot Predict

The model is purely astronomical — it captures everything driven by the Moon and Sun's gravity. The residual (observed minus predicted) contains:

| Effect         | Typical size in SF | Why we can't model it |
|----------------|--------------------|-----------------------|
| Storm surge    | 0.3 – 1.0 m        | Driven by wind and pressure, not gravity |
| Seiche         | 0.05 – 0.1 m       | Resonance inside the Bay |
| River runoff   | small              | Freshwater inflow changes Bay volume |
| Sea-level rise | ~2 mm/yr           | Long-term trend, not periodic |

For a week-ahead forecast, storm surge is the main source of error.

---

## The One-Line Summary

**The frequencies are physics. The amplitudes and phases are geography.**

Astronomy tells you exactly which sine waves are present. Data from that specific location tells you how big each one is and when it peaks. Combine the two and you can predict tides indefinitely.
