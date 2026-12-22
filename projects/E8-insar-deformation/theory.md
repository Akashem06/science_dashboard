# The Physics Behind InSAR

## The Big Idea

A radar satellite sends microwave pulses toward the ground and records the echoes. Do it twice from the same orbit, days apart, and compare the two echoes pixel by pixel. If the ground moved even a few millimetres toward or away from the satellite, the wave travelled a slightly different distance and returned at a different point in its cycle.

The key claim is this:

> The **phase difference** between two radar images is a map of ground motion, measured in fractions of a wavelength. Sentinel-1's wavelength is 5.6 cm, so one full colour cycle (a **fringe**) means 2.8 cm of motion. The challenge is turning those wrapped cycles back into a continuous displacement.

---

## Step 1: Synthetic Aperture Radar

Sentinel-1 is a C-band SAR with wavelength:

```
λ = 5.55 cm
```

Each pixel of a SAR image is a complex number:

```
s = A * exp(i φ)
```

`A` is the amplitude (how bright the ground reflects) and `φ` is the phase. The phase depends on the two-way distance to the ground `R`:

```
φ = -(4π / λ) * R + φ_scatter
```

The factor `4π` (not `2π`) is because the wave goes there and back.

---

## Step 2: The Interferogram

Take two co-registered images `s1` (earlier) and `s2` (later) and multiply one by the conjugate of the other:

```
I = s1 * conj(s2) = A1 A2 * exp(i (φ1 - φ2))
```

The scattering phase `φ_scatter` cancels if the ground surface did not change. What remains:

```
Δφ = Δφ_orbit + Δφ_topo + Δφ_defo + Δφ_atmo + Δφ_noise
```

- **Orbit**: the satellite was not in exactly the same place (removed with precise orbits)
- **Topography**: a slightly different viewing angle makes height show up (removed with a DEM)
- **Deformation**: what we want
- **Atmosphere**: water vapour delays the signal
- **Noise**: decorrelation

---

## Step 3: Phase to Displacement

After removing orbit and topography:

```
d_LOS = -(λ / 4π) * Δφ_defo
```

One fringe (`2π` of phase) is `λ/2 ≈ 2.8 cm` of motion along the **line of sight** (LOS), the direction from the ground to the satellite. Sign conventions vary; state yours.

LOS is a projection of 3D motion:

```
d_LOS = d_east * (-sin θ cos α_h) + d_north * (sin θ sin α_h) + d_up * cos θ
```

where `θ` is the incidence angle (about 30 to 45 degrees for Sentinel-1) and `α_h` the satellite heading. Combining ascending and descending passes lets you separate vertical from east-west motion. North-south motion is nearly invisible because the orbit is near-polar.

---

## Step 4: Coherence

How trustworthy is the phase at each pixel? **Coherence** measures how similar the scatterers are between images, estimated over a small window:

```
γ = |sum s1 * conj(s2)| / sqrt( sum |s1|^2 * sum |s2|^2 )
```

`γ` near 1: stable surfaces (buildings, bare rock). `γ` near 0: vegetation, water, ploughed fields, snow. Mask low-coherence pixels before unwrapping.

---

## Step 5: Phase Unwrapping

The measured phase is only known modulo `2π`, between `-π` and `π`. A smooth displacement of 10 cm appears as a stack of about 4 fringes. We need to find the integer `n` at each pixel:

```
φ_unwrapped = φ_wrapped + 2π * n
```

**1D**: walk along the signal; whenever the jump between neighbours exceeds `π`, add or subtract `2π`. That is `np.unwrap`.

**2D** is harder because paths can disagree. The phase gradient around any closed loop should sum to zero:

```
sum around loop of  wrap(φ_{i+1} - φ_i) = 0
```

Where it does not, there is a **residue**, a point the unwrapping path must not cross. Methods:

| Method              | Idea                                                  |
|---------------------|-------------------------------------------------------|
| Branch cut (Goldstein) | Connect residues with cuts; integrate around them  |
| Least squares       | Find the smooth surface whose gradients best match the wrapped gradients (solve a Poisson equation with the FFT or DCT) |
| Minimum cost flow (SNAPHU) | Network optimization weighted by coherence     |

Least squares is short to implement:

```
∇^2 φ_unwrapped = ∇ · wrap(∇ φ_wrapped)
```

solved with a discrete cosine transform.

---

## Step 6: Time Series

One interferogram gives one snapshot. Stacking many pairs over years (SBAS or persistent scatterer methods) gives a displacement time series at each pixel, with atmosphere averaged down. Then you can fit trends and seasonal cycles exactly as for GPS (E4).

---

## Why the Bay Area Is a Perfect InSAR Target

InSAR maps around the Bay show: the Hayward fault creeping (a sharp step across the fault), Treasure Island and parts of the Bay margins subsiding on artificial fill, the Millennium Tower in SF sinking, and Santa Clara Valley rising and falling each year as groundwater is pumped and recharged. Urban areas are ideal because buildings stay coherent for years.

---

## What the Analysis Cannot Capture

| Limitation            | Why                                                    |
|-----------------------|--------------------------------------------------------|
| North-south motion    | Near-polar orbit is insensitive to it                  |
| Fast deformation      | More than about one fringe per pixel cannot be unwrapped |
| Atmospheric delay     | Can mimic centimetres of deformation                   |
| Vegetated terrain     | Coherence is lost within days at C-band                |

---

## The One-Line Summary

**Radar phase is a ruler marked in 2.8 cm fringes.** Difference two images, remove orbit and topography, unwrap the cycles, and you have a millimetre-scale map of how the ground moved.
