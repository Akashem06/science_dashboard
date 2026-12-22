# The Physics Behind a Weather Balloon Sounding

## The Big Idea

Twice a day, at about 900 sites worldwide, someone releases a balloon carrying a radiosonde. It reports temperature, humidity, pressure and wind as it rises to 30 km. That single vertical profile tells you whether a thunderstorm can form today.

The key claim is this:

> A storm forms when a rising blob of air stays **warmer than its surroundings**. Compare the temperature a parcel would have if lifted against the temperature actually measured, and the area between the curves is the storm's fuel.

---

## Step 1: Pressure as the Vertical Coordinate

Meteorologists use pressure instead of height. The two are linked by **hydrostatic balance**:

```
dp/dz = -ρ*g
```

Combined with the ideal gas law `p = ρ*R_d*T`, this integrates to the **hypsometric equation**, giving the thickness between two pressure levels:

```
z2 - z1 = (R_d * T_mean / g) * ln(p1 / p2)
```

where `R_d = 287 J/(kg K)` and `T_mean` is the layer's mean temperature. Warm layers are thicker.

---

## Step 2: How a Dry Parcel Cools

Lift a parcel of air without letting it exchange heat with its surroundings. It expands as pressure falls and cools. From the first law of thermodynamics:

```
dry adiabatic lapse rate   Γ_d = g / c_p ≈ 9.8 C per km
```

A useful conserved quantity is **potential temperature**, the temperature the parcel would have if brought adiabatically to 1000 hPa:

```
θ = T * (1000 / p)^(R_d / c_p)        with R_d/c_p ≈ 0.286
```

A dry parcel keeps the same `θ` as it rises or sinks. Lines of constant `θ` are the **dry adiabats** on a thermodynamic diagram.

---

## Step 3: When the Parcel Saturates

As the parcel cools, it reaches its dew point at the **lifting condensation level (LCL)**. A good approximation for its height:

```
z_LCL ≈ 125 m * (T - Td)        (T, Td at the surface in C)
```

Above the LCL, water condenses and releases latent heat. The parcel now cools more slowly, along the **moist adiabat**:

```
Γ_m ≈ 4 to 7 C per km   (depends on temperature)
```

The moist adiabat is computed by integrating the conservation of equivalent potential temperature:

```
θ_e ≈ θ * exp(L_v * r_s / (c_p * T))
```

where `L_v` is latent heat of vaporization and `r_s` is the saturation mixing ratio.

---

## Step 4: The Skew-T Diagram

A Skew-T log-P diagram plots temperature against `ln(p)`, with isotherms tilted 45 degrees so the profile does not lean off the page. On it you draw:

- the **environmental temperature** curve (measured)
- the **dew point** curve (measured)
- the **parcel path**: dry adiabat from the surface to the LCL, then moist adiabat above

Where the parcel path is to the right of the environment, the parcel is warmer and buoyant.

---

## Step 5: CAPE and CIN

Buoyancy per unit mass is:

```
B = g * (T_parcel - T_env) / T_env
```

Integrating it over height gives energy:

```
CAPE = ∫ from LFC to EL of  g * (T_p - T_e) / T_e  dz       (positive area)
CIN  = ∫ from surface to LFC of  g * (T_p - T_e) / T_e  dz   (negative area)
```

- **LFC** (level of free convection): where the parcel first becomes warmer than its surroundings
- **EL** (equilibrium level): where it becomes cooler again, roughly the storm top

Using the hypsometric relation, the integral is usually done in pressure:

```
CAPE = R_d * ∫ (T_p - T_e) d(ln p)
```

The theoretical maximum updraft speed is:

```
w_max = sqrt(2 * CAPE)
```

| CAPE (J/kg) | Interpretation       |
|-------------|----------------------|
| < 300       | Little convection    |
| 300 to 1000 | Weak storms          |
| 1000 to 2500| Moderate storms      |
| > 2500      | Strong to severe     |

---

## Why the Bay Area Rarely Gets Thunderstorms

Summer soundings at Oakland (OAK) show a strong inversion at a few hundred metres, the top of the marine layer. A surface parcel lifted into that inversion is immediately colder than its surroundings, giving large CIN. Above, the air is dry and sinking, so even if you could lift the parcel past the lid, there is little CAPE. Compare a summer sounding from Denver or Oklahoma and the parcel curve swings well to the right of the environment.

---

## Why Wind Shear Matters

CAPE tells you how strong an updraft can be. **Wind shear**, the change in wind with height, tells you how organized the storm will be. With weak shear, rain falls back into the updraft and kills it in under an hour. With strong shear, the updraft tilts away from its own rain and can rotate (a supercell). Bulk shear is simply:

```
shear_0_6km = |V(6 km) - V(surface)|
```

---

## What the Analysis Cannot Capture

| Limitation            | Why                                                   |
|-----------------------|-------------------------------------------------------|
| Balloon drift         | The sonde moves tens of km downwind as it rises       |
| Twice-daily snapshot  | Afternoon heating is missed by 00 and 12 UTC launches |
| Entrainment           | Real parcels mix with dry air and lose buoyancy       |
| Triggering            | CAPE needs something (a front, terrain) to lift the air |

---

## The One-Line Summary

**A storm is a parcel that stays warmer than the air around it.** Draw the parcel's path against the measured profile, and the area between them is the energy available for convection.
