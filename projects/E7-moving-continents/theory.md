# The Math Behind Reconstructing Moving Continents

## The Big Idea

Two hundred million years ago, all the continents were joined in Pangaea. Since then the Atlantic has opened, India has crossed the Indian Ocean and slammed into Asia, and Australia has broken free from Antarctica.

The key claim is this:

> Any motion of a rigid plate on a sphere is a **rotation about an axis through Earth's centre**. That axis meets the surface at an **Euler pole**. Chain together the right rotations and you can put every piece of crust back where it was at any time in the past.

---

## Step 1: Euler's Rotation Theorem

Euler proved in 1776 that any displacement of a rigid body on a sphere, keeping the centre fixed, is a single rotation about some axis. For plates, this means a whole continent's motion between two times is described by just three numbers:

```
pole latitude, pole longitude, rotation angle
```

Points near the pole move slowly. Points 90 degrees away move fastest.

---

## Step 2: Points as Vectors

Represent a location by a unit vector on the sphere:

```
r = [ cos(lat) cos(lon),  cos(lat) sin(lon),  sin(lat) ]
```

and the Euler pole by a unit vector `e` computed the same way.

---

## Step 3: Rotating a Point

**Rodrigues' rotation formula** rotates `r` by angle `θ` about axis `e`:

```
r' = r cos θ + (e × r) sin θ + e (e · r) (1 - cos θ)
```

As a matrix, `r' = R r` with:

```
R = I + sin θ * K + (1 - cos θ) * K^2

K = [  0   -e_z   e_y ]
    [  e_z   0   -e_x ]
    [ -e_y  e_x    0  ]
```

Then convert back to latitude and longitude:

```
lat' = asin(r'_z),     lon' = atan2(r'_y, r'_x)
```

To rotate a coastline, apply `R` to every vertex.

---

## Step 4: Quaternions, a Cleaner Form

Combining rotations is easier with **unit quaternions**:

```
q = [ cos(θ/2),  e * sin(θ/2) ]
```

A point is rotated by `r' = q r q*` (treating `r` as a pure quaternion). Two rotations combine by multiplication:

```
q_total = q2 * q1         (apply q1 first, then q2)
```

GPlates stores and interpolates rotations this way. Quaternions avoid gimbal-lock issues and can be smoothly interpolated (spherical linear interpolation, slerp) to get positions between tabulated times.

---

## Step 5: Rotation Hierarchies

Plate models store **relative rotations**: Africa relative to the mantle, South America relative to Africa, and so on, at a series of times. To find South America's position relative to a fixed frame at time `t`:

```
R_SAm_fixed(t) = R_Afr_fixed(t) * R_SAm_Afr(t)
```

Rotations do **not** commute: `R1 R2 ≠ R2 R1` in general, so the order matters. The GPlates rotation file (`.rot`) is a tree of these relationships, each line giving plate ID, time, pole latitude, pole longitude, angle and the plate it is relative to.

---

## Step 6: Instantaneous Velocities

For present-day motion, the rotation is described by an **angular velocity vector** `ω` (pole direction times rotation rate). The velocity of a point is:

```
v = ω × r * R_earth
```

with magnitude:

```
|v| = |ω| * R_earth * sin(Δ)
```

where `Δ` is the angular distance from the pole. This is how GPS velocities (E4) are converted into a plate-fixed frame. Relative to North America, the Pacific plate rotates about a pole near 49 N, 78 W (NUVEL-1A) at about 0.75 degrees per million years, which gives roughly 5 cm/yr at San Francisco.

---

## Where the Rotations Come From

Three main kinds of evidence constrain past rotations:

| Evidence                | What it gives                                     |
|-------------------------|---------------------------------------------------|
| Magnetic stripes (E6)   | Matching isochrons on both sides of a ridge give relative rotations |
| Fracture zones          | Trace small circles around the Euler pole        |
| Paleomagnetism          | Locked-in inclination gives paleolatitude, but not longitude |
| Hotspot tracks          | Chains like Hawaii-Emperor track the plate over the mantle |

The Hawaii-Emperor chain bends at about 47 Ma, which was long read as a change in Pacific plate motion, though part of it may be the hotspot itself drifting.

---

## Why Reconstructions Get Harder Into the Past

Oceanic crust is recycled by subduction. The oldest seafloor is only about 180 million years old. Before that, there are no magnetic stripes, and reconstructions rely on paleomagnetism, which constrains latitude but not longitude, and on geology matched across continents (mountain belts, fossils, rock ages). Pangaea is well constrained; earlier supercontinents like Rodinia are still debated.

---

## What the Analysis Cannot Capture

| Limitation          | Why                                                        |
|---------------------|------------------------------------------------------------|
| Plate deformation   | Rigid plates cannot model stretching or mountain building  |
| Absolute reference  | No fixed frame; mantle and hotspots move too               |
| Paleolongitude      | Not constrained by paleomagnetism                          |
| Lost crust          | Subducted seafloor takes its record with it                |

---

## The One-Line Summary

**Every plate motion is a rotation about a pole.** Turn latitude and longitude into vectors, apply Rodrigues' formula, chain the rotations in the right order, and the continents walk back to Pangaea.
