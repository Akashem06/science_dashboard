# The Physics Behind Magnetic Anomalies

## The Big Idea

Earth's magnetic field is mostly made in the liquid iron core, but a small part comes from magnetized rocks in the crust. Near some iron-rich rocks, the local field can deviate enough to turn a compass needle. Mapped over the oceans, these deviations form stripes parallel to mid-ocean ridges, the evidence that convinced geologists plates move.

The key claim is this:

> A magnetic anomaly is the **difference between the measured field and the core field**. Because it is a potential field, its behaviour with height is governed by Laplace's equation, which makes it trivial to filter in the **Fourier domain**: going up in altitude just multiplies each wavelength by an exponential.

---

## Step 1: The Anomaly

Total field intensity is measured by magnetometers on ships, aircraft and satellites. The core field is modelled by the International Geomagnetic Reference Field (IGRF), a spherical harmonic expansion. The crustal anomaly is:

```
ΔT = |B_measured| - |B_IGRF|
```

Anomalies are typically ±100 to ±500 nT, compared with a main field of 30,000 to 60,000 nT. EMAG2 grids these at 2 arc-minute resolution worldwide.

---

## Step 2: Potential Fields

Outside the magnetic sources, the field is the gradient of a scalar potential `V`:

```
B = -∇V
```

and since there are no sources (and no currents) in the region above the crust:

```
∇^2 V = 0            (Laplace's equation)
```

Any field component (including the total-field anomaly, to a good approximation) also satisfies Laplace's equation.

---

## Step 3: Laplace in the Fourier Domain

Take the 2D Fourier transform of the anomaly on a horizontal plane at height `z`:

```
F(kx, ky, z) = ∫∫ ΔT(x, y, z) * exp(-i (kx x + ky y)) dx dy
```

Laplace's equation `∂²/∂x² + ∂²/∂y² + ∂²/∂z² = 0` becomes:

```
-|k|^2 F + ∂²F/∂z² = 0,      |k| = sqrt(kx^2 + ky^2)
```

with the bounded solution (decaying upward):

```
F(k, z + Δz) = F(k, z) * exp(-|k| * Δz)
```

So **upward continuation** by `Δz` is just multiplication:

```
ΔT(z + Δz) = IFFT[ FFT(ΔT(z)) * exp(-|k| Δz) ]
```

Short wavelengths (large `|k|`) are suppressed far more than long ones. Going up acts as a smooth low-pass filter that emphasises deep, broad sources over shallow, small ones.

**Downward continuation** multiplies by `exp(+|k| Δz)` instead, which amplifies noise explosively. It needs heavy regularization and is rarely trustworthy over large distances.

---

## Step 4: Practical FFT Details

1. Project the grid onto a flat map (UTM or similar) in km, since the FFT assumes uniform spacing.
2. Remove the mean and a planar trend.
3. **Pad** the grid (mirror or taper edges) to avoid wrap-around artefacts, since the FFT assumes the data repeat periodically.
4. Build the wavenumber grid with `np.fft.fftfreq`, multiplying by `2π`.
5. Multiply, inverse FFT, crop back to the original size.

---

## Step 5: Other Fourier Filters

The same machinery gives other useful transforms:

| Operation                 | Multiply by                                  | Use                                   |
|---------------------------|----------------------------------------------|---------------------------------------|
| Upward continuation       | `exp(-|k| Δz)`                               | Suppress shallow noise               |
| Vertical derivative       | `|k|^n`                                      | Sharpen edges of bodies              |
| Reduction to pole         | depends on field inclination and declination | Put anomalies directly above sources |
| Band-pass                 | window in `|k|`                              | Separate depth ranges                |

**Reduction to pole** matters because, except at the magnetic poles, a magnetized body produces a lopsided anomaly with a positive and negative lobe. RTP transforms it to what it would look like with a vertical field, centring the anomaly over the body.

Depth can be estimated from the **radially averaged power spectrum**: for a layer of sources at depth `d`,

```
ln P(|k|) ≈ const - 2 |k| d
```

so the slope of `ln P` against `|k|` gives depth.

---

## Why the Seafloor Has Stripes

New oceanic crust forms at mid-ocean ridges. As basalt cools through its **Curie temperature** (around 580 C for magnetite), it locks in the direction of Earth's field at that moment. The field reverses polarity irregularly, every few hundred thousand years on average. So crust spreading away from the ridge records a barcode of normal and reversed strips, symmetric on both sides.

Vine and Matthews (1963) and Morley realized that if you know the reversal timescale, the width of each stripe gives the spreading rate:

```
spreading rate = stripe width / time interval
```

Off the Pacific Northwest, the Juan de Fuca ridge spreads at about 6 cm/yr total.

---

## What the Analysis Cannot Capture

| Limitation           | Why                                                        |
|----------------------|------------------------------------------------------------|
| Non-uniqueness       | Infinitely many source distributions give the same anomaly |
| Remanent vs induced  | Hard to separate locked-in from present-day magnetization |
| Grid edges           | FFT wraparound distorts the borders                       |
| Line-level noise     | Survey leveling errors leave artificial stripes          |

---

## The One-Line Summary

**Potential fields obey Laplace, and Laplace loves Fourier.** Subtract the core field, take an FFT, multiply by `exp(-|k| Δz)`, and you can view the crust from any height.
