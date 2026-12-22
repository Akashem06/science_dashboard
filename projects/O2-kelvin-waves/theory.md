# The Physics Behind Equatorial Kelvin Waves

## The Big Idea

When the trade winds over the western Pacific suddenly collapse, the ocean responds by sending a bulge of warm water eastward along the equator. It is invisible at the surface (just a few centimetres of sea level), but 150 m down it deepens the warm layer by tens of metres. Two months later it arrives off Peru and can kick off an El Niño.

The key claim is this:

> The equator acts as a **waveguide**. Disturbances trapped there travel east as Kelvin waves at a speed set only by the ocean's stratification. Plot the data as longitude vs time and the waves appear as diagonal stripes whose slope is their speed.

---

## Step 1: A Two-Layer Ocean

The tropical ocean is a warm light layer (about 150 m thick) sitting on cold dense water, separated by a sharp **thermocline**. Waves on the interface between two layers feel a reduced gravity:

```
g' = g * (ρ2 - ρ1) / ρ2   ≈ 0.03 m/s^2
```

because the light layer is only slightly lighter than the one below. Shallow-water gravity waves on this interface travel at:

```
c = sqrt(g' * H)          (H = upper layer depth)
c ≈ sqrt(0.03 * 150) ≈ 2 to 3 m/s
```

That is the speed of the first baroclinic mode, much slower than surface gravity waves (`sqrt(g*4000 m) ≈ 200 m/s`).

---

## Step 2: Why the Equator Traps Them

On a rotating planet, the Coriolis parameter is `f = 2Ω sin(φ)`. Near the equator this is approximately linear in distance `y` from the equator:

```
f ≈ β * y          β = 2Ω/R ≈ 2.3 × 10^-11 per m per s
```

This is the **equatorial beta plane**. A Kelvin wave has zero north-south velocity, so the momentum equations reduce to:

```
∂u/∂t = -g' ∂h/∂x
β*y*u = -g' ∂h/∂y         (geostrophic balance across the equator)
∂h/∂t + H ∂u/∂x = 0
```

The solution is:

```
h(x, y, t) = F(x - c*t) * exp(-y^2 / (2 L^2))
L = sqrt(c / β)   ≈ 300 to 350 km  (equatorial Rossby radius)
```

The Coriolis force pushes the eastward flow toward the equator from both sides, trapping the wave within a few hundred km of it. And it can only travel **east**: the sign of `β*y` changes across the equator in exactly the way that balances eastward propagation.

---

## Step 3: The Data, TAO/TRITON

The TAO/TRITON array is about 70 moorings along the equatorial Pacific, measuring temperature down to 500 m, plus winds. From the temperature profiles you compute the **depth of the 20 C isotherm** (Z20), a proxy for thermocline depth:

```
Z20(t) = depth where T(z, t) = 20 C        (linear interpolation between sensors)
```

Subtract the climatology to get anomalies. A downwelling Kelvin wave shows up as positive Z20 anomaly (deeper thermocline).

---

## Step 4: The Hovmöller Diagram

Take the anomaly along the equator (average 2 S to 2 N) and plot it as an image with longitude on the x-axis and time on the y-axis:

```
image[t, x] = Z20'(x, t)
```

A wave moving east at speed `c` traces a line:

```
x = x0 + c*t
```

so the stripes tilt. Steeper in time (more months per degree) means slower. The Hovmöller diagram turns a propagation question into a geometry question.

---

## Step 5: Fitting the Wave Speed

Three ways to measure `c` from the diagram:

**Lagged correlation.** For pairs of moorings at longitudes `x1` and `x2`, find the lag that maximises their cross-correlation:

```
lag* = argmax over τ of  corr(Z20'(x1, t), Z20'(x2, t + τ))
c = (x2 - x1) / lag*
```

**Radon transform.** Integrate the image along lines of every possible slope. The slope with the largest variance of integrated values is the dominant propagation speed.

**2D Fourier transform.** Transform the image in both `x` and `t` to get power as a function of wavenumber `k` and frequency `ω`. Eastward waves appear in one quadrant, and the ridge of power lies along:

```
ω = c * k
```

Distance conversion: one degree of longitude at the equator is 111 km. A typical answer is about 2.5 m/s, crossing the 15,000 km Pacific in about 70 days.

---

## Why Westerly Wind Bursts Matter

A westerly wind burst is a few days of strong westerly wind in the western Pacific, often from the Madden-Julian Oscillation. It pushes warm surface water east and launches a downwelling Kelvin wave. In early 1997 and 2015, strong bursts sent waves that deepened the thermocline in the east Pacific, suppressed upwelling of cold water, and helped grow two of the biggest El Niños on record.

---

## What the Analysis Cannot Capture

| Limitation                 | Why                                                  |
|----------------------------|------------------------------------------------------|
| Array gaps                 | TAO lost many moorings in 2012 to 2014              |
| Reflected Rossby waves     | Westward waves from the eastern boundary complicate the picture |
| Multiple baroclinic modes  | Higher modes travel slower and overlap               |
| Mean currents              | Advection by the equatorial undercurrent shifts the speed |

---

## The One-Line Summary

**The equator is a one-way waveguide.** Stratification sets the speed, the Coriolis force traps the wave, and a Hovmöller diagram turns its journey across the Pacific into a stripe you can measure with a ruler.
