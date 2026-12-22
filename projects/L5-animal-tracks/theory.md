# The Math Behind Decoding Animal Movement

## The Big Idea

A GPS collar on an elk, a tag on an albatross, a transmitter on a shark: each produces a sequence of positions. Looking at the track, you can often see the behaviour. Tight loops where the animal is feeding, long straight runs where it is travelling.

The key claim is this:

> Movement can be described by two numbers per step: **step length** and **turning angle**. Different behaviours produce different distributions of those numbers. A **hidden Markov model** assumes the animal switches between a few unseen behavioural states and works out which state it was most likely in at every step.

---

## Step 1: From Positions to Steps

Movebank provides time-stamped positions. First project latitude and longitude to a flat coordinate system in metres (for example UTM). Many trackers fix positions at irregular times; regularise them to a fixed interval by interpolation or use a continuous-time model (`crawl`).

For positions `z_t = (x_t, y_t)`:

```
step length      l_t = |z_{t+1} - z_t|
heading          φ_t = atan2(y_{t+1} - y_t, x_{t+1} - x_t)
turning angle    θ_t = wrap(φ_t - φ_{t-1})          in (-π, π]
```

---

## Step 2: Random Walks

The simplest model: each step's length and direction are random and independent. A **correlated random walk** keeps the turning angles clustered around 0, so the animal tends to keep going in the same direction.

Expected squared distance from the start after `n` steps (Kareiva and Shigesada 1983):

```
E[R_n^2] = n E[l^2] + 2 E[l]^2 * (c / (1 - c)) * (n - (1 - c^n) / (1 - c))
```

where `c = E[cos θ]`. For `c = 0` (uncorrelated) this is `n E[l^2]`: displacement grows as `sqrt(n)`, pure diffusion. For `c` near 1, movement is nearly ballistic for many steps.

---

## Step 3: Distributions for Steps and Turns

Step lengths are positive and skewed. Use a **gamma** (or Weibull) distribution:

```
l ~ Gamma(shape k, scale s),        mean = k s
```

Turning angles are circular. Use the **von Mises** distribution, the circular analogue of the normal:

```
f(θ | μ, κ) = exp(κ cos(θ - μ)) / (2π I_0(κ))
```

where `κ` is concentration (large `κ` means directed movement, `κ = 0` means uniform turning) and `I_0` is a modified Bessel function.

---

## Step 4: The Hidden Markov Model

Suppose there are `N` behavioural states (typically 2 or 3: for example **resting**, **foraging**, **travelling**). At each step:

1. The animal is in state `S_t`, which we cannot observe.
2. The state follows a Markov chain with transition matrix:

```
Γ[i, j] = P(S_{t+1} = j | S_t = i)
```

3. Given the state, the observation `y_t = (l_t, θ_t)` comes from that state's distributions:

```
f_j(y_t) = Gamma(l_t | k_j, s_j) * vonMises(θ_t | 0, κ_j)
```

Travelling: long steps, high `κ`. Foraging: short steps, low `κ`.

---

## Step 5: The Likelihood, Forward Algorithm

The probability of the whole track sums over all possible state sequences, which is `N^T` paths. The **forward algorithm** computes it efficiently with matrix products:

```
α_1 = δ ∘ P(y_1)
α_t = (α_{t-1} Γ) ∘ P(y_t)

L = sum of α_T
```

where `δ` is the initial state distribution, `P(y_t)` is the vector of `f_j(y_t)` and `∘` is element-wise multiplication. In practice scale `α_t` at each step (or work in logs) to avoid numerical underflow over thousands of steps.

Maximize `log L` over all parameters (`k_j, s_j, κ_j, Γ`) with a numerical optimizer. Use several random starting values, since the likelihood surface has local maxima. The `momentuHMM` and `hmmlearn` libraries, or about 50 lines of NumPy, do this.

---

## Step 6: Decoding the States

**Viterbi algorithm**: the single most likely state sequence. Replace sums with maxima in the forward recursion and keep back-pointers:

```
v_t(j) = max over i of [ v_{t-1}(i) Γ[i, j] ] * f_j(y_t)
```

Trace back from the best final state.

**State probabilities**: the forward-backward algorithm gives `P(S_t = j | all data)` at each step, which shows uncertainty, not just a single answer.

Colour the track by decoded state. Then add covariates: let `Γ` depend on time of day, distance to water or temperature through a multinomial logit, to ask what drives behaviour switches.

---

## Why Some Animals Use Lévy Flights

Some foraging animals (albatrosses, sharks, bees) have step length distributions with heavy tails: mostly short steps but occasional very long ones, approximating a power law `P(l) ∝ l^(-μ)` with `μ ≈ 2`. Theory suggests this is an efficient strategy for finding sparse, randomly distributed food. The claim is controversial: early studies used flawed fits (see E3 for power-law pitfalls), and an HMM with two states, each with an ordinary distribution, can produce the same heavy tail. Fitting both and comparing by AIC is the honest test.

---

## What the Analysis Cannot Capture

| Limitation            | Why                                                   |
|-----------------------|-------------------------------------------------------|
| What states mean      | HMM states are statistical; labels need field knowledge |
| Choosing N            | AIC often favours too many states                     |
| Location error        | GPS noise creates fake short steps and random turns   |
| Irregular fixes       | Missing data breaks the fixed time step               |

---

## The One-Line Summary

**Behaviour leaves a signature in steps and turns.** Model each behaviour as its own distribution, let a hidden Markov chain switch between them, and the forward algorithm and Viterbi decoding reveal what the animal was doing.
