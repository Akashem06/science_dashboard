# The Physics Behind Detecting Gravitational Waves

## The Big Idea

On 14 September 2015, two black holes about 1.3 billion light-years away merged. The ripples in spacetime they emitted stretched and squeezed the 4 km arms of the LIGO detectors by about one thousandth of the width of a proton. That signal, GW150914, was the first direct detection of gravitational waves.

The key claim is this:

> The signal is buried far below the noise, but its **shape is known in advance** from general relativity. Flatten the noise spectrum (**whitening**), then slide a template of the expected waveform along the data (**matched filtering**). Where the template matches, the signal-to-noise ratio spikes.

---

## Step 1: Strain

A gravitational wave changes the length of each arm by a fraction called the **strain**:

```
h = ΔL / L
```

For GW150914 the peak strain was about `10^-21`. LIGO measures this with a laser interferometer: light travelling the two arms interferes at the output, and a change in arm length difference changes the brightness.

---

## Step 2: The Chirp

Two compact objects spiralling together emit gravitational waves at **twice their orbital frequency**. As they lose energy, they move closer and orbit faster, so the frequency and amplitude both rise: a **chirp**.

The rate of change of frequency depends on a single mass combination, the **chirp mass**:

```
M_c = (m1 m2)^(3/5) / (m1 + m2)^(1/5)

df/dt = (96/5) * π^(8/3) * (G M_c / c^3)^(5/3) * f^(11/3)
```

Integrating gives the frequency as a function of time before merger `τ`:

```
f(τ) = (1/π) * (5 / (256 τ))^(3/8) * (G M_c / c^3)^(-5/8)
```

and the strain amplitude grows as `f^(2/3)`. Near merger the simple formula breaks down and full numerical relativity waveforms take over (the inspiral-merger-ringdown templates in `pycbc` or `lalsimulation`).

---

## Step 3: The Noise

LIGO's noise is not white. It is described by its one-sided **power spectral density** `S_n(f)`:

- below ~20 Hz: seismic noise dominates
- 50 to 300 Hz: the most sensitive band
- above a few hundred Hz: laser shot noise rises
- narrow spikes: power lines (60 Hz and harmonics), mirror suspension resonances ("violin modes" near 500 Hz)

Estimate `S_n(f)` with Welch's method (as in O7) on a few minutes of data around the event.

---

## Step 4: Whitening

Divide the data in the frequency domain by the amplitude spectral density:

```
d_white(f) = d(f) / sqrt(S_n(f))
```

Every frequency now has equal noise power. Without whitening, the low-frequency noise is orders of magnitude larger than the signal and dominates any plot. After whitening and a bandpass (say 30 to 400 Hz), the GW150914 chirp is visible by eye.

---

## Step 5: Matched Filtering

For a template `h(t)`, the optimal linear filter (in Gaussian noise) is the noise-weighted inner product:

```
(a | b) = 4 Re ∫ from 0 to ∞ of  a(f) * conj(b(f)) / S_n(f)  df
```

The **matched filter output** as a function of arrival time `t0` is:

```
z(t0) = 4 ∫ d(f) * conj(h(f)) / S_n(f) * exp(2π i f t0) df
```

computed for all `t0` at once with an inverse FFT. Normalise by the template's own norm to get the **signal-to-noise ratio**:

```
σ_h^2 = (h | h)
ρ(t0) = |z(t0)| / σ_h
```

Using a complex template (two phases, `h_+` and `h_x` combined) maximises over the unknown phase automatically, which is why `|z|` is used.

In pure Gaussian noise, `ρ` is typically around 1 to 2. GW150914 reached `ρ ≈ 24` in the combined detectors.

---

## Step 6: Template Banks and Coincidence

The masses are unknown, so search a **template bank**: thousands of waveforms covering the possible masses and spins, spaced so that no real signal loses more than about 3% of its SNR to the nearest template. Report the maximum `ρ` over the bank.

Real detector noise has non-Gaussian bursts ("glitches") that can mimic signals. Safeguards:

- **Coincidence**: the signal must appear in both Hanford and Livingston within 10 ms (the light travel time between them)
- **Chi-squared test**: split the template into frequency bands; a real signal accumulates SNR in each band as expected, a glitch does not
- **Time slides**: shift one detector's data by many seconds relative to the other to estimate how often noise alone produces a coincidence (the false alarm rate)

---

## Why the Signal Ends in a Ringdown

After merger, the newly formed black hole is distorted. It settles into a perfect Kerr black hole by emitting gravitational waves at specific damped frequencies, the **quasinormal modes**, set only by its final mass and spin. Like a bell, it rings down within milliseconds. Measuring the ringdown frequency tests whether the remnant really behaves like the black hole predicted by general relativity.

About 3 solar masses of energy (`E = Δm c^2`) were radiated by GW150914 in a fraction of a second.

---

## What the Analysis Cannot Capture

| Limitation             | Why                                                   |
|------------------------|-------------------------------------------------------|
| Unmodelled signals     | Matched filtering needs a known waveform             |
| Sky location           | Two detectors give a broad arc; Virgo and KAGRA narrow it |
| Non-Gaussian noise     | Glitches violate the matched filter's assumptions     |
| Distance-inclination   | A face-off nearby source and a face-on distant one look similar |

---

## The One-Line Summary

**When you know what you are looking for, you can find it far below the noise.** Whiten the data, correlate against a bank of relativistic chirps, and require the same chirp in two detectors.
