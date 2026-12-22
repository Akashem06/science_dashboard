# The Math Behind Species Distribution Models

## The Big Idea

Every species has a range of conditions it can tolerate: temperatures, rainfall, seasons. Where those conditions exist, it can live. As the climate warms, those conditions move, often uphill and poleward, and species follow or disappear.

The key claim is this:

> Combine where a species has been **observed** with maps of **climate**, fit a model of the probability of occurrence as a function of climate, then apply that model to **future climate** maps to predict where suitable habitat will be.

---

## Step 1: The Niche

Hutchinson (1957) defined a species' **niche** as the set of environmental conditions in which it can maintain a population. Two versions:

- **Fundamental niche**: everywhere the physiology allows
- **Realized niche**: where it actually lives, after competition, predators, and dispersal limits

Species distribution models (SDMs) estimate the realized niche from occurrence data. They are correlative, not mechanistic.

---

## Step 2: The Data

**Occurrences**: GBIF aggregates over 2 billion records from museums, surveys and citizen science (iNaturalist, eBird). Clean them:
- drop records with no coordinates or coordinates at 0,0 or at country centroids
- drop duplicates and records with high coordinate uncertainty
- **thin** spatially (keep one record per grid cell) to reduce sampling bias toward cities and roads

**Climate**: WorldClim provides 19 **bioclimatic variables** derived from monthly temperature and rainfall, at resolutions down to 30 arc-seconds (~1 km):

| Variable | Meaning                          |
|----------|----------------------------------|
| BIO1     | Annual mean temperature          |
| BIO5     | Max temperature of warmest month |
| BIO6     | Min temperature of coldest month |
| BIO12    | Annual precipitation             |
| BIO15    | Precipitation seasonality        |

Many are strongly correlated. Drop variables with pairwise `|r| > 0.7`, or use a variance inflation factor test, to keep the model interpretable.

---

## Step 3: Presence and Background

GBIF tells you where the species **was** seen, not where it **was not**. Absence of a record may only mean nobody looked. The standard approach uses **background points** (also called pseudo-absences): random locations within a region the species could plausibly have reached, describing the climate available.

The model then distinguishes "conditions where it occurs" from "conditions available".

---

## Step 4: Logistic Regression

The simplest SDM is a generalized linear model. For each point `i` with climate covariates `x_i`:

```
P(presence | x) = 1 / (1 + exp(-η)),     η = β0 + sum_k (β_k x_k + γ_k x_k^2)
```

The **quadratic terms** matter: a species usually has an optimum, with occurrence falling off on both sides. A negative `γ_k` gives a bell-shaped response:

```
optimum x_k* = -β_k / (2 γ_k)
```

Fit by maximum likelihood:

```
log L = sum_i [ y_i log p_i + (1 - y_i) log(1 - p_i) ]
```

With presence-background data, the output is a relative suitability score, not a true probability of occurrence, unless you know the prevalence.

**MaxEnt** is closely related: it finds the distribution over the landscape with maximum entropy subject to matching the mean of each covariate at presence points. It is mathematically equivalent to a Poisson point process model (see A6) with a log-linear intensity, fitted with regularization (a lasso penalty).

---

## Step 5: Evaluating the Model

Split occurrences into training and test sets. Random splits overstate performance because nearby points are similar, so use **spatial block cross-validation**: divide the region into blocks and hold out whole blocks.

The **AUC** (area under the ROC curve) is the probability that a random presence gets a higher score than a random background point:

```
AUC = P(score(presence) > score(background))
```

0.5 is random, above 0.8 is good. With background points, AUC cannot reach 1, so use it to compare models, not as an absolute measure.

The **Boyce index** is a presence-only alternative: does the fraction of test presences rise with predicted suitability?

---

## Step 6: Projecting to the Future

WorldClim also provides future climate from CMIP6 models under different emissions scenarios (SSPs). Apply the fitted model to those layers:

```
suitability_future(location) = f(climate_future(location); β_hat)
```

Then compare: habitat gained, lost and retained. Range centroids and elevation limits often shift by tens to hundreds of kilometres poleward, or tens to hundreds of metres upward.

Always use **several climate models**, since their projections differ, and report the spread.

---

## Why Range Shifts Are Already Visible

California's mountains have century-old baselines: Joseph Grinnell surveyed small mammals and birds in Yosemite and other sites from 1904 to 1940. Resurveys around 2003 to 2010 found that about half of the mammal species had shifted their ranges upslope, by about 500 m on average for high-elevation species, consistent with the ~3 C warming of minimum temperatures over the century. Species that could not move higher lost range.

---

## What the Analysis Cannot Capture

| Limitation                | Why                                                   |
|---------------------------|-------------------------------------------------------|
| Extrapolation             | Future climates may have no present-day analogue      |
| Dispersal                 | Suitable habitat may be unreachable                   |
| Biotic interactions       | Competitors, prey and diseases also move              |
| Sampling bias             | Records cluster near roads and people                 |

---

## The One-Line Summary

**Where it lives tells you what it tolerates.** Fit occurrence against climate, check the fit with spatial cross-validation, and run the fitted niche on future climate maps to see where the species may need to go.
