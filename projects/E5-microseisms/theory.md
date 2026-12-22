# The Physics Behind Microseisms

## The Big Idea

Put a seismometer anywhere on Earth, even in the middle of a continent, and it never goes quiet. Between earthquakes, it records a constant hum with a period of 5 to 20 seconds. That hum is the ocean. Waves pounding the coasts and interfering in the open sea press on the seafloor and shake the whole planet.

The key claim is this:

> Microseisms are **ocean waves converted into seismic waves**. Their frequency gives away how they were made, and correlating the noise between pairs of stations turns a nuisance into a tool for imaging the Earth.

---

## Step 1: Two Peaks in the Noise

The seismic noise spectrum has two big peaks:

| Name                | Period   | Frequency      | Source                         |
|---------------------|----------|----------------|--------------------------------|
| Primary (single frequency)   | 10 to 20 s | 0.05 to 0.1 Hz | Waves hitting shallow coastal seafloor |
| Secondary (double frequency) | 5 to 10 s  | 0.1 to 0.2 Hz  | Opposing waves interfering |

The secondary peak is about **10 times stronger** and sits at **twice the ocean wave frequency**. That factor of two is the clue to its origin.

---

## Step 2: The Primary Mechanism

In shallow water (depth less than about half a wavelength), the pressure from a passing wave reaches the seafloor directly. The pressure oscillates at the wave frequency `f`:

```
p_bottom ≈ ρ g a / cosh(k h)       (wave amplitude a, depth h)
```

so the seafloor is pushed at frequency `f`. The effect decays exponentially with depth, so it only works near coasts.

---

## Step 3: The Secondary Mechanism (Longuet-Higgins 1950)

In deep water, a single wave's pressure dies out before reaching the bottom. But when two wave trains of nearly the same frequency travel in **opposite directions**, the second-order (nonlinear) pressure includes a term that does not decay with depth:

```
η1 = a1 cos(k x - ω t)
η2 = a2 cos(-k x - ω t)

second-order pressure ∝ ρ * ω^2 * a1 * a2 * cos(2 ω t)
```

The spatial dependence cancels (standing wave), so the pressure acts on the whole water column uniformly, at **twice the frequency**. It reaches the seafloor undiminished at any depth and excites seismic waves efficiently.

Opposing waves occur when a storm's waves reflect off a coastline, or when two storms send waves into the same region from opposite directions.

---

## Step 4: Seeing It, Spectrograms

Compute a **short-time Fourier transform**: slide a window (say 30 minutes) along the continuous record, take the power spectrum in each window (Welch's method, as in O7), and stack them:

```
S(f, t) = |FFT( w(τ - t) * x(τ) )|^2
```

Plot it with time on the x-axis, frequency on the y-axis, colour for power (in dB relative to 1 (m/s^2)^2/Hz). Compare with the **Peterson noise models** (NLNM and NHNM), the quietest and noisiest levels seen on Earth.

A storm crossing the North Pacific shows up as a band of energy whose peak frequency slides as the storm's waves grow and then sort by dispersion. Overlay a buoy spectrum (O7) from the same days: the secondary peak sits at twice the buoy's peak frequency.

---

## Step 5: Turning Noise Into Signal, Cross-Correlation

Take two stations A and B. Their noise records `u_A(t)`, `u_B(t)` look random. But noise waves passing first through A and then B leave a trace. The **cross-correlation**:

```
C_AB(τ) = ∫ u_A(t) * u_B(t + τ) dt
```

averaged over weeks to months, converges (for a diffuse noise field) to the **Green's function** between the stations: the signal you would record at B if you set off a source at A.

```
d/dτ C_AB(τ)  ∝  G_AB(τ) - G_AB(-τ)
```

Peaks in `C_AB` appear at `τ = ±distance / velocity`. Measuring these for many station pairs, at several frequencies, gives surface wave velocities. Inverting those gives a map of crustal structure without any earthquakes: **ambient noise tomography**.

Pre-processing matters:
1. Remove the instrument response and bandpass
2. **One-bit normalization** or running absolute mean, to stop earthquakes dominating
3. **Spectral whitening**, to flatten the microseism peak so all frequencies contribute
4. Compute correlations day by day and stack

---

## Why the Hum Is Louder in Winter

Northern Hemisphere winter storms are stronger and generate bigger waves. Seismometers in California record a microseism level that rises 10 to 20 dB from summer to winter. Because microseisms have been recorded on seismograms since the early 1900s, long seismic archives are now being used to reconstruct ocean storminess from before satellites and buoys existed.

---

## What the Analysis Cannot Capture

| Limitation              | Why                                                  |
|-------------------------|------------------------------------------------------|
| Source location         | A single station cannot tell where the noise comes from |
| Non-diffuse noise       | Directional noise biases cross-correlation travel times |
| Site amplification      | Soft sediments amplify noise locally                |
| Instrument changes      | Sensor upgrades change the recorded noise level      |

---

## The One-Line Summary

**The planet hums at twice the frequency of ocean waves.** Opposing waves press on the seafloor, spectrograms show the storms, and cross-correlating noise between stations turns that hum into an X-ray of the crust.
