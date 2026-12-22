# The Physics Behind Seeing Bird Migration on Weather Radar

## The Big Idea

On spring and autumn nights, hundreds of millions of birds take off across North America about 30 minutes after sunset. Weather radars, built to see rain, see them too. On radar loops, migration nights show expanding blooms of echo around each radar site soon after dusk.

The key claim is this:

> Birds and rain both reflect radar energy, but they reflect it **differently**. Separate them using dual-polarization radar, then turn the remaining echo into a count: birds per cubic kilometre at each height, and how many fly past each hour.

---

## Step 1: How Radar Measures Targets

The NEXRAD radar near SF (KMUX on Mount Umunhum) sends pulses at about 10 cm wavelength (S-band) and listens for the echo. The **radar equation** for volume targets:

```
P_r = C * η / r^2
```

where `C` is a constant for the radar, `r` is range and `η` is the **reflectivity**: total backscattering cross-section per unit volume (cm^2/km^3).

For rain, reflectivity is expressed as `Z` (mm^6/m^3), the sixth power of drop diameter summed over drops, and displayed in dBZ:

```
dBZ = 10 * log10(Z)
```

The two are related by:

```
η = (π^5 / λ^4) * |K|^2 * Z
```

with `|K|^2 = 0.93` for water. For biology, it is better to work with `η` directly, since birds are not raindrops.

---

## Step 2: Scanning Strategy

NEXRAD scans a full 360 degrees at a series of elevation angles (0.5, 1.5, 2.5 ... up to 19.5 degrees) every 5 to 10 minutes. Each scan produces fields on a polar grid of range and azimuth. Height above the radar for range `r` and elevation `θ`, accounting for Earth's curvature and beam refraction (4/3 Earth radius model):

```
h = sqrt(r^2 + (k R_E)^2 + 2 r k R_E sin θ) - k R_E,      k = 4/3
```

Combining all elevations gives a **volume scan**.

---

## Step 3: Separating Birds From Rain

Dual-polarization radars send horizontal and vertical pulses. Useful fields:

| Field                       | Rain             | Birds and insects        |
|-----------------------------|------------------|--------------------------|
| Correlation coefficient ρ_HV | > 0.95 (uniform drops) | < 0.9 (irregular shapes, flapping) |
| Differential reflectivity Z_DR | 0 to 3 dB     | Large and variable       |
| Differential phase           | Smooth increase  | Noisy                    |

The most robust single rule: **biology has low ρ_HV**. A threshold around 0.95 separates most bird echo from rain. Pixels with rain are excluded; the rest is classified as biological. bioRad (Dokter et al.) implements this, along with removal of ground clutter using static clutter maps.

Insects contaminate the signal too. They drift with the wind, while birds fly with their own airspeed. Subtracting the wind (from a weather model) and keeping echoes with airspeeds above about 5 m/s helps separate them.

---

## Step 4: Vertical Profiles

For each height bin (typically 200 m layers from 0 to 3 km), average over all pixels in a ring around the radar (5 to 35 km range) at all elevations:

```
η(h) = mean of η over pixels in layer h
```

Fit the radial velocities in each layer with a uniform wind model. A target moving with velocity `(u, v, w)` seen at azimuth `φ` and elevation `θ` gives radial velocity:

```
V_r = u sin φ cos θ + v cos φ cos θ + w sin θ
```

Least squares over all pixels in the layer gives `(u, v)`: the mean ground speed and direction of the birds at that height. This is a **vertical profile of birds** (VPB, bioRad's `vp` object).

---

## Step 5: Counting Birds

Convert reflectivity to density with an assumed **radar cross-section** per bird `σ_bird`. For a typical passerine at S-band, about 11 cm^2:

```
density (birds/km^3) = η / σ_bird
```

**Migration traffic rate** (birds crossing 1 km of front per hour):

```
MTR = sum over layers of  density(h) * |v_ground(h)| * Δh * 3600
```

with `Δh` in km and `v` in km/s. Integrate MTR over the night to get the total number crossing. A strong night in California can see over 10,000 birds per km per hour.

---

## Why Birds Fly at Night

Most songbirds migrate at night even though they are active by day. Reasons supported by evidence: cooler air reduces water loss and overheating; the atmosphere is more stable, so flight is smoother; fewer predators; and stars and the Earth's magnetic field provide navigation cues. It also leaves daylight hours free for feeding to refuel. The radar signal accordingly starts at civil dusk and drops before dawn, a pattern rain never shows.

---

## What the Analysis Cannot Capture

| Limitation               | Why                                                  |
|--------------------------|------------------------------------------------------|
| Species                  | Radar sees echo, not species identity               |
| Low-flying birds         | Below the lowest beam, especially far from the radar |
| Cross-section            | Varies with bird size and body orientation          |
| Mixed rain and birds     | Pixels with rain are discarded entirely             |

---

## The One-Line Summary

**Rain is round, birds are not.** Use the correlation coefficient to separate them, average the remaining echo into height layers, divide by a bird's cross-section, and multiply by speed to count the migration.
