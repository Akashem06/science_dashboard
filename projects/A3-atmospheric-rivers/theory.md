# The Physics Behind Atmospheric Rivers

## The Big Idea

A few times each winter, a narrow ribbon of water vapour stretches from near Hawaii to the California coast. It is only 400 to 600 km wide but can carry more water than the Amazon River. When it hits the Sierra Nevada, it can drop a third of California's annual precipitation in a few days.

The key claim is this:

> An atmospheric river (AR) is a long, narrow region of strong **horizontal water vapour transport**. Compute that transport from reanalysis, threshold it, and you can detect and track every AR objectively.

---

## Step 1: Measuring Water in a Column

The total water vapour in a vertical column of atmosphere is **integrated water vapour (IWV)**:

```
IWV = (1/g) * ∫ from p_top to p_surface of  q  dp       [kg/m^2, equal to mm of water]
```

where `q` is specific humidity (kg of vapour per kg of air). Dividing by `g` and integrating in pressure converts from per-unit-mass to per-unit-area.

IWV alone is not enough. Humid tropical air that sits still is not an AR. What matters is how fast that water moves.

---

## Step 2: Integrated Vapour Transport (IVT)

Multiply humidity by wind and integrate:

```
IVT_u = (1/g) * ∫ q * u  dp
IVT_v = (1/g) * ∫ q * v  dp

IVT = sqrt(IVT_u^2 + IVT_v^2)        [kg / (m s)]
```

typically integrated from 1000 hPa to 300 hPa, since almost all vapour is below 300 hPa. ERA5 provides `q`, `u` and `v` on pressure levels every hour at about 31 km resolution, so this sum is a few lines of NumPy:

```
IVT_u ≈ (1/g) * sum over levels of  q_k * u_k * Δp_k
```

---

## Step 3: Detecting AR Objects

The standard detection (after Guan and Waliser) is:

1. **Threshold**: mark grid cells where IVT exceeds the larger of 250 kg/(m s) or the local 85th percentile for that month.
2. **Label**: group connected cells into objects (connected-component labelling, `scipy.ndimage.label`).
3. **Shape filter**: keep objects that are long and narrow:

```
length  > 2000 km
length / width  > 2
```

4. **Direction filter**: mean IVT direction should have a poleward component, and the transport should be roughly aligned with the object's long axis.

Length is measured along the object's axis (for example a skeleton or principal axis). Width is area divided by length.

---

## Step 4: Tracking Through Time

Each time step produces a set of objects. Linking them into tracks is an assignment problem. For objects at time `t` and `t+1`:

```
overlap(i, j) = area(A_i ∩ B_j) / min(area(A_i), area(B_j))
```

Link `i` to `j` if overlap exceeds a threshold (say 0.5), or if their centroids are within some distance given the expected advection by the mean wind. Unlinked objects start new tracks, and tracks with no successor end.

From a track you get: duration, landfall time, landfall latitude, peak IVT and the total vapour delivered.

---

## Step 5: From Vapour to Rain

The water reaches the ground through **orographic lift**. When IVT hits a mountain range, air is forced up, cools and condenses. A simple upslope model:

```
precipitation rate  ∝  IVT · ∇h
```

i.e. the component of transport directed up the terrain gradient. This is why the same AR can produce 20 mm in SF and 200 mm on the western Sierra.

---

## The AR Scale

Ralph et al. (2019) ranks ARs by peak IVT and duration:

| Category | Peak IVT (kg/m/s) | Character                     |
|----------|-------------------|-------------------------------|
| AR1      | 250 to 500        | Weak, mostly beneficial       |
| AR2      | 500 to 750        | Moderate                      |
| AR3      | 750 to 1000       | Strong, balance of benefit and hazard |
| AR4      | 1000 to 1250      | Extreme, mostly hazardous     |
| AR5      | > 1250            | Exceptional, hazardous        |

Long duration (over 48 h at the coast) bumps the category up by one.

---

## Why ARs Are So Narrow

Most moisture transport in the midlatitudes happens ahead of cold fronts in extratropical cyclones. The low-level jet ahead of the front concentrates both wind and humidity into a thin band. Because IVT is a product `q * u`, it is large only where both are large, which is a much narrower region than either alone.

---

## What the Analysis Cannot Capture

| Limitation              | Why                                                       |
|-------------------------|-----------------------------------------------------------|
| Threshold dependence    | Different detection rules give different AR counts        |
| Reanalysis bias         | ERA5 humidity over the open ocean is weakly observed      |
| Rain amount             | IVT is the supply, not the actual precipitation           |
| Merging and splitting   | Simple overlap tracking struggles when objects combine    |

---

## The One-Line Summary

**An atmospheric river is humidity times wind, concentrated into a ribbon.** Integrate `q*u` up the column, threshold it, keep the long thin shapes, and link them through time.
