# Open questions in physical oceanography and sea level (public data, one laptop)

Research date: 2026-11-30. About 18 tool calls. Confidence labels: HIGH = searched and found clear evidence the gap is open; MED = searched, found nothing directly, but search was shallow; LOW = based on absence of results in one query only.

## 1. Secular changes in tides (M2 trends, tidal range, dredging, sea-level rise), esp. South Asia / Bay of Bengal

### Takeaway
Global and North Atlantic / North American M2 trends are well reviewed (Haigh et al. 2020; Talke and Jay 2020), and the northern Bay of Bengal (Bangladesh gauges, Hooghly/Pussur model work) has some recent studies. I found no station-level secular M2 / tidal range trend analysis for Indian peninsular ports (Mumbai, Chennai, Visakhapatnam, Kochi) or a systematic year-by-year harmonic analysis across all UHSLC Indian Ocean gauges with nodal correction. That gap looks real but should be confirmed against Devlin, Pan and Lin (2020).

### Cited Findings
- Haigh et al. (2020), "The Tides They Are A-Changin'", Reviews of Geophysics 58, e2018RG000636: reviews non-astronomical tidal changes; reports widespread, sometimes regionally coherent positive and negative trends in tidal constituents during the 19th to early 21st centuries, and says attributing them has proven difficult. ([Southampton eprint PDF](https://eprints.soton.ac.uk/436715/2/2018RG000636.pdf); [record](https://eprints.soton.ac.uk/436715))
- Talke and Jay (2020), "Changing Tides: The Role of Natural and Anthropogenic Factors", Annu. Rev. Mar. Sci. 12:121 to 151: largest changes are in estuaries and tidal rivers, driven by changes in depth, roughness, width, length (wetland reclamation, channel dredging); shallow strongly damped systems are most prone to amplification because a small depth increase gives a large drop in effective friction. ([PDXScholar](https://pdxscholar.library.pdx.edu/cengin_fac/510))
- Ray found M2 amplitude increasing and S2 decreasing in the Gulf of Maine; local factors (station timekeeping changes, processing, morphodynamics) often drive apparent trends. (secondhand via review snippet, [Springer review](https://link.springer.com/10.1007/s40641-016-0044-8))
- North Atlantic M2 study (Ocean Science 2021): yearly harmonic analysis with 18.6-yr nodal modulation removed; most trends positive, up to 2.5 mm/yr at Wilmington since 1910; secular M2 changes of a few cm per century. ([OS 17, 17, 2021](https://os.copernicus.org/articles/17/17/2021/))
- A 2024 Communications Earth and Environment paper examines ocean warming / stratification effects on internal tides as a large-scale driver of M2 change. ([Nature CEE PDF](https://www.nature.com/articles/s43247-024-01432-5.pdf)) (only snippet seen)
- Northern Bay of Bengal: study of five Bangladesh gauges found M2 amplitude changed in magnitude and pattern after 1993, tracking mean sea level; companion work attributes about 71 to 90% of tidal range change to M2 amplification under sea-level rise. ([ScienceDirect, ECSS 2022](https://www.sciencedirect.com/science/article/abs/pii/S0272771422001408); [ResearchGate](https://www.researchgate.net/publication/360395718_Tidal_variations_associated_with_sea_level_changes_in_the_Northern_Bay_of_Bengal))
- Model study of the head Bay of Bengal: Hooghly amplifying, Pussur damping, friction is the main driver; mean range about 3.2 m in the Hooghly region vs 4.8 m near the Meghna mouth. ([Cont. Shelf Res. 2020](https://www.sciencedirect.com/science/article/abs/pii/S0278434320302442))
- Devlin, Pan and Lin (2020, JGR): 73 Indian Ocean tide gauges, tidal variability correlated with sea-level variability at multiple timescales; states the Indian Ocean is less studied due to sparse gauges. Whether it reports station M2 secular trends for Indian ports was NOT confirmed. (search snippet; paper not fetched)

### Inferences
- The closest existing work for South Asia is (a) Devlin et al. 2020 (tide/sea-level covariance, not dredging attribution) and (b) Bangladesh gauge studies (national BIWTA/BWDB gauges, partly non-public). Indian peninsular ports with long UHSLC/PSMSL hourly records plus documented harbour deepening (e.g. Mumbai, Chennai, Visakhapatnam, Kolkata/Garden Reach on the Hooghly) look unstudied for dredging-attributed tidal change. Confidence open: MED. Searches run: "secular trend M2 tidal constituent Indian tide gauges Mumbai Chennai Visakhapatnam", "tidal range change Bay of Bengal tide gauge Bangladesh Hooghly M2 trend".
- Method fits the user's existing O3 harmonic tool directly: yearly harmonic fits, nodal correction, then the O5 AR(1) trend machinery on the yearly M2 amplitude/phase series. A "breakpoint at known dredging date" test (step plus trend change, like NOAA's earthquake model in Zervas 2009 eq. 7) is a natural bridge.
- Tractability: HIGH for one person (hourly UHSLC data, no modelling needed for detection; attribution to dredging needs port dredging history, which is the hard part).

### Gaps
- Did not fetch Devlin et al. 2020 full text to check whether Indian station M2 trends are tabulated. Must check before claiming novelty.
- Did not check Woodworth's 2010 global "survey of recent changes in the main components of the ocean tide" station list for Indian Ocean coverage.
- UHSLC Indian hourly record lengths and gaps not verified here.

## 2. Sea-level trend uncertainty: AR(1) vs power-law / GGM; is "NOAA 95% is really 1-sigma" documented?

### Takeaway
NOAA's own documentation (Zervas 2009) states the published 95% CI is 1.96 times the AR(1) standard error. So the user's finding (NOAA "95%" numerically equals a 1-sigma AR(1) SE) contradicts NOAA's written method. I found no paper documenting this discrepancy. One independent hint supports it: Wang (2023, GJI) shows NOAA's "95%" at Galveston Pleasure Pier (0.88 mm/yr) is smaller than PSMSL's 1-sigma (1.25 mm/yr). Separately, the literature agrees AR(1) itself underestimates trend uncertainty by about 1.3 to 2x relative to power-law/GGM noise.

### Cited Findings
- NOAA method (Zervas 2009, NOS CO-OPS 053): monthly MSL fitted as trend plus 12 monthly means plus AR(1) term (eq. 4); SE inflation approximated by sqrt((1+phi)/(1-phi)) (eq. 5); verbatim: "The 95% confidence intervals are 1.96 times the standard error above and below the derived value." Lag-1 autocorrelation ranges 0.2 to 0.9 across stations. ([NOAA repository PDF](https://repository.library.noaa.gov/view/noaa/2565/noaa_2565_DS1.pdf), text extracted locally with pdftotext)
- Zervas (2001, NOS CO-OPS 036) derived an empirical inverse power relationship between trend SE and record length. ([NOAA repository](https://repository.library.noaa.gov/view/noaa/2565))
- EPA indicator documentation: NOAA's 95% CI is about +/-0.5 mm/yr for about 50-yr records; EPA obtained updated analyses from Zervas. ([EPA tech doc 2021](https://www.epa.gov/sites/default/files/2021-04/documents/sea-level_td.pdf))
- Wang (2023), GJI 235(2):1420 to 1433, "The 95 per cent confidence interval for the mean sea-level change rate derived from tide gauge data": SSA plus effective-sample-size method on 1,160 PSMSL records and 135 NOAA stations; says PSMSL reports a corrected SE "approximately +/-68 per cent CI"; at Galveston Pleasure Pier (1957 to 2011) NOAA +/-0.88 mm/yr vs PSMSL +/-1.25 mm/yr for nearly identical rates (6.55 vs 6.62 mm/yr); his 95% CIs are about 0.1 to 0.2 mm/yr larger than NOAA's; empirical fit 95% CI = 179.8 T^-1.29 mm/yr; about 60 yr needed for sub-mm/yr. He does NOT state that NOAA's interval is effectively 1-sigma. ([GJI](https://academic.oup.com/gji/article/235/2/1420/7237472))
- PSMSL since 2015 fits trends with a (Fractionally) Integrated Generalized Gauss-Markov noise model plus white noise, by maximum likelihood, citing Harrison 2002, Hughes and Williams 2010, Bos et al. 2014; page does not state the sigma level. ([PSMSL methods](https://psmsl.org/products/trends/methods.php))
- Bos et al. (2014, GJI, doi 10.1093/gji/ggt481): AR(1) underestimates rate uncertainty for monthly tide gauge and altimetry data by 1.3 to 1.5, sometimes 2; random walk present in 13 to 17% of gauge records, raising uncertainty about 3x more; Honolulu AR(1)/AR(5)/GGM give 0.12/0.15/0.14 mm/yr. (secondhand via [ESA SLCCI technical note](https://climate.esa.int/documents/2089/SLCCI_TN_WP25_058_NoiseClimateVariability_Uncertainties_v1.0_zHEMLiy.pdf))
- Royston et al. (2018, JGR Oceans): AR(5) needed for 88% of gridded sea-level anomalies; autocorrelation substantially raises formal trend uncertainty. (secondhand, same ESA note; [OSTI record](https://www.osti.gov/pages/biblio/1426317-sea-level-trend-uncertainty-pacific-climatic-variability-temporally-correlated-noise))
- Australia: west-coast gauges best fit by first-order Gauss-Markov, east coast by lower-amplitude power-law noise. ([MDPI Remote Sensing 14, 4339](https://www.mdpi.com/2072-4292/14/17/4339/html))
- A search summary also mentioned NOAA trend plots showing 90% bands on some products (new "Trends and Extremes" beta). Not verified. ([NOAA Trends and Extremes](https://tidesandcurrents.noaa.gov/trends-and-extremes/main-product.html?mapTab=station&tab=trends&station-id=8534720&plot=relative-sea-level-change-ntde))

### Inferences
- Candidate explanations for the user's observation (unverified): (a) NOAA's implementation estimates the AR(1) model by conditional/Cochrane-Orcutt regression whose SE is computed from innovation variance, giving a smaller SE than the variance-inflation approximation the user used, so 1.96 x (NOAA SE) happens to match about 1 x (user SE); (b) NOAA's operational code (or the new Trends and Extremes product) differs from the 2009 text; (c) record-length or seasonal-removal differences. Distinguishing these needs the user to re-run NOAA's eq. 4 exactly (exact MLE AR(1) with 12 monthly means) and compare the SE ratio across all 143 stations: a constant ratio near 1.96 points to a reporting/labelling issue, a phi-dependent ratio points to an estimator issue.
- Either way, the Wang 2023 Galveston comparison (NOAA "95%" narrower than PSMSL "68%") is independent supporting evidence that NOAA intervals are too narrow by roughly a factor of 2 to 3 versus GGM.
- Documentation of the discrepancy: searched "NOAA sea level trend 95% confidence interval AR(1) underestimated tide gauge serial correlation"; found none. Confidence the specific "NOAA 95% equals 1-sigma" point is undocumented in peer-reviewed literature: MED (one extended search plus reading Wang 2023 abstract-level content; grey literature, NOAA internal memos, and discussion threads not checked).
- Bridge from geodesy: GNSS time-series tools (Hector by Bos; power-law plus white noise MLE) are mature and could be applied to all 143 NOAA gauges to produce a per-station "NOAA vs AR(1)-exact vs GGM" uncertainty table. PSMSL already does GGM, so novelty is in the NOAA-specific comparison and the labelling issue, not in GGM per se.
- Tractability: HIGH. All data public (CO-OPS monthly MSL, PSMSL RLR).

### Gaps
- Could not find a NOAA CO-OPS web page restating the current computation (old sltrends FAQ now redirects to Trends and Extremes). Need to fetch the current methodology page directly.
- Did not read Hughes and Williams (2010, JGR, doi 10.1029/2010JC006102) primary text.
- IPCC AR6 Ch. 9 treatment of tide-gauge trend noise models not checked in this pass.

## 3. Sea-level acceleration and vertical land motion (gauges plus GPS)

### Takeaway
Global GNSS VLM products at tide gauges exist (Hammond et al. 2021 at over 2,300 gauges; ULR-repro3; GFZ TIGA at 230 stations), but true co-location (GNSS within about 1 km) is sparse and the error grows with distance. Which specific gauges lack a GNSS-corrected trend was not enumerated in any source found.

### Cited Findings
- Hammond, Blewitt, Kreemer and Nerem (2021), "GPS Imaging of Global Vertical Land Motion for Studies of Sea Level Rise", JGR Solid Earth, doi 10.1029/2021JB022355: VLM rates at over 2,300 tide gauges; after removing GIA, observed areas subside on average. ([Eos spotlight](https://eos.org/research-spotlights/measuring-sea-level-rise-along-the-coast); [Scribd copy of related Blewitt 2021](https://www.scribd.com/document/647078905/2021-blewitt2021-solidearth))
- Gravelle et al. (2023, ESSD 15, 497): ULR-repro3 GNSS reanalysis at tide gauges. ([ESSD](https://essd.copernicus.org/articles/15/497/2023/))
- GFZ TIGA repro3 gives VLM at 230 stations at or near active tide gauges. ([Springer IAG chapter](https://link.springer.com/chapter/10.1007/1345_2022_150))
- Only about 130 GNSS stations lie within 1 km of GLOSS gauges; calls to provide co-located GNSS for all GLOSS stations. ([Copernicus in situ COINS report](https://insitu.copernicus.eu/library/reports/coins-coastal-sea-level-stations))
- VLM uncertainty grows about 4e-3 mm/yr per km of tide gauge to GNSS separation. ([OS 14, 187, 2018](https://os.copernicus.org/articles/14/187/2018/os-14-187-2018.pdf))
- Oelsmann et al. (2021, Ocean Science), "The zone of influence": VLM from altimetry minus tide gauge, expanding coverage beyond GNSS. ([OS 17, 35, 2021](https://os.copernicus.org/articles/17/35/2021/))

### Inferences
- Hammond, Blewitt and Kreemer are the Nevada Geodetic Laboratory group, so the NGL GPS-imaging product is very likely the public data behind it (from prior knowledge, not confirmed in fetched text).
- A tractable gap: for the user's 143 NOAA gauges, compare (i) NGL nearest-station VLM, (ii) altimetry-minus-gauge VLM, (iii) NOAA's own relative trend, and flag gauges where these disagree or where nearest GNSS is over 10 km. Novelty is moderate (NOAA 2022 Sea Level Rise Technical Report used VLM; not checked here). Confidence that a full per-gauge consistency audit for NOAA stations is published: LOW (not searched specifically).
- For South Asia, GNSS density near UHSLC gauges (Bangladesh, Myanmar, eastern India) is likely very low; altimetry-minus-gauge VLM may be the only option. Not verified.

### Gaps
- No search for an explicit list of PSMSL/UHSLC gauges with no GNSS within X km. Easy to compute from NGL station list plus PSMSL coordinates, which itself could be the deliverable.
- Acceleration literature (e.g. power-law noise effects on quadratic term significance) not searched this pass.

## 4. Marine heatwaves: baseline disputes, understudied regions, subsurface MHWs

### Takeaway
The fixed vs shifting baseline dispute is live (Amaya et al. 2023 Nature comment and many 2023 to 2025 replies), with detrending as a middle path, but regional comparisons are mostly Mediterranean / North Sea / Balearic. Subsurface MHW climatology from Argo exists globally (Zhang et al. 2023) but is described as poorly constrained; regional subsurface studies concentrate on NE Pacific, SW Pacific, Tasman Sea.

### Cited Findings
- Amaya et al. (2023, Nature comment) proposed "marine heatwave" only for shifting-baseline events and "total heat exposure" for fixed-baseline excursions. ([NOAA PSL PDF](https://psl.noaa.gov/people/michael.alexander/Amaya_nature_comment_23.pdf))
- Critiques: shifting baseline decouples processes and hides climate-change risk; fixed baseline matches organisms with limited adaptation. ([Frontiers 2023, 1193164](https://www.frontiersin.org/articles/10.3389/fmars.2023.1193164/full); ["definition duel heats up"](https://pure.uhi.ac.uk/en/publications/marine-heatwaves-definition-duel-heats-up/))
- Mediterranean: recent MHW intensification mostly a mean shift, largely removed by detrending; Balearic Sea: fixed baseline shows rising frequency/duration not seen with other methods, and saturation is avoidable with a 30+ yr baseline. ([Frontiers 2023, 1168368](https://www.frontiersin.org/articles/10.3389/fmars.2023.1168368))
- Ocean Science 2025 paper on MHW definitions / baselines. ([OS 21, 1987, 2025](https://os.copernicus.org/articles/21/1987/2025/os-21-1987-2025.xml)) (not read)
- Zhang et al. (2023, Nat. Commun.): Argo-based global classification of MHW vertical structure into four types; subsurface-intensified events common in the western Indian Ocean and east/west tropical Pacific; deep events dominate 30 to 60 degrees. ([Nat. Commun.](https://www.nature.com/articles/s41467-023-42219-0.pdf))
- Sala et al. (2025, Ocean Science): Argo plus satellite SST plus ECCO; atmospheric forcing dominates onset/decline except in equatorial regions; focus NE Pacific, SW Pacific, Tasman Sea. ([OS 21, 2463, 2025](https://os.copernicus.org/articles/21/2463/2025/))
- de Toma et al. (2026 preprint): subsurface MHWs "remain poorly constrained due to sparse in situ observations"; compares Copernicus reanalyses. ([EGUsphere 2026-5747](https://egusphere.copernicus.org/preprints/2026/egusphere-2026-5747/egusphere-2026-5747.pdf))

### Inferences
- Bridge to O5: the same AR(1) / power-law noise question applies to MHW trend significance. Under a fixed baseline, MHW-day counts inherit SST trend plus red noise; no source found that propagates realistic SST noise models into MHW-frequency trend uncertainty. Confidence open: LOW to MED (not searched directly).
- Baseline-sensitivity studies cluster in European seas; an off-California (O4) fixed vs shifting vs detrended comparison using OISST may already exist given the 2014 to 2016 "Blob" literature. Not searched; confidence open LOW.
- Subsurface MHWs in the Bay of Bengal / Arabian Sea from Argo appear thin given Zhang et al. only discuss the western Indian Ocean broadly. Confidence open: LOW (one query).

### Gaps
- Did not check Hobday et al. 2016/2018 definitions or a 2024 to 2026 review for a regional "understudied" list.
- No search on Bay of Bengal subsurface MHWs specifically.

## 5. Upwelling indices (Bakun hypothesis), NDBC wave climate trends, Kelvin wave detection

### Takeaway
Bakun-hypothesis tests disagree depending on data (winds vs SST vs SLP gradients vs models); CUTI/BEUTI (Jacox et al. 2018) are public but I found no 2024 to 2026 trend analysis of CUTI/BEUTI themselves. NDBC wave-height records have known non-climatic step changes (hull and processing), and a homogenized USACE QCC archive exists, so naive buoy trend fits are a known trap.

### Cited Findings
- Jacox et al. (2018): CUTI (vertical transport) and BEUTI (nitrate flux) for the US West Coast. ([NOAA repository](https://repository.library.noaa.gov/view/noaa/28077/noaa_28077_DS1.pdf))
- Sydeman et al. (2014) meta-analysis: wind changes subtle and spatially variable but broadly support Bakun, strongest in warm season and higher latitudes. (secondhand via search results, [NSF PAR](https://par.nsf.gov/servlets/purl/10092093))
- Brady et al. (2017, GRL): models show summertime upwelling reduction for much of the California Current, forced response not clear until second half of 21st century due to internal variability. ([INSTAAR PDF](https://instaar.colorado.edu/uploads/publications/2017GL072945.pdf))
- Ocean Science 2024 (vol. 20, 1291): new SST and SLP-gradient index indicates intensification in all EBUS; notes in-situ tests have found contradictory trends. ([OS 20, 1291, 2024](https://os.copernicus.org/articles/20/1291/2024/))
- NDBC: step changes from hull and processing changes (e.g. buoy 46005; Thomas et al. 2011, Gemmrich et al. 2011); USACE Quality Controlled Consistent archive mitigates discontinuities; used for 43 buoys 1980 to 2020. ([Ocean Dynamics 2022](https://link.springer.com/article/10.1007/s10236-022-01515-x); [NOAA 58699](https://repository.library.noaa.gov/view/noaa/58699); [Bouchard et al., Strathclyde](https://strathprints.strath.ac.uk/84172/1/Bouchard_etal_Finding_NOMAD_an_examination_of_the_impacts_of_changing_wave_systems.pdf))

### Inferences
- Bakun test with CUTI 1988 to present plus the user's AR(1)/power-law trend tools and seasonal (per-month) trends: likely partly done by Jacox's group; specific novelty would be noise-model-aware significance and latitude-by-month trend maps. Confidence open: LOW (no CUTI-trend search hit, but CUTI is widely used).
- NDBC: changepoint detection on spectra (O7) at known hull-change dates is a broken-assumption angle; the QCC archive already partially addresses it. Confidence open: LOW to MED.

### Gaps
- Kelvin wave / ENSO detection gaps (O1, O2) were not searched in this pass (budget). Known candidate: coastally trapped wave propagation along the Bay of Bengal rim detected in tide gauges, but no source fetched.
- Recent CUTI/BEUTI trend papers 2024 to 2026 not found; needs a targeted Scholar check.

## 6. Data and tractability summary

### Takeaway
Every gap above is tractable on a laptop with public data; the two strongest leads by evidence are (a) the NOAA interval labelling/estimator discrepancy (direct follow-on to O5, HIGH tractability, MED confidence undocumented) and (b) secular M2/tidal range change at Indian peninsular UHSLC ports with dredging attribution (direct follow-on to O3, HIGH tractability, MED confidence open).

### Cited Findings
- PSMSL RLR monthly data and GGM trend method. ([PSMSL](https://psmsl.org/products/trends/methods.php))
- NOAA CO-OPS method and 128 to 135 station set. ([Zervas 2009](https://repository.library.noaa.gov/view/noaa/2565/noaa_2565_DS1.pdf))
- GNSS VLM at tide gauges (Hammond 2021; ULR-repro3). ([ESSD](https://essd.copernicus.org/articles/15/497/2023/))
- Argo-based subsurface MHW methods. ([Nat. Commun.](https://www.nature.com/articles/s41467-023-42219-0.pdf))
- CUTI/BEUTI. ([NOAA](https://repository.library.noaa.gov/view/noaa/28077/noaa_28077_DS1.pdf))
- NDBC QCC archive. ([NOAA 58699](https://repository.library.noaa.gov/view/noaa/58699))

### Inferences
- Rough tractability ranking (one person): NOAA uncertainty audit (days); Indian port M2 trends (1 to 2 weeks, dredging history is the bottleneck); gauges-without-GNSS inventory (days); MHW baseline comparison for an understudied region (1 to 2 weeks with OISST); Bakun test with CUTI (days to a week); NDBC changepoint study (1 to 2 weeks); Argo subsurface MHW in Bay of Bengal (2 to 4 weeks, sparse profiles).

### Gaps
- UHSLC, NGL, OISST and Argo access details not re-verified in this pass.
- IPCC AR6 Ch. 9 knowledge-gap list not consulted.
