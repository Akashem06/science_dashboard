# The Math Behind Finding an Exoplanet Transit

## The Big Idea

When a planet passes in front of its star, it blocks a tiny fraction of the light. For a Jupiter around a Sun-like star, the star dims by about 1%. For an Earth, by 0.008%. TESS stares at each patch of sky for about 27 days, recording the brightness of hundreds of thousands of stars every 2 minutes.

The key claim is this:

> A transit is a **small, flat-bottomed, periodic dip** hidden under the star's own variability. Remove the slow variability (detrending), then search every possible period and duration for a repeating box-shaped dip with the **box least-squares** periodogram.

---

## Step 1: Transit Geometry

The fractional dip in brightness, the **transit depth**, is the ratio of areas:

```
δ = (R_p / R_s)^2
```

Planet radius from depth:

```
R_p = R_s * sqrt(δ)
```

The **duration** for a central transit of a circular orbit is about:

```
T_dur ≈ (P / π) * (R_s / a)
```

where `a` is the orbital radius. Kepler's third law links `a` to the period `P` and the stellar mass `M_s`:

```
a^3 = G * M_s * P^2 / (4π^2)
```

A transit is only visible if the orbit is nearly edge-on. The probability is:

```
P_transit ≈ R_s / a
```

about 0.5% for an Earth-Sun system. This is why we need to watch many stars.

---

## Step 2: The Light Curve

TESS provides a **light curve**: flux `F(t)` for each star, via MAST and the `lightkurve` package. Use the PDCSAP flux, which has instrumental trends partly removed. Quality flags mark cadences affected by spacecraft momentum dumps, scattered light from the Earth and Moon, and cosmic rays. Remove flagged points and outliers.

---

## Step 3: Detrending

Stars vary: spots rotate in and out of view (days to weeks), granulation flickers (minutes to hours). These must be removed without erasing a transit lasting a few hours.

Options:

| Method                     | Idea                                                  |
|----------------------------|-------------------------------------------------------|
| Running median             | Median in a window ~3× longer than the expected transit |
| Savitzky-Golay             | Local polynomial fit (`lightkurve.flatten`)           |
| Spline with iterative clipping | Fit, discard points far below, refit             |
| Gaussian process           | Model stellar variability with a quasi-periodic kernel |

Divide (not subtract) by the trend so the result is a relative flux near 1:

```
f(t) = F(t) / trend(t)
```

The window must be long enough that the trend does not follow the transit downward. A 12-hour window is safe for transits up to about 4 hours.

---

## Step 4: Box Least Squares

Model the transit as a box: flux is `1` out of transit and `1 - δ` in transit. For a trial period `P`, duration `q` and phase `t0`, fold the data on the period:

```
phase = ((t - t0) mod P) / P
```

Points with `phase < q/P` are "in transit". Kovács, Zucker and Mazeh (2002) showed the best-fit depth and its significance have a closed form. With weights `w_i = 1/σ_i^2` normalised to sum to 1:

```
r = sum of w_i over in-transit points
s = sum of w_i * (f_i - f_mean) over in-transit points    (f_mean = weighted mean of all points)

δ_hat = -s / (r * (1 - r))
SR = s^2 / (r * (1 - r))         (signal residue, the BLS power)
```

Search over a grid of periods (from about 0.5 days to half the baseline), durations (about 1 to 10 hours) and phases. The period with the highest power is the candidate. `astropy.timeseries.BoxLeastSquares` does this efficiently.

The period grid must be fine enough that the accumulated phase error across the whole baseline `T` is less than the duration:

```
ΔP  <  q * P / T
```

---

## Step 5: Is It Real?

Signal-to-noise for `n_tr` transits each with `n_pts` points of scatter `σ`:

```
SNR = δ / σ * sqrt(n_tr * n_pts)
```

TESS requires SNR above about 7.3. Then check for impostors:

| Test                     | False positive it catches                        |
|--------------------------|--------------------------------------------------|
| Odd vs even depth        | Eclipsing binary at twice the period             |
| Secondary eclipse        | Self-luminous companion star                     |
| V-shaped vs U-shaped     | Grazing binary instead of a planet               |
| Centroid shift           | Light from a nearby background binary            |
| Depth implies R_p > 2 R_Jup | Not a planet                                  |

---

## Why Transits Have Rounded Edges

A real transit is not a perfect box. The star is dimmer at its edge than its centre (**limb darkening**), because near the edge we see higher, cooler layers. So the dip deepens gradually as the planet crosses toward the centre, giving a U shape. Mandel and Agol (2002) give the exact model, and the `batman` package fits it. BLS uses a box because it is fast to search; the full model is used afterward to measure the planet.

---

## What the Analysis Cannot Capture

| Limitation           | Why                                                     |
|----------------------|---------------------------------------------------------|
| Planet mass          | Transits give radius; mass needs radial velocities     |
| Long periods         | Need at least 2 transits within the observing window   |
| Small planets        | Earth-sized dips are at the noise floor for most stars |
| Blended stars        | TESS pixels are 21 arcseconds; neighbours dilute the depth |

---

## The One-Line Summary

**Fold the light curve at the right period and the dip adds up.** Flatten the star's variability, try every period and duration, and the box least-squares power peaks where a planet repeatedly blocks the light.
