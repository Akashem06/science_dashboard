# The Math Behind Determining an Asteroid's Orbit

## The Big Idea

A telescope sees an asteroid as a dot that moves against the stars. Each observation gives only two numbers: where it is in the sky (right ascension and declination). It says nothing about how far away the asteroid is. Yet from a handful of such points, astronomers work out its full orbit and can tell whether it will hit Earth decades from now.

The key claim is this:

> An orbit around the Sun is fixed by **six numbers**. Each observation gives two. With three or more observations, guess the orbit, predict where the asteroid should have appeared, and adjust the six numbers by **nonlinear least squares** until predictions and observations agree.

---

## Step 1: Kepler's Laws

Under the Sun's gravity alone, an asteroid moves on an ellipse with the Sun at one focus. The six **orbital elements**:

| Element | Symbol | Meaning                                  |
|---------|--------|------------------------------------------|
| Semi-major axis | a | Size of the ellipse                    |
| Eccentricity    | e | Shape (0 = circle)                     |
| Inclination     | i | Tilt relative to Earth's orbit        |
| Longitude of ascending node | Ω | Where it crosses the ecliptic going north |
| Argument of perihelion | ω | Orientation of the ellipse in its plane |
| Mean anomaly at epoch  | M0 | Where it is along the orbit at time t0 |

Kepler's third law gives the period:

```
P = 2π * sqrt(a^3 / μ),       μ = G * M_sun
```

Equivalently, the state vector (position `r` and velocity `v` at one time) is six numbers. The two descriptions convert back and forth.

---

## Step 2: Position at Any Time, Kepler's Equation

Mean anomaly grows linearly with time:

```
M(t) = M0 + n * (t - t0),       n = sqrt(μ / a^3)
```

The **eccentric anomaly** `E` is found from **Kepler's equation**:

```
M = E - e * sin(E)
```

This has no closed-form solution. Solve with Newton's method:

```
E_{k+1} = E_k - (E_k - e sin E_k - M) / (1 - e cos E_k)
```

starting from `E_0 = M`. It converges in a few iterations for `e < 0.9`. Then position in the orbital plane:

```
x' = a * (cos E - e)
y' = a * sqrt(1 - e^2) * sin E
```

Rotate into the ecliptic frame with three rotations: `R_z(-Ω) R_x(-i) R_z(-ω)`.

---

## Step 3: From Position to Sky Coordinates

The asteroid is observed from Earth, not the Sun:

```
ρ = r_asteroid - r_observer
```

where `r_observer` is Earth's heliocentric position (from JPL ephemerides) plus the observatory's position on the Earth. Then:

```
RA  = atan2(ρ_y, ρ_x)
Dec = asin(ρ_z / |ρ|)
```

(in the equatorial frame, after rotating from ecliptic by the obliquity 23.44 degrees).

**Light time**: light left the asteroid `|ρ|/c` before it arrived, so evaluate the asteroid's position at `t - |ρ|/c`. Iterate once or twice.

---

## Step 4: The First Guess

Nonlinear least squares needs a starting point. **Gauss's method** (1801, used to recover Ceres) takes exactly three observations. It writes the middle position as a combination of the other two:

```
r2 ≈ c1 * r1 + c3 * r3
```

which yields a polynomial equation of degree 8 in the unknown distance `r2`. Solving it gives the three positions, and from two positions and the time between them, a velocity. That is a full state vector.

A simpler practical alternative: assume a range of distances and pick the one giving a bound orbit consistent with the motion (systematic ranging).

---

## Step 5: Differential Correction

Now refine. Unknowns are six parameters `x` (state vector at epoch). For each observation `j` we have residuals:

```
r_j = [ (RA_obs - RA_pred) * cos(Dec),   Dec_obs - Dec_pred ]
```

Linearize around the current guess:

```
r ≈ r(x0) - A * Δx,       A = ∂(RA, Dec) / ∂x
```

The Jacobian `A` can be computed by finite differences: nudge each element, re-predict, divide. Solve weighted least squares:

```
Δx = (A^T W A)^-1 A^T W r
x1 = x0 + Δx
```

with `W` = inverse of the observation variances (about 0.3 to 1 arcsecond for modern data). Iterate until the RMS residual stops falling. This is Gauss-Newton, as in E1, but in six dimensions with a much more nonlinear model. Reject observations with residuals above about 3σ and refit.

---

## Step 6: Uncertainty

The covariance of the fitted elements is:

```
Cov(x) = (A^T W A)^-1
```

The uncertainty grows along the orbit over time, mostly in where the asteroid is along its path (mean anomaly), creating a long thin **line of variations**. To assess an impact risk, sample thousands of orbits from this covariance (Monte Carlo "virtual asteroids"), propagate them forward and count how many hit Earth.

---

## Why Short Arcs Are Dangerous

A newly discovered asteroid may be observed over just one night. Over such a short arc, the motion looks almost straight, and many orbits fit equally well, from a nearby small rock to a distant large one. `A^T W A` is nearly singular. That is why initial impact probabilities sometimes rise before falling to zero: as more observations arrive, the uncertainty region shrinks and slides off the Earth.

---

## What the Analysis Cannot Capture

| Limitation             | Why                                                  |
|------------------------|------------------------------------------------------|
| Planetary perturbations| Pure Kepler ignores Jupiter; real codes integrate N-body |
| Yarkovsky effect       | Thermal radiation pushes small asteroids slightly   |
| Outgassing             | Comets have non-gravitational forces                 |
| Biased star catalogues | Older astrometry has systematic errors (fixed by Gaia) |

---

## The One-Line Summary

**Six numbers, two per observation, least squares does the rest.** Solve Kepler's equation to predict where the asteroid should be, compare with where it was seen, and iterate the orbit until they agree.
