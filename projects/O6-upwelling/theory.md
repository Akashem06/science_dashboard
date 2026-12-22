# The Physics Behind Coastal Upwelling

## The Big Idea

Ocean Beach in July is about 13 C. San Diego, 750 km south, is around 21 C. Both face the same ocean. The difference is that in summer the wind off Northern California blows hard from the north, and on a rotating Earth that wind pushes the surface water **away** from the coast. Cold water from below rises to replace it.

The key claim is this:

> Wind along a coast drives surface water at **90 degrees to its right** (in the Northern Hemisphere). Compute that transport from buoy winds, and you can predict when cold, nutrient-rich water will surface, and when the phytoplankton will bloom days later.

---

## Step 1: Wind Stress

Wind pushes on the ocean through **wind stress**, a force per unit area. A standard bulk formula:

```
τ = ρ_air * C_D * |U| * U
```

where:
- `ρ_air ≈ 1.22 kg/m^3`
- `U` = wind vector at 10 m height
- `C_D` = drag coefficient, about 1.2 × 10^-3 (rises with wind speed, see Large and Pond 1981)

Because stress goes as `|U| * U`, doubling the wind quadruples the stress.

NDBC buoys measure wind at about 4 m height, so adjust to 10 m with a log profile:

```
U10 = U_z * ln(10 / z0) / ln(z / z0)        z0 ≈ 0.0002 m over open sea
```

---

## Step 2: Ekman Transport

In the surface layer the wind stress is balanced by the Coriolis force acting on the moving water. Integrated over the layer, the result is surprisingly simple:

```
M_x =  τ_y / (ρ_w * f)
M_y = -τ_x / (ρ_w * f)
```

where `f = 2Ω sin(φ)` is the Coriolis parameter (about 8.9 × 10^-5 per s at SF) and `M` is volume transport per unit length of coast (m^2/s).

The net transport is exactly 90 degrees to the right of the wind in the Northern Hemisphere. Within the layer, the current spirals with depth (the **Ekman spiral**), but you only need the total.

---

## Step 3: The Upwelling Index

Rotate the wind into coastline coordinates: alongshore (positive toward the north) and cross-shore. For the Central California coast, which runs roughly 150 degrees from true north:

```
τ_along = τ · (unit vector along coast)
```

The **coastal upwelling index** is the offshore Ekman transport:

```
CUI = -τ_along / (ρ_w * f)       [m^2/s, positive = upwelling]
```

often reported per 100 m of coastline as m^3/s. A northerly wind (blowing toward the south, `τ_along < 0`) gives positive CUI: water moves offshore and is replaced from below.

NOAA's newer **CUTI** and **BEUTI** indices use ocean model output to include cross-shore geostrophic flow and nitrate concentration, a useful comparison.

---

## Step 4: Lagged Correlation

Upwelling happens fast. The biological response is slower. To measure the delay, compute the cross-correlation between two daily series, say `CUI(t)` and chlorophyll `Chl(t)`:

```
r(τ) = sum [ (CUI(t) - mean) * (Chl(t + τ) - mean) ] / (N * σ_CUI * σ_Chl)
```

for lags `τ = 0, 1, 2, ... days`. The lag with the peak correlation is the typical response time.

Expected results:

| Response                      | Typical lag     |
|-------------------------------|-----------------|
| SST drop at buoy              | 0 to 2 days     |
| Nitrate increase              | 1 to 2 days     |
| Chlorophyll bloom (satellite) | 3 to 7 days     |

---

## Step 5: Significance With Autocorrelated Series

Both series are smooth (strongly autocorrelated), so a correlation of 0.3 may be meaningless. The number of effective degrees of freedom (Bretherton et al. 1999) is roughly:

```
N_eff ≈ N * (1 - r1_x * r1_y) / (1 + r1_x * r1_y)
```

where `r1_x`, `r1_y` are lag-1 autocorrelations. Test significance with `N_eff`, or with a phase-randomized surrogate: Fourier transform one series, randomize the phases (keeping the power spectrum), invert, recompute the correlation, and repeat 1,000 times.

Also remove the seasonal cycle first (see A1). Otherwise both series correlate simply because both peak in spring.

---

## Why Upwelling Makes the California Current So Productive

Deep water below about 100 m has accumulated nutrients (nitrate, phosphate, silicate) from sinking and decomposing organic matter. Sunlight is near the surface but nutrients are below. Upwelling connects the two. Eastern boundary upwelling systems (California, Peru, Canary, Benguela) cover about 1% of the ocean's surface but produce around 20% of the world's wild-caught fish.

Too much wind is not always better. If upwelling is too strong, phytoplankton are carried offshore before they can be grazed. Productivity peaks during **relaxation** periods between wind events.

---

## What the Analysis Cannot Capture

| Limitation             | Why                                                    |
|------------------------|--------------------------------------------------------|
| Cross-shore geostrophy | Ekman transport is only part of the vertical flux       |
| Cloud gaps             | Satellite chlorophyll is missing under fog              |
| Remote forcing         | Coastal-trapped waves from the south change thermocline depth |
| Biology                | Chlorophyll is a pigment, not a direct measure of biomass |

---

## The One-Line Summary

**On a spinning planet, wind pushes water sideways.** Northerly winds drive surface water offshore, cold nutrient-rich water rises to replace it, and the plankton bloom follows a few days behind.
