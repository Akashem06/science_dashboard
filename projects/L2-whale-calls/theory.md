# The Physics Behind Finding Whale Calls

## The Big Idea

Since 2015, a hydrophone 900 m deep in Monterey Bay has recorded the ocean continuously at 256,000 samples per second. Hidden in the hum of ships, rain and waves are the voices of blue whales, fin whales and humpbacks. Blue whale calls are so low that humans can barely hear them, and they can travel hundreds of kilometres.

The key claim is this:

> Each species calls in its own **frequency band** with its own **time-frequency shape**. A spectrogram makes those shapes visible, and a detector compares each slice of the spectrogram to the expected call shape, flagging matches that stand out from the background noise.

---

## Step 1: Sound in the Ocean

Sound travels about 1,500 m/s in seawater, four times faster than in air. Sound speed increases with temperature and pressure:

```
c ≈ 1449 + 4.6 T - 0.055 T^2 + 1.39 (S - 35) + 0.017 z       (m/s, T in C, z in m)
```

Temperature falls with depth, pressure rises. The result is a minimum in sound speed at about 800 to 1000 m depth, the **SOFAR channel**. Sound bends toward lower speed (Snell's law), so it is trapped in the channel and can travel very far with little loss. Low frequencies also suffer less absorption, which is why large whales call low.

---

## Step 2: Who Calls Where

| Species        | Call type        | Frequency    | Duration        |
|----------------|------------------|--------------|-----------------|
| Blue whale     | A and B calls    | 10 to 100 Hz | 10 to 20 s      |
| Blue whale     | D call (downsweep) | 30 to 90 Hz | 1 to 4 s        |
| Fin whale      | 20 Hz pulse      | 15 to 30 Hz  | about 1 s, repeated every ~15 to 25 s |
| Humpback whale | Song units       | 100 Hz to 4 kHz | variable, complex |

The MBARI recordings are also provided **decimated** to 2 kHz, which is plenty for blue and fin whales. A 2 kHz sample rate captures up to 1 kHz (the Nyquist limit `f_s / 2`).

---

## Step 3: The Spectrogram

Compute a short-time Fourier transform (as in E5):

```
S(f, t) = | sum over n of  w[n] * x[t + n] * exp(-2π i f n / N) |^2
```

Choices matter:

```
frequency resolution  Δf = f_s / N
time resolution       Δt ≈ N / f_s
```

You cannot have both. For a 20-second blue whale B call that sweeps slowly, use long windows (N giving Δf ≈ 0.5 Hz). For a 1-second fin whale pulse, use shorter windows. Overlap windows by 50 to 90% for a smooth image.

Display in dB, `10 log10(S)`, so quiet calls and loud ships appear on the same scale.

---

## Step 4: Removing the Background

Ocean noise changes slowly (shipping, weather). Calls are short. Normalise each frequency row by its running median over a few minutes:

```
S_norm(f, t) = S(f, t) / median over τ in [t - W, t + W] of S(f, τ)
```

This spectral equalisation flattens persistent noise like ship engine tones and makes transient calls stand out.

---

## Step 5: Detection

**Band energy detector.** Sum normalised energy in the species' band and threshold it:

```
E(t) = sum over f in [f_lo, f_hi] of  S_norm(f, t)
detect where E(t) > threshold
```

Fast, but triggers on anything loud in that band.

**Spectrogram correlation.** Build a kernel `K(f, t)` shaped like the expected call (for example, a line following the B call's frequency contour, with negative flanks). Cross-correlate:

```
R(t) = sum over f, τ of  K(f, τ) * S_norm(f, t + τ)
```

Peaks in `R(t)` mark calls. This is the 2D cousin of the matched filter in S6: you know the shape, so you search for it.

**Fin whale index.** Because fin whale pulses repeat regularly, a robust summary is the ratio of energy in the 20 Hz band to neighbouring bands averaged over hours:

```
FWI = E(18 to 22 Hz) / mean(E(10 to 14 Hz), E(30 to 34 Hz))
```

---

## Step 6: Measuring Performance

Hand-label a few hours of recordings. For each threshold, count:

```
precision = TP / (TP + FP)
recall    = TP / (TP + FN)
```

Plot precision against recall as the threshold varies (a precision-recall curve) and choose an operating point. For long-term monitoring, a stable detector with known performance matters more than a perfect one.

---

## Why Blue Whale Calls Are Getting Lower

Over the past decades, blue whale song frequencies have declined steadily worldwide, by several tenths of a hertz per year. One leading idea is that as populations recover from whaling, whales are closer together and can call more quietly; lower frequency at lower amplitude may be more efficient. The MBARI record also shows a clear seasonal cycle: blue whale calls peak in late summer and autumn when krill are abundant in Monterey Bay, and shift between day and night calling depending on whether they are feeding.

---

## What the Analysis Cannot Capture

| Limitation            | Why                                                   |
|-----------------------|-------------------------------------------------------|
| Number of whales      | Call counts depend on calling rate, not just numbers  |
| Distance              | A single hydrophone cannot range the source           |
| Overlapping noise     | Ships mask calls in the same band                     |
| New call types        | Template detectors miss what they were not built for  |

---

## The One-Line Summary

**Every species sings in its own shape.** Turn sound into a spectrogram, equalise away the steady noise, and correlate with the call's time-frequency template to pick out each whale in months of recordings.
