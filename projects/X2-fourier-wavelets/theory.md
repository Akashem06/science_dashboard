# The Math Behind Fourier and Wavelets

## The Big Idea

The Fourier transform breaks a signal into sine waves and tells you which frequencies are present. That works beautifully for tides (O3), where the frequencies never change. But a seismogram with a passing storm (E5), or a sunspot cycle whose period wanders (S2), changes character over time. Fourier tells you the frequencies are there, but not **when**.

The key claim is this:

> Every time-frequency method trades **time resolution against frequency resolution**. The short-time Fourier transform fixes that trade-off once for all frequencies. The **wavelet transform** adapts it: short windows for high frequencies, long windows for low ones.

---

## Step 1: The Fourier Transform

The continuous Fourier transform:

```
X(f) = ∫ x(t) * exp(-2π i f t) dt
```

The discrete version for `N` samples (computed in `O(N log N)` with the FFT):

```
X_k = sum over n=0..N-1 of  x_n * exp(-2π i k n / N)
```

Each `X_k` measures how much the whole signal correlates with a sinusoid at frequency `f_k = k / (N Δt)`. Because the sinusoid extends over the entire record, the answer is an average over all time.

**Parseval's theorem**: total energy is preserved,

```
sum |x_n|^2 = (1/N) * sum |X_k|^2
```

---

## Step 2: The Uncertainty Principle

You cannot locate a signal precisely in both time and frequency. For any signal, with spreads measured as standard deviations of `|x(t)|^2` and `|X(f)|^2`:

```
σ_t * σ_f  ≥  1 / (4π)
```

This is the Gabor limit, the same mathematics as Heisenberg's principle in quantum mechanics. Equality holds only for a Gaussian-shaped pulse.

Practical consequence: to separate two frequencies `Δf` apart, you need a window of at least about `1 / Δf` duration. That is why tidal analysis needs a year of data to separate S2 from K2.

---

## Step 3: The Short-Time Fourier Transform

Slide a window `w(t)` along the signal and Fourier transform each piece:

```
STFT(τ, f) = ∫ x(t) * w(t - τ) * exp(-2π i f t) dt
```

The **spectrogram** is `|STFT|^2` (used in E5, L2).

The window length `T_w` fixes the resolution for **every** frequency:

```
Δt ≈ T_w,        Δf ≈ 1 / T_w
```

A window long enough to resolve 0.05 Hz microseisms smears out a 1-second whale call. Short enough for the call, and it cannot separate low frequencies. One compromise must serve the whole signal.

---

## Step 4: The Continuous Wavelet Transform

Replace the windowed sinusoid with a **wavelet**: a short oscillating pulse `ψ(t)`, stretched and shifted:

```
W(a, b) = (1 / sqrt(a)) * ∫ x(t) * conj( ψ((t - b) / a) ) dt
```

- `b` = position in time
- `a` = **scale**: large `a` stretches the wavelet (low frequency), small `a` compresses it (high frequency)

Because the wavelet stretches with scale, its duration is proportional to its period. Every analysis window contains about the same number of cycles. The resolution changes with frequency:

```
high frequencies:   good time resolution, poor frequency resolution
low frequencies:    good frequency resolution, poor time resolution
```

This **constant-Q** behaviour matches many natural signals: fast events are brief, slow processes last long.

---

## Step 5: The Morlet Wavelet

The most used wavelet for geophysics is the **Morlet**: a complex sinusoid inside a Gaussian envelope:

```
ψ(t) = π^(-1/4) * exp(i ω0 t) * exp(-t^2 / 2),       ω0 = 6
```

Its Fourier period is related to scale by:

```
period ≈ 1.03 * a          (for ω0 = 6)
```

Torrence and Compo (1998), "A Practical Guide to Wavelet Analysis", is the standard reference. Their recipe:

1. Compute the CWT efficiently via the FFT: multiply `X(f)` by the Fourier transform of the scaled wavelet at each scale, inverse FFT
2. Use scales spaced logarithmically: `a_j = a_0 * 2^(j δj)`, with `δj ≈ 0.125`
3. Plot the **wavelet power** `|W(a, b)|^2` as an image: time on the x-axis, period (log scale) on the y-axis

**Cone of influence**: near the edges of the record, the wavelet extends past the data, and power is unreliable. Its width at each scale is `sqrt(2) * a` for the Morlet. Shade it out.

**Significance**: compare power to a red noise (AR(1)) background spectrum:

```
P_red(f) = (1 - α^2) / (1 + α^2 - 2 α cos(2π f Δt))
```

where `α` is the lag-1 autocorrelation. Power exceeding the 95% chi-square level of this background is significant.

---

## Step 6: Comparing the Methods on Real Data

| Dataset          | Fourier shows                    | Wavelet adds                                  |
|------------------|----------------------------------|-----------------------------------------------|
| Tides (O3)       | Sharp lines at M2, S2, K1, O1    | Little; tides are stationary. The spring/neap beat appears as amplitude modulation |
| Microseisms (E5) | Broad peaks near 7 s and 14 s    | When storms arrive and how the peak period drifts |
| Sunspots (S2)    | Broad peak near 11 years         | How the period changed cycle to cycle, and the weak cycles around 1800 (Dalton Minimum) |

The rule of thumb: if the signal is **stationary** (same statistics throughout), Fourier is sharper and simpler. If it is **non-stationary**, wavelets show what changes and when.

---

## Why the FFT Changed Everything

A direct DFT of `N` points takes `N^2` operations. Cooley and Tukey (1965) showed that splitting the sum into even and odd terms recursively reduces this to `N log2 N`. For a million samples, that is the difference between about a trillion and 20 million operations. The FFT made spectral analysis, image processing, MRI and modern telecommunications practical, and it sits at the heart of fast wavelet transforms, matched filters (S6) and potential field filters (E6).

---

## What the Analysis Cannot Capture

| Limitation           | Why                                                    |
|----------------------|--------------------------------------------------------|
| Exact time and frequency | The uncertainty principle forbids both at once      |
| Wavelet choice       | Different wavelets give different-looking pictures     |
| Edge effects         | The cone of influence hides the ends of the record     |
| Cause                | A peak in power does not explain where it came from    |

---

## The One-Line Summary

**Fourier asks which frequencies; wavelets ask which frequencies, when.** Both obey the same uncertainty limit, but wavelets spend it wisely, giving short windows to fast signals and long windows to slow ones.
