# The Math Behind the El Niño Index

## The Big Idea

Every few years the eastern tropical Pacific warms by 1 to 3 C. Rain shifts east, Peruvian fisheries collapse, California may get a wet winter, and global temperatures rise. That is El Niño. Its opposite, La Niña, is a cooling.

The key claim is this:

> El Niño is the **single biggest pattern of year-to-year variability** in global sea surface temperature. You can find it two ways: average the anomaly over a fixed box (the Niño 3.4 index), or let the data tell you its dominant pattern with PCA (the EOF method). Both give nearly the same answer.

---

## Step 1: The Physics, Bjerknes Feedback

Normally, trade winds blow east to west along the equator. They pile warm water up in the western Pacific and pull cold water up in the east. The warm west heats the air, it rises, flows east aloft, and sinks over the cold east: the **Walker circulation**.

If the trades weaken, warm water sloshes east, the east-west temperature contrast shrinks, which weakens the trades further. This positive feedback is the **Bjerknes feedback**:

```
weaker trades -> warmer east Pacific -> smaller E-W SST gradient -> weaker trades
```

It is eventually stopped by ocean waves (see O2) that carry the signal across the basin and reverse it, giving an oscillation every 2 to 7 years.

---

## Step 2: Anomalies

Raw SST is dominated by the seasonal cycle. Remove it by subtracting a monthly climatology (see A1):

```
SST'(x, y, t) = SST(x, y, t) - clim(x, y, month(t))
```

NOAA uses a 30-year base period updated every 5 years, so that long-term warming does not slowly leak into the index.

---

## Step 3: The Box Index, Niño 3.4

Average the anomaly over the region 5 S to 5 N, 170 W to 120 W, weighting each grid cell by its area:

```
w(y) = cos(latitude)

Niño34(t) = sum over box of  w * SST'  /  sum over box of  w
```

Then smooth with a 3-month running mean to get the **Oceanic Niño Index (ONI)**:

```
ONI(t) = (Niño34(t-1) + Niño34(t) + Niño34(t+1)) / 3
```

El Niño is declared when ONI ≥ +0.5 C for at least 5 consecutive overlapping seasons. La Niña when ONI ≤ -0.5 C.

---

## Step 4: Letting the Data Choose, EOF Analysis

A box is a human choice. **Empirical orthogonal functions** (EOFs, the climate name for principal component analysis) find the patterns that explain the most variance without being told where to look.

Arrange the anomaly data as a matrix: one row per month, one column per grid cell:

```
X  is  (n_time × n_space),  each column has mean zero
```

Weight each column by `sqrt(cos(latitude))` so that variance is area-weighted. Then compute the **singular value decomposition**:

```
X = U * Σ * V^T
```

- columns of `V` are the **EOFs**: spatial patterns
- columns of `U * Σ` are the **principal components (PCs)**: their time series
- `σ_k^2 / sum σ_j^2` is the fraction of variance explained by mode `k`

Equivalently, EOFs are eigenvectors of the spatial covariance matrix `C = X^T X / (n-1)`. SVD is more numerically stable and avoids forming the huge `C`.

---

## Step 5: Reading the Result

For tropical Pacific SST, EOF1 typically explains 40 to 50% of the variance. Its spatial pattern is a tongue of same-sign anomaly along the equator from the coast of South America westward. PC1 is almost identical to Niño 3.4 (correlation above 0.9).

Two checks:

**Sign** is arbitrary. SVD may return the pattern flipped. Flip it so that positive PC1 means warm east Pacific.

**Separation**. North's rule of thumb says two EOFs are distinguishable only if their eigenvalues differ by more than their sampling error:

```
δλ ≈ λ * sqrt(2 / N_eff)
```

If EOF2 and EOF3 have overlapping error bars, their patterns may be arbitrary mixtures.

---

## Why El Niño Is Not Perfectly Captured by One Mode

Not all El Niños look alike. Some peak near South America (eastern Pacific, or "canonical" events like 1997-98). Others peak in the central Pacific (Modoki events like 2004). A single EOF must represent both. EOF2 often captures the difference, a contrast between east and central Pacific. Combining PC1 and PC2 can distinguish the flavours.

---

## What the Analysis Cannot Capture

| Limitation           | Why                                                        |
|----------------------|------------------------------------------------------------|
| Physical meaning     | EOFs are statistical; orthogonality is imposed, not physics |
| Domain dependence    | Change the region, change the patterns                     |
| Trend leakage        | Global warming can appear as a spurious mode               |
| Early data           | Pre-1950 SST is sparse and heavily interpolated            |

---

## The One-Line Summary

**El Niño is the Pacific's loudest mode.** Remove the seasons, average a box or run an SVD, and the same oscillation falls out either way.
