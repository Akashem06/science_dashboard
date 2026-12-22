# The Physics Behind San Francisco Fog

## The Big Idea

San Francisco and Madrid sit at almost the same latitude (37.8 N vs 40.4 N), yet SF summers are grey and cool while Madrid bakes at 35 C. The difference is not the Sun. It is what sits next to each city.

The key claim is this:

> Fog forms when moist air is cooled to its **dew point**. SF has a cold ocean to do the cooling and a hot interior to pull that air inland. Madrid has neither.

To show this with data, we strip away the seasonal cycle everyone shares and look at what is left: the **anomaly**.

---

## Step 1: When Does Air Make Fog?

Air holds an amount of water vapour that depends on temperature. The saturation vapour pressure follows (approximately) the Magnus formula:

```
e_s(T) = 6.112 * exp(17.67 * T / (T + 243.5))      [hPa, T in C]
```

The **dew point** `Td` is the temperature at which the actual vapour pressure `e` equals `e_s`:

```
Td = 243.5 * ln(e/6.112) / (17.67 - ln(e/6.112))
```

Fog appears when the air temperature drops to the dew point:

```
dew point depression  D = T - Td   ->   fog when D ~ 0
```

Relative humidity is just the ratio:

```
RH = 100 * e / e_s(T)
```

So a station record of `T` and `Td` already tells us how close the air is to fog at every hour.

---

## Step 2: Why SF Air Gets Cooled

Along the California coast, northerly winds drive surface water offshore (see O6, upwelling), and cold water from below replaces it. Sea surface temperatures off SF in July are around 12 to 14 C.

Moist Pacific air moving over that cold water loses heat from below. Once it is cooled to its dew point, a layer of fog or low stratus forms: the **marine layer**.

Above it sits warm, dry, sinking air from the Pacific High. This gives a **temperature inversion**:

```
normal atmosphere:   T decreases with height  (about -6.5 C per km)
inversion:           T increases with height across a thin layer
```

Warm air on top of cold air is stable. The inversion acts like a lid, trapping the fog in a layer a few hundred metres thick.

---

## Step 3: Why the Fog Comes Inland

The Central Valley heats up to 35 to 40 C in summer. Hot air rises, lowering surface pressure inland. The ocean stays cold, so pressure is higher offshore. Air flows down the pressure gradient:

```
wind ~ (p_ocean - p_valley) / distance
```

The only sea-level gap in the coastal hills is the Golden Gate. The marine layer gets sucked through it, which is why the fog pours in each afternoon and is thickest on the hottest inland days.

Madrid sits 300 km inland on a 650 m plateau. No cold ocean, no marine layer, no gap. Its air is dry and the dew point depression is large almost all summer.

---

## Step 4: Climatology: The Average Year

To compare the two cities fairly we compute the **climatology**: the long-term average for each day of the year (and optionally each hour of the day).

```
clim(d) = mean of x(year, d) over all years
```

Daily values are noisy, so we smooth the climatology, typically with a 31-day running mean or by fitting a few annual harmonics:

```
clim(d) = c0 + sum over k=1..3 of [ a_k*cos(2π*k*d/365.25) + b_k*sin(2π*k*d/365.25) ]
```

This is the same least-squares trick used for tides (O3), with the year as the period.

---

## Step 5: Anomalies: What Is Left

The anomaly is the observation minus the climatology:

```
anom(year, d) = x(year, d) - clim(d)
```

Anomalies remove the shared seasonal cycle, so the remaining signal is weather and climate variability. A hot August day in SF that still has a negative temperature anomaly at the coast and a positive one in the valley is exactly the fog-pumping pattern.

Useful derived quantities:

| Quantity                | What it shows                               |
|-------------------------|---------------------------------------------|
| Monthly mean `T - Td`   | How close the air is to saturation          |
| Fraction of hours RH>95 | A proxy for fog frequency                   |
| Daily max T, coast vs valley | The pressure gradient that drives inflow |
| Cloud ceiling < 300 m   | Direct marine-layer signal at airports      |

---

## Why SF's Warmest Month Is September

In most of the Northern Hemisphere July is the warmest month. In SF it is September. In autumn the Central Valley cools, the pressure gradient weakens, and the fog stops being pulled in. Sunshine finally reaches the city. The climatology curve for SF has a flattened summer and a peak shifted late, which is a fingerprint of the marine layer.

---

## What the Analysis Cannot Capture

| Effect                    | Why it is missed                                     |
|---------------------------|------------------------------------------------------|
| Fog thickness             | Surface stations see only the bottom of the layer    |
| Microclimates             | A single station cannot resolve neighbourhood scale |
| Cause and effect          | Anomaly correlations do not prove the mechanism     |
| Station changes           | Instrument moves create artificial jumps             |

---

## The One-Line Summary

**Same latitude, different neighbours.** A cold ocean cools the air to its dew point, an inversion traps it, and a hot valley sucks it through the Golden Gate. Subtracting the climatology lets you see that story in the numbers.
