# The Math Behind a Weather Model

## The Big Idea

A weather forecast is a solution to a set of partial differential equations: the equations of fluid motion on a rotating planet. A computer cannot solve them exactly, so it chops space into a grid, chops time into steps, and marches forward.

The key claim is this:

> Every weather model is a machine that answers one question over and over: **given the state now, what is the state a few minutes from now?** Build that machine for one simple equation, and you understand the core of every forecast.

---

## Step 1: The Simplest Equation, Advection

Weather is mostly stuff being carried by the wind. A tracer `c(x, t)` (temperature, humidity, smoke) carried by a constant wind `u` obeys:

```
∂c/∂t + u * ∂c/∂x = 0
```

The exact solution is the initial shape sliding along unchanged: `c(x, t) = c0(x - u*t)`. That makes it a perfect test: any change of shape in your numerical solution is error.

---

## Step 2: Discretize Space and Time

Put the tracer on a grid with spacing `Δx` and time step `Δt`:

```
c_i^n  ≈  c(i*Δx, n*Δt)
```

Replace derivatives with finite differences. The **upwind** scheme (for `u > 0`) uses the neighbour the wind comes from:

```
∂c/∂t ≈ (c_i^{n+1} - c_i^n) / Δt
∂c/∂x ≈ (c_i^n - c_{i-1}^n) / Δx

c_i^{n+1} = c_i^n - C * (c_i^n - c_{i-1}^n)
```

where `C` is the **Courant number**:

```
C = u * Δt / Δx
```

---

## Step 3: The CFL Condition

Information travels a distance `u*Δt` per step. If that is more than one grid cell, the scheme is using data from the wrong place and blows up. The **Courant-Friedrichs-Lewy (CFL) condition** for explicit schemes is:

```
C = u * Δt / Δx  ≤  1
```

This is why higher resolution is so expensive. Halve `Δx` in 2D and you have 4x the points, and you must also halve `Δt`, so the cost goes up 8x.

You can prove stability with **von Neumann analysis**. Substitute a single wave `c_i^n = G^n * exp(i*k*i*Δx)` and find the amplification factor:

```
G = 1 - C * (1 - exp(-i*k*Δx))
|G|^2 = 1 - 2*C*(1 - C)*(1 - cos(k*Δx))
```

`|G| ≤ 1` (stable) exactly when `0 ≤ C ≤ 1`.

---

## Step 4: Numerical Diffusion and Dispersion

Upwind is stable but smears sharp features. A Taylor expansion shows that it actually solves:

```
∂c/∂t + u*∂c/∂x = (u*Δx/2)*(1 - C) * ∂²c/∂x²
```

That extra term is artificial diffusion. Higher-order schemes fix this but add new problems:

| Scheme              | Order | Behaviour                                |
|---------------------|-------|------------------------------------------|
| Upwind              | 1     | Stable, very diffusive                   |
| Centred (FTCS)      | 2 in x| Unconditionally unstable, never use      |
| Lax-Wendroff        | 2     | Sharp, but wiggles near steep gradients  |
| Leapfrog            | 2     | Non-diffusive, needs a filter (Asselin)  |
| RK3 + 5th-order     | 3 / 5 | What real models roughly use             |

---

## Step 5: Shallow Water, a Real Atmosphere in Miniature

Next step up: the **rotating shallow-water equations**, a thin layer of fluid of depth `h` with velocity `(u, v)`:

```
∂u/∂t + u*∂u/∂x + v*∂u/∂y - f*v = -g * ∂h/∂x
∂v/∂t + u*∂v/∂x + v*∂v/∂y + f*u = -g * ∂h/∂y
∂h/∂t + ∂(h*u)/∂x + ∂(h*v)/∂y   = 0
```

where `f = 2Ω sin(latitude)` is the Coriolis parameter. These support gravity waves moving at `sqrt(g*h)`, which for the atmosphere is about 300 m/s. The CFL condition now uses that wave speed, not the wind:

```
Δt  ≤  Δx / (|u| + sqrt(g*h))
```

Use a staggered (Arakawa C) grid, with `h` at cell centres and velocities at cell faces, to avoid spurious checkerboard modes.

---

## Why Forecasts Become Chaotic

The shallow-water equations are nonlinear: the `u*∂u/∂x` term lets the flow advect itself. Two initial states that differ by a tiny amount diverge exponentially:

```
|δ(t)| ≈ |δ(0)| * exp(λ*t)
```

where `λ` is the leading Lyapunov exponent. For the real atmosphere errors double every 1 to 2 days at synoptic scales, faster at small scales. Run your model twice with a 0.1% perturbation and watch the difference grow. That is the origin of the ~10-day limit tested in A5.

---

## What the Model Cannot Capture

| Missing physics         | Effect                                           |
|-------------------------|--------------------------------------------------|
| Vertical structure      | No fronts, no jet stream dynamics in one layer   |
| Moisture and clouds     | No latent heating, no rain                       |
| Radiation               | No day and night, no seasons                     |
| Sub-grid processes      | Turbulence and convection need parameterizations |

---

## The One-Line Summary

**A weather model is a finite-difference update applied billions of times.** The physics says what changes, the CFL condition says how fast you are allowed to step, and chaos says how long the answer stays useful.
