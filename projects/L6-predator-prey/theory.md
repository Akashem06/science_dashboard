# The Math Behind Predator-Prey Cycles

## The Big Idea

The Hudson's Bay Company bought lynx and snowshoe hare pelts from trappers for nearly a century. Plot the yearly counts and both populations rise and crash on a roughly 10-year cycle, with the lynx peak trailing the hare peak by a year or two.

The key claim is this:

> Predator and prey populations can drive each other in a loop: more prey feeds more predators, more predators eat down the prey, fewer prey starve the predators, and the prey recover. Two coupled **differential equations** capture this, and fitting them to data tests whether that story explains the cycle.

---

## Step 1: The Lotka-Volterra Equations

Let `x(t)` be prey and `y(t)` be predators:

```
dx/dt =  α x - β x y
dy/dt =  δ x y - γ y
```

where:
- `α` = prey growth rate (no predators, exponential growth)
- `β` = predation rate per encounter
- `δ` = how efficiently eaten prey become new predators
- `γ` = predator death rate (no prey, exponential decline)

The `x y` terms model encounters: proportional to how many of each there are (mass action).

---

## Step 2: Equilibrium and Oscillation

Setting both derivatives to zero gives a coexistence equilibrium:

```
x* = γ / δ,       y* = α / β
```

Linearize around it. The Jacobian at `(x*, y*)` is:

```
J = [   0        -β γ / δ ]
    [ δ α / β      0      ]
```

Its eigenvalues are purely imaginary:

```
λ = ± i sqrt(α γ)
```

So small perturbations oscillate with period:

```
T ≈ 2π / sqrt(α γ)
```

The system also has a conserved quantity:

```
V(x, y) = δ x - γ ln x + β y - α ln y = constant
```

Each trajectory is a closed loop around the equilibrium. Prey peaks come first, predator peaks follow a quarter period later.

---

## Step 3: The Problem With Lotka-Volterra

Because `V` is conserved, the amplitude of the cycle depends entirely on the starting point and never changes. Any small disturbance moves the system to a different loop permanently. Real populations do not behave like that. Two standard improvements:

**Logistic prey growth** (prey limited by food even without predators):

```
dx/dt = α x (1 - x / K) - ...
```

**Saturating predation** (Holling type II functional response: a predator can only eat so fast):

```
predation rate per predator = a x / (1 + a h x)
```

where `h` is handling time. Together these give the **Rosenzweig-MacArthur** model:

```
dx/dt = α x (1 - x/K) - a x y / (1 + a h x)
dy/dt = e a x y / (1 + a h x) - γ y
```

Depending on `K`, it settles to a steady state or to a **stable limit cycle**: an isolated loop that trajectories approach from either side. Increasing `K` (more food for prey) can destabilize the system into cycles, the "paradox of enrichment".

---

## Step 4: Solving Numerically

There is no closed-form solution, so integrate numerically with `scipy.integrate.solve_ivp` (adaptive Runge-Kutta, RK45, or LSODA for stiff cases):

```
def rhs(t, z, α, β, γ, δ):
    x, y = z
    return [α*x - β*x*y, δ*x*y - γ*y]
```

Check step-size tolerances: a too-loose `rtol` makes Lotka-Volterra loops slowly spiral in or out, which is numerical error, not biology.

---

## Step 5: Fitting the ODE to Data

Unknowns: rate parameters `θ = (α, β, γ, δ)` and initial conditions `(x0, y0)`. For observations `(x_obs(t_i), y_obs(t_i))`:

```
minimise  sum_i [ (log x_obs(t_i) - log x_model(t_i; θ))^2
               + (log y_obs(t_i) - log y_model(t_i; θ))^2 ]
```

Fitting in log space is better because population noise is multiplicative and the counts span orders of magnitude. Each evaluation of the cost requires solving the ODE, so this is nonlinear least squares with an ODE inside (`scipy.optimize.least_squares`).

Practical tips:
- Start from estimates read off the data: period gives `sqrt(α γ)`, mean levels give `x*`, `y*`
- Use several starting points, since the cost surface has many local minima
- **Trajectory matching** fits the whole path from one initial condition and is very sensitive to errors early on. **Gradient matching** smooths the data, estimates `dx/dt` directly, and regresses it on the right-hand side, which is faster and more robust as a first pass

---

## Step 6: Checking the Fit

Plot the data in the **phase plane** (`y` against `x`) as well as against time. Predator-prey interaction predicts counter-clockwise loops (prey rises, then predators, then prey falls, then predators fall). Compare models with AIC:

```
AIC = 2 k - 2 log L
```

and look at residuals for structure. LTER datasets (for example plankton or small mammal time series) provide modern tests with better sampling.

---

## Why the Lynx-Hare Story Is More Complicated

The pelt records count what trappers caught, not true population sizes, and trapping effort changed with fur prices. Field experiments in the Yukon (Krebs et al.) found that hare cycles are driven by both predators and food: adding food and excluding predators together prevented the crash, while either alone only softened it. Fitted Lotka-Volterra parameters on the pelt data famously suggest hares eat lynx in some intervals, a sign that the two-species model is missing something.

---

## What the Analysis Cannot Capture

| Limitation           | Why                                                   |
|----------------------|-------------------------------------------------------|
| Other species        | Real food webs have many interacting populations      |
| Observation process  | Counts and pelts are noisy, biased proxies           |
| Stochasticity        | Small populations fluctuate randomly                  |
| Spatial structure    | Migration between patches stabilises or destabilises cycles |

---

## The One-Line Summary

**Two populations chasing each other make a loop.** Write the encounters as `x y` terms, add saturation and limits to make the cycle stable, and fit the ODE to the counts to see whether the loop explains the data.
