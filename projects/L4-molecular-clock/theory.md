# The Math Behind the Molecular Clock

## The Big Idea

In 1962, Zuckerkandl and Pauling noticed that the number of differences in haemoglobin between species was roughly proportional to how long ago they split according to fossils. Mutations accumulate at a roughly steady rate, like ticks of a clock.

The key claim is this:

> Genetic distance equals **2 × rate × time**. If you can pin down the rate using a split whose age is known from fossils, you can date splits with no fossil record at all.

---

## Step 1: Why a Clock Exists

Most mutations that become fixed in a population are **neutral**, neither helping nor hurting. Kimura's neutral theory gives a striking result. In a population of size `N` with mutation rate `μ` per site per generation:

```
new mutations per generation = 2 N μ          (diploid)
probability each one fixes   = 1 / (2 N)

substitution rate  k = 2 N μ × 1 / (2 N) = μ
```

The population size cancels. Neutral substitutions accumulate at exactly the mutation rate, regardless of population size. That is why a clock can tick steadily across very different species.

---

## Step 2: Distance and Time

Two species that split `T` years ago have each been accumulating substitutions along their own lineage for `T` years:

```
d = 2 * r * T
```

where `d` is substitutions per site (corrected for multiple hits, see L3) and `r` is substitutions per site per year. Rearranged:

```
T = d / (2 r)
```

---

## Step 3: Calibration

`r` is not known in advance. Find a pair of species whose split is dated by fossils, `T_cal`:

```
r = d_cal / (2 * T_cal)
```

Then for any other pair:

```
T = d / (2 r) = T_cal * (d / d_cal)
```

TimeTree compiles published divergence estimates, useful for picking calibrations and checking your results.

Fossils give **minimum ages**: the oldest known fossil of a lineage proves it existed by then, but the split could be older. So calibrations are better expressed as distributions (for example, a lognormal with its minimum at the fossil age) than single numbers.

Classic rates:

| Marker                    | Rate (approximate)                         |
|---------------------------|--------------------------------------------|
| Mammal mitochondrial DNA  | ~2% divergence per million years (pairwise) |
| Mammal nuclear, neutral sites | ~0.1 to 0.2% per million years per lineage |

---

## Step 4: Testing the Clock

Not all lineages tick at the same rate. Small animals with short generations often evolve faster per year. The **relative rate test** uses an outgroup `O` to compare two lineages `A` and `B`:

```
if the clock holds:   d(A, O) ≈ d(B, O)
```

Compute the difference and its standard error (by bootstrap over sites). A difference significantly different from zero rejects a strict clock for that pair.

A more general test is a **likelihood ratio test**: fit the tree with and without the constraint that all tips are equidistant from the root:

```
LR = 2 * (log L_unconstrained - log L_clock)
```

compare with a chi-squared distribution with `n - 2` degrees of freedom (`n` taxa).

---

## Step 5: Regression Approach

With several calibrations, plot genetic distance against calibration age for each calibrated pair:

```
d_i = 2 r T_i + ε_i
```

Fit `r` by least squares through the origin:

```
r_hat = sum(d_i * T_i) / (2 * sum(T_i^2))
```

Scatter around the line shows rate variation. Predict uncalibrated nodes with prediction intervals, not just a point estimate. Errors in calibration ages propagate directly into every date.

---

## Step 6: Relaxed Clocks

Modern dating lets each branch have its own rate, drawn from a distribution:

```
r_branch ~ LogNormal(log r_mean, σ^2)       (uncorrelated relaxed clock)
```

Combined with fossil calibration distributions, this is fitted with Bayesian MCMC (BEAST, MCMCTree; see X3). The output is a posterior distribution of ages for every node, with credible intervals that honestly include rate variation and calibration uncertainty.

---

## Why Mitochondrial DNA Ticks Fast

Mitochondrial DNA mutates about 5 to 10 times faster than nuclear DNA in animals. It is copied more often, has less effective repair, and sits near the cell's main source of reactive oxygen. That makes it useful for dating recent splits (within the last few million years) but it saturates quickly for older ones, where corrected distances become unreliable.

---

## What the Analysis Cannot Capture

| Limitation              | Why                                                     |
|-------------------------|---------------------------------------------------------|
| Rate variation          | Strict clocks are often rejected                       |
| Calibration error       | Fossil ages and placements are uncertain               |
| Saturation              | Deep splits have too many multiple hits                 |
| Ancestral polymorphism  | Gene divergence predates species divergence             |

---

## The One-Line Summary

**Distance is twice the rate times the time.** Neutral mutations tick at a steady rate, a fossil-dated split sets the rate, and dividing any other distance by it gives a date.
