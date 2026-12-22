# The Physics Behind Mapping Lightning from Space

## The Big Idea

The Geostationary Lightning Mapper (GLM) on GOES-16 and GOES-18 stares at the Americas from 36,000 km up and takes 500 images per second in a single narrow near-infrared band. Every flash, day or night, shows up as a brief brightening.

The key claim is this:

> Each flash is a **point in space and time**. Treat the millions of points as a random process, estimate how densely they occur, and the density map shows where and when storms are most electrically active.

---

## Step 1: Why Storms Make Lightning

Inside a thunderstorm, the updraft carries small ice crystals upward while heavier graupel (soft hail) falls through them. When they collide in the presence of supercooled water, charge is transferred:

```
around -10 to -20 C:   graupel gets negative charge, ice crystals positive
```

The updraft separates them: positive charge at the top, negative in the middle. When the electric field exceeds the breakdown strength of air (about 3 MV/m, lower in clouds), a flash discharges it.

Flash rate scales strongly with updraft strength. An empirical relation (Price and Rind) is:

```
flash rate  ∝  H^4.9        (H = cloud top height)
```

so lightning is a direct proxy for how vigorous convection is.

---

## Step 2: What GLM Actually Records

GLM detects optical pulses at 777.4 nm, an oxygen emission line produced in the hot lightning channel. Its data come in three levels:

| Level  | Meaning                                                     |
|--------|-------------------------------------------------------------|
| Event  | One pixel exceeding threshold in one 2 ms frame             |
| Group  | Adjacent events in the same frame                           |
| Flash  | Groups clustered within 330 ms and 16.5 km                  |

Pixels are about 8 km at nadir and larger near the edge of the disk. Detection efficiency is roughly 70 to 90%, lower in daytime when sunlight reflecting off cloud tops raises the background.

---

## Step 3: Points as a Point Process

A **spatial point process** is a rule for scattering points. The simplest is **homogeneous Poisson**: points occur independently at a constant rate `λ` per unit area. The count in a region of area `A` is:

```
N(A) ~ Poisson(λ * A)
P(N = k) = (λA)^k * exp(-λA) / k!
```

Lightning is not homogeneous. The rate depends on location, so we want the **intensity function** `λ(x, y)`: the expected number of flashes per km^2 per unit time at each point.

Lightning is also **clustered**: flashes come from storms, so seeing one flash makes nearby flashes more likely. **Ripley's K function** tests this:

```
K(r) = (1/λ) * E[ number of other points within r of a typical point ]
For Poisson:  K(r) = π*r^2
```

`K(r) > π r^2` means clustering at scale `r`. The variance-stabilised version `L(r) = sqrt(K(r)/π)` should equal `r` for random points.

---

## Step 4: Kernel Density Estimation

To estimate `λ(x, y)` from points `(x_i, y_i)`, place a smooth bump on each point and add them up:

```
λ_hat(x) = sum_i  K_h(x - x_i)

K_h(u) = (1 / (2π h^2)) * exp(-|u|^2 / (2 h^2))      (Gaussian kernel)
```

The **bandwidth** `h` controls the trade-off:

- small `h`: noisy map, every storm is a spike
- large `h`: smooth map, real features blur away

Scott's rule gives a starting value `h ≈ σ * n^(-1/6)` in 2D. A simpler alternative for very large datasets is binning onto a grid and smoothing with an FFT convolution, which is exactly equivalent to KDE on a grid.

On a large area, distance should be computed on the sphere, or the data projected onto an equal-area map first, so that a km^2 near the edge counts the same as one at the centre.

---

## Step 5: Correcting for the Instrument

The observed density is the true density times detection efficiency:

```
λ_observed(x, t) = DE(x, t) * λ_true(x, t)
```

To compare day with night, or the centre of the disk with the edge, divide out an estimated `DE`. Otherwise you will discover that "lightning prefers the sub-satellite point at night", which is a property of the sensor, not the weather.

---

## Why Lightning Is Rare Over the Ocean

GLM climatologies show far more lightning over land than ocean, even where ocean storms produce plenty of rain. Land heats faster, producing stronger, narrower updrafts that lift more supercooled water into the mixed-phase region where charging happens. Ocean convection is broader and gentler. Florida, the Gulf coast and Lake Maracaibo stand out as hotspots, and the California coast is nearly empty.

---

## What the Analysis Cannot Capture

| Limitation               | Why                                                |
|--------------------------|----------------------------------------------------|
| Cloud-to-ground vs intracloud | GLM sees optical light, not where it strikes  |
| Small flashes            | Below threshold, especially in daytime             |
| Parallax                 | Tall cloud tops shift position near the disk edge  |
| Bandwidth choice         | Changes the map; no single correct answer          |

---

## The One-Line Summary

**A flash is a point; a storm is a cluster; a climate is an intensity.** Treat lightning as a point process, smooth it with a kernel, correct for what the sensor misses.
