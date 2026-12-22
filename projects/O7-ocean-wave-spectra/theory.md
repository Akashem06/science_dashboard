# The Physics Behind Ocean Wave Spectra

## The Big Idea

The waves breaking at Ocean Beach today might have been born a week ago in a storm near New Zealand. Ocean waves are not one wave but a mix of many frequencies, and different frequencies travel at different speeds. Long waves outrun short ones.

The key claim is this:

> A wave buoy's **power spectrum** shows how energy is spread across frequencies. Because wave speed depends on frequency, the arrival time of each frequency tells you **how far away** the storm was and **when** it happened.

---

## Step 1: Measuring the Sea Surface

A buoy rides the waves and measures its vertical acceleration, which is integrated twice to get the surface elevation `η(t)` at about 1 to 2 Hz.

A single 20-minute record contains hundreds of waves of different heights and periods. To summarise it, buoys compute the **power spectral density** `S(f)`, energy per unit frequency (m^2/Hz).

---

## Step 2: The Power Spectrum

The discrete Fourier transform of `N` samples spaced by `Δt` is:

```
X_k = sum over n=0..N-1 of  η_n * exp(-2π i k n / N)
f_k = k / (N * Δt)
```

The periodogram estimate of the spectrum is:

```
S(f_k) = (2 Δt / N) * |X_k|^2
```

A raw periodogram is very noisy: each estimate has a chi-square distribution with only 2 degrees of freedom, so its standard deviation equals its mean. **Welch's method** fixes this: split the record into overlapping segments, taper each with a window (Hann), compute periodograms, and average.

```
more segments  ->  smoother spectrum, coarser frequency resolution
```

Parseval's theorem connects the spectrum to the variance of the surface:

```
Var(η) = ∫ S(f) df
```

---

## Step 3: Summary Statistics

The **significant wave height** (roughly the average of the highest third of waves) is:

```
Hs = 4 * sqrt(m0),     m0 = ∫ S(f) df
```

Other moments give period measures:

```
m_n = ∫ f^n S(f) df

Tp = 1 / f_peak           (peak period)
Tm = m0 / m1              (mean period)
```

NDBC and CDIP also measure the buoy's tilt, giving directional spectra `S(f, θ)`, from which you get the **mean direction** at each frequency.

---

## Step 4: Dispersion

Deep-water gravity waves obey the **dispersion relation**:

```
ω^2 = g * k            (ω = 2π f, k = 2π / wavelength)
```

The energy of a wave packet travels at the **group velocity**:

```
c_g = dω/dk = g / (2ω) = g / (4π f)
```

Group velocity is inversely proportional to frequency. A 20-second swell (`f = 0.05 Hz`) travels at about 15.6 m/s. A 10-second swell travels at 7.8 m/s. Over 10,000 km that is a difference of 7 days.

---

## Step 5: Back-Tracing the Storm

Suppose a storm at distance `D` generates waves at all frequencies at time `t0`. Frequency `f` arrives at:

```
t_arrival(f) = t0 + D / c_g(f) = t0 + D * 4π f / g
```

This is a **straight line** in `f` vs `t`:

```
f(t) = (g / (4π D)) * (t - t0)
```

On a spectrogram (frequency vs time, colour = energy), a distant swell appears as a ridge rising linearly in frequency over several days. Fit a line to the ridge:

```
slope = df/dt = g / (4π D)      ->   D = g / (4π * slope)
intercept on time axis          ->   t0
```

Combine `D` with the measured mean direction and you have a location: travel back along the great circle from the buoy for distance `D`. Walter Munk did exactly this in the 1960s, tracing California swell to storms in the Southern Ocean.

---

## Why Swell Is So Clean

A storm creates a chaotic sea with all frequencies and directions mixed. As waves travel, dispersion sorts them: long periods arrive first, short ones later. Spreading in direction spreads the energy over a larger area, and the shortest waves dissipate. By the time swell reaches California, it is a narrow band of frequencies from one direction, which is why surfers love long-distance swell.

---

## What the Analysis Cannot Capture

| Limitation            | Why                                                     |
|-----------------------|---------------------------------------------------------|
| Moving storms         | Real storms are not point sources at a single instant  |
| Shallow water         | Dispersion relation changes when depth < wavelength/2  |
| Currents and islands  | Refraction and shadowing alter the arrival             |
| Local wind sea        | Overlaps with swell at higher frequencies              |

---

## The One-Line Summary

**Long waves outrun short waves.** Measure how quickly the peak frequency rises at a buoy and the dispersion relation tells you how far away the storm was.
