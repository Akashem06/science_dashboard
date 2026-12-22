# The Math Behind Bayesian Fitting

## The Big Idea

Least squares (O3, E1, S4) gives one best-fit answer and an error bar that assumes the errors are Gaussian and the problem is nearly linear. Many real problems are not like that: the aftershock decay exponent (E2) has a skewed uncertainty, the sea-level trend (O5) depends on an uncertain noise model, and a molecular clock (L4) depends on a fossil age that is itself uncertain.

The key claim is this:

> Bayesian inference treats every unknown as a **probability distribution**. Combine what you knew beforehand (the **prior**) with what the data say (the **likelihood**) and you get the **posterior**, the full range of parameter values consistent with both. MCMC draws samples from it, and those samples give honest error bars for anything you compute.

---

## Step 1: Bayes' Theorem

For parameters `θ` and data `D`:

```
p(θ | D) = p(D | θ) * p(θ) / p(D)
```

- `p(θ)` = **prior**: what you believe before seeing the data
- `p(D | θ)` = **likelihood**: how probable the data are, given the parameters (the same likelihood used in maximum likelihood fitting)
- `p(θ | D)` = **posterior**: what you believe afterward
- `p(D)` = **evidence**: a normalising constant, hard to compute but not needed for MCMC

Usually written as:

```
posterior ∝ likelihood × prior
```

---

## Step 2: Choosing Priors

Priors encode real knowledge or keep parameters in physically sensible ranges:

| Parameter                     | Reasonable prior                              |
|-------------------------------|-----------------------------------------------|
| Omori `p` (E2)                | Normal(1.1, 0.3), truncated to positive      |
| Sea-level trend (O5)          | Normal(0, 10) mm/yr, weakly informative      |
| Noise standard deviation      | Half-Normal or Exponential (must be positive) |
| Fossil calibration age (L4)   | Lognormal offset above the fossil's minimum age |

With plenty of data, the likelihood dominates and the prior matters little. With little data, the prior matters a lot, and that should be stated and checked (prior sensitivity analysis: refit with different priors and compare).

---

## Step 3: Why Sampling

For anything beyond simple models, the posterior has no closed form. We can compute its value up to a constant at any `θ`, but not integrate it. Instead, generate samples `θ^(1), θ^(2), ..., θ^(S)` distributed according to the posterior. Then any quantity of interest is a sample average:

```
E[g(θ) | D] ≈ (1/S) * sum_s g(θ^(s))
```

A 95% credible interval for `θ_1` is just the 2.5th and 97.5th percentiles of the samples. Uncertainty in derived quantities (the probability of an M5 aftershock, sea level in 2050) propagates automatically: compute it for every sample.

---

## Step 4: Markov Chain Monte Carlo

**Metropolis-Hastings** is the simplest MCMC algorithm:

1. Start at `θ_current`
2. Propose `θ_new = θ_current + small random step`
3. Compute the acceptance ratio:

```
A = p(θ_new | D) / p(θ_current | D) = [p(D | θ_new) p(θ_new)] / [p(D | θ_current) p(θ_current)]
```

4. Accept with probability `min(1, A)`; otherwise stay put
5. Repeat

The evidence `p(D)` cancels in the ratio. Over many steps, the chain visits each region in proportion to its posterior probability.

Metropolis is slow in many dimensions: random steps rarely go anywhere useful. **Hamiltonian Monte Carlo** (HMC) uses the gradient of the log posterior to make long, informed jumps, treating `θ` like a particle rolling on the surface `-log p(θ | D)`. **NUTS** (No-U-Turn Sampler) tunes HMC's trajectory length automatically. PyMC uses NUTS by default, computing gradients automatically.

---

## Step 5: Checking the Sampler

MCMC can fail silently. Always check:

**R-hat** (Gelman-Rubin): run several chains from different starting points and compare within-chain and between-chain variance:

```
R_hat = sqrt( Var_total / Var_within )
```

Should be below 1.01.

**Effective sample size**: consecutive samples are correlated. ESS estimates how many independent samples you effectively have:

```
ESS = S / (1 + 2 * sum over lags k of ρ_k)
```

Aim for several hundred at least for every parameter.

**Divergences**: HMC reports when it hits regions of very sharp curvature. Divergences mean the posterior is not being explored correctly; reparameterize the model (for example, non-centred parameterization for hierarchical models).

**Trace plots**: chains should look like fuzzy caterpillars, well mixed and overlapping, with no trends.

---

## Step 6: Posterior Predictive Checks

A good fit is one whose simulated data look like the real data. For each posterior sample `θ^(s)`, simulate a fake dataset:

```
D_rep^(s) ~ p(D | θ^(s))
```

Compare the real data to the spread of `D_rep`:

- plot the observed aftershock count curve over a band of simulated curves
- compute a test statistic `T(D)` (maximum, autocorrelation, number of zeros) for the real and replicated data

```
posterior predictive p-value = P( T(D_rep) ≥ T(D) )
```

Values near 0 or 1 mean the model systematically fails to reproduce that feature. This is how you check whether, say, a linear sea-level trend is adequate or acceleration is needed.

---

## Applying It to the Other Projects

| Project                | Bayesian model                                           | What it adds                              |
|------------------------|----------------------------------------------------------|-------------------------------------------|
| Aftershocks (E2)       | Poisson process with Omori rate, priors on K, c, p        | Full uncertainty on the forecast probability |
| Sea-level trend (O5)   | Linear trend + AR(1) noise, priors on φ and σ            | Trend uncertainty that includes the noise model's uncertainty |
| Molecular clock (L4)   | Distances with rate, fossil age as a prior distribution  | Divergence dates with calibration error included |

---

## Why Bayesian and Least-Squares Answers Often Agree

With flat priors, the posterior is proportional to the likelihood, so its peak (the MAP estimate) is the maximum likelihood estimate, which for Gaussian errors is the least-squares answer. With lots of data, the posterior becomes approximately Gaussian around that peak, with covariance equal to the inverse Hessian, the same error bars least squares gives. Bayesian methods differ, and earn their cost, when data are scarce, the posterior is skewed or multi-modal, parameters must respect constraints, or external knowledge (priors) should be included.

---

## What the Analysis Cannot Capture

| Limitation            | Why                                                    |
|-----------------------|--------------------------------------------------------|
| Wrong model           | The posterior is only as good as the likelihood       |
| Prior dependence      | Results with weak data reflect the prior               |
| Computational cost    | Each sample may require running a model (an ODE, a filter) |
| Sampler failures      | Undetected poor mixing gives false confidence         |

---

## The One-Line Summary

**Every unknown is a distribution, and samples are the answer.** Write the likelihood, state the prior, let MCMC draw from the posterior, check the chains, and check that the fitted model can reproduce the data.
