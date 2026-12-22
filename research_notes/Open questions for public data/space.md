# Open questions in space science and astronomy attackable with public data on a laptop

Scope: frontier near the planned dashboard projects S1 to S7 (geomagnetic storms, sunspot cycle, TESS transits, asteroid orbits, satellite passes, GWOSC, Mars weather). Research done 2026-11-30 with 16 tool calls (web search plus one arXiv fetch). Every gap below lists the search used and a confidence that it is still open. Confidence labels: HIGH = literature explicitly says unresolved; MED = I found related work but not this exact dataset+method combination; LOW = plausible gap, only one search, could easily already be done. No ADS full-text search was possible from this environment, so "not done" claims are bounded by web search coverage.

## 1. Open problems from recent reviews, by topic (S1, S2, S3, S6, S7, drag)

### Takeaway
Each S-topic has a documented, citable open problem: Cycle 25 forecasts mostly failed and Cycle 26 is only starting to be predicted; Dst forecasting at extreme levels (Gannon storm) still misses by tens of percent with under an hour of lead time; TESS single and duo transits sit unfollowed on ExoFOP; GWOSC now holds O4a strain with an updated catalog (GWTC-4.1, GWTC-5.0); Mars REMS/InSight/MCS records are long but cross-instrument multi-year studies are thin; Starlink TLE-based storm studies are recent preprints with small samples.

### Cited Findings

**S2 Solar cycle (Cycle 25 performance, Cycle 26 disagreement)**
- A 2025 review of over 100 Cycle 25 forecasts found most underestimated the peak (mean forecast peak about 127), and only a handful captured the August 2024 peak; many methods used simple linear correlations without demonstrated predictive validity, and ML did not generally beat older methods: [arXiv 2502.00978, "Solar Cycles: Can They Be Predicted?"](https://arxiv.org/html/2502.00978v1)
- Karak (2026, Reviews of Modern Plasma Physics 10:11) analyses over 130 Cycle 25 predictions: most failed on the peak, Cycle 25 was predicted weak (Cycle 24 had been predicted strong, the opposite error), predictions made after cycle onset were closer, ML results were "discouraging", polar-field precursors are most physically supported but unreliable if applied before minimum, and predicting a cycle before the previous maximum is "meaningless": [arXiv 2604.16183](https://arxiv.org/abs/2604.16183)
- Living Reviews (Petrovay 2020): precursor methods have outperformed extrapolation methods over recent cycles; the polar-field precursor was the one consistently in range: [Living Rev. Sol. Phys. 17, 2](https://dx.doi.org/10.1007/s41116-020-0022-z)
- Cycle 26 early estimate from surface flux transport plus polar-field relation: amplitude about 158 +/- 45 (close to Cycle 25), with authors noting uncertainty is not fully included; title argues the recent anomalously weak polar field does not imply a weak field at Cycle 25 minimum: [arXiv 2607.03178](https://arxiv.org/pdf/2607.03178)
- NOAA SWPC has no official Cycle 26 prediction yet and expects Cycle 26 to start between January 2029 and December 2032: [NOAA SWPC solar cycle progression](https://www.swpc.noaa.gov/products/solar-cycle-progression)
- The sunspot record itself is contested: SN version 2 (2015) is broadly accepted, but the group number (GN) reconstruction is "still a matter of debate", with several competing GN series (backbone method vs. correction-matrix vs. Svalgaard and Schatten): [Clette et al. 2023, Solar Physics](https://link.springer.com/article/10.1007/s11207-023-02136-3); [Svalgaard and Schatten 2017, backbone revisited](https://arxiv.org/pdf/1704.07061); [Svalgaard 2020, "Several populations of group numbers"](https://arxiv.org/pdf/2011.05356)

**S1 Storm forecasting (Dst/Kp, Gannon May 2024)**
- Sub-L1 (STEREO-A ahead of Earth) test for May 2024: predicted min Dst about -460 +/- 55 nT vs observed -406 nT (12% overestimate); SYM-H underestimated; observed minimum quoted as -406 or -412 nT depending on source: [arXiv 2411.12490](https://arxiv.org/html/2411.12490v2); [arXiv 2511.08463](https://arxiv.org/pdf/2511.08463v1)
- L1 monitors give only 10 to 60 minutes warning; UK grid experience paper calls for reliable severity forecasts with 2 to 3 h warning: [arXiv 2411.12490](https://arxiv.org/html/2411.12490v2); [Royal Society Open Science, rsos.251943](https://nora.nerc.ac.uk/id/eprint/540758/1/rsos.251943.pdf)
- Burton et al. 1975 remains the root of empirical Dst forecasting; later empirical, semi-empirical and ML approaches build on it: [arXiv 2511.08463](https://arxiv.org/pdf/2511.08463v1)
- A Space Weather Workshop abstract warns that indices "may not mean what they typically do during extreme events" (scaled-storm simulations): [CPAESS/UCAR abstract](https://cpaess.ucar.edu/print/pdf/node/26970)
- GIC observations in the US during May 2024 compiled from public and utility data: [arXiv 2507.07009](https://arxiv.org/html/2507.07009v4)
- NASA: the storm "will be analyzed for years to come": [EurekAlert / NASA](https://www.eurekalert.org/news-releases/1083377)

**Satellite drag and Starlink losses**
- 12 Starlinks lost around 10 May 2024: TLE analysis shows a preconditioning phase of enhanced decay around 25 April, then sharp decay in early recovery; affected satellites were at 300 to 400 km, those above 500 km unaffected: [arXiv 2410.16254](https://arxiv.org/html/2410.16254v2)
- 10 October 2024 storm "likely" shortened one Starlink reentry, authors call evidence preliminary: [Oliveira, Zesta, Nandy, arXiv 2411.01654 / Frontiers 2024](https://arxiv.org/abs/2411.01654v1)
- 523 Starlink reentries 2020 to 2024: faster reentry and larger reentry-prediction error with higher geomagnetic activity; authors describe it as first study at this scale: [arXiv 2505.13752 / Frontiers 2025](https://arxiv.org/html/2505.13752v1)
- TLE-derived density from debris at about 12 to 20 h resolution, validated on Gannon storm and reported to beat common empirical models: [Johlander et al., SWSC 2026](https://www.swsc-journal.org/10.1051/swsc/2026005)
- Starlink ephemeris tomography: latitude-longitude density snapshots near 482 km from about 1,200 satellites, consistent with Swarm (Kyoto, July 2026): [Kyoto University news](https://www.kyoto-u.ac.jp/en/research-news/2026-08-04)
- NASA near-real-time density from public tracking data, about 10 to 20% of reference over 200 to 600 km including storms: [NTRS 20260006171](https://ntrs.nasa.gov/citations/20260006171)
- Stated limitation: irregular TLE update cadence and data gaps during storms limit resolution: [search summary of SWSC/Kyoto papers](https://www.swsc-journal.org/10.1051/swsc/2026005)

**S3 TESS long-period / single transits**
- Planet Hunters TESS II (first 26 sectors): 90 promising candidates not found by other teams, 73 of them single-transit events: [Eisner et al. arXiv 2011.13944](https://ar5iv.arxiv.org/html/2011.13944)
- PHT I: about two thirds of PHT candidates are long-period single transits: [arXiv 1909.09094](https://arxiv.org/pdf/1909.09094)
- Duotransit catalog (one transit in Cycle 1, one in Cycle 3): 85 candidates, 60 new; needs photometric and RV follow-up to pin period: [Hawthorn et al., MNRAS 528, 1841 / arXiv 2310.17268](https://arxiv.org/html/2310.17268v2)
- 2026 poster from a TESS single-transit working group: 62 single-transit candidates (11 mono, 11 duo, 39 multi), five "unsolved" targets submitted to ExoFOP for community follow-up (poster, preliminary): [Skinner poster, NExScI 2026](https://vmnexsci.ipac.caltech.edu/workshop/2026/posters/Poster_BrettSkinner_33.pdf)
- Archival photometry can recover single-transit periods to several minutes (circular orbit assumption): [Yao et al. arXiv 2101.07964](https://arxiv.org/abs/2101.07964v1)
- ML trained on PHT volunteer labels recovers nearly all volunteer-found candidates that automated pipelines missed: [Malik et al. AJ 2025 (via DOAJ)](https://doaj.org/article/b81981274b9942f38b5081e8852203af)
- "T16" planet hunt reports 10,000 new candidates from TESS Cycle 1 (2026 preprint), i.e. the FFI candidate pool far exceeds follow-up capacity: [arXiv 2604.18579](https://arxiv.org/pdf/2604.18579)

**S6 GWOSC O4**
- O4a open data released 26 Aug 2025: 24 May 2023 to 16 Jan 2024, LIGO only (Virgo not observing), 16 kHz and 4 kHz strain plus auxiliary channels and data-quality products: [GWOSC O4a](https://gwosc.org/O4/O4a); [arXiv 2508.18079](https://arxiv.org/html/2508.18079v1)
- GWTC-4.0 is the O4a catalog; posteriors on Zenodo with a May 2026 v3 that "addresses a known issue in the likelihood used for inference": [GWOSC GWTC-4.0](https://gwosc.org/GWTC-4.0/); [Zenodo 17602505](https://zenodo.org/records/17602505)
- GWTC-4.1 is an update from newer search results, described in GWTC-5.0: [GWOSC GWTC-4.1](https://gwosc.org/GWTC-4.1)
- Independent teams have found new events in public data: IAS pipeline found 10 new BBH in O3a, new candidates in O3b, and 11 (v2; 14 in v1) new candidates with higher-harmonic templates in O3, 4 with IMBH-range primaries; pipeline is public on GitHub: [arXiv 2201.02252](https://arxiv.org/pdf/2201.02252); [arXiv 2311.06061](https://arxiv.org/pdf/2311.06061); [arXiv 2312.06631](https://arxiv.org/html/2312.06631v2)

**S7 Mars atmosphere**
- InSight APSS pressure and TWINS data are public on PDS Atmospheres; a vortex catalog (Charalambous 2023, sols 1 to 390, DOI 10.17189/71eb-n087) exists: [PDS Atmospheres InSight vortex page](https://pds-atmospheres.nmsu.edu/data_and_services/atmospheres_data/INSIGHT/vortex.html)
- InSight logged more than 900 vortices and over 1000 images but no dust devils imaged; high winds suggested as suppressing them: [arXiv 2107.12456](https://ar5iv.labs.arxiv.org/html/2107.12456)
- InSight pressure recalibration paper uses REMS MY31 to MY36 for comparison; notes strong interannual variability at end of MY34 / start MY35: [arXiv 2209.13412](https://arxiv.org/pdf/2209.13412)
- REMS + MCS already combined for the post-MY34 storm polar pressure deficit, which persisted into MY35: [Guzewich, NTRS 20240000837](https://ntrs.nasa.gov/api/citations/20240000837/downloads/GuzewichPressureSTI.pdf)
- REMS interannual analysis over 3967 sols MY31 to MY37: [Remote Sensing 17, 368 (2025)](https://www.mdpi.com/2072-4292/17/3/368)
- REMS-H recalibrated (Hieta et al. 2025), about 4300 sols, longest surface RH record on Mars: [DLR eLib](https://elib.dlr.de/214982/1/Hieta%20et%20al.%20-%202025%20-%20REMS-H%20Revisited%20Updated%20Calibration%20and%20Results%20of%20the%20Humidity%20Sensor%20of%20the%20MSL%20Curiosity.pdf)
- MCS is a nearly continuous nine-Mars-year climatology; NMSU archive lists data Sept 2006 to 31 July 2024: [arXiv 2509.02897](https://arxiv.org/pdf/2509.02897); [PDS Atmospheres MCS](https://atmos.nmsu.edu/data_and_services/atmospheres_data/MARS/mcs.html)

### Inferences
Gap map (gap / closest work / data / search used / confidence open):
- **G1. Cycle 26 precursor disagreement, and honest uncertainty.** Reviews say methods lack demonstrated predictive validity and ML did not help. A gap is a uniform out-of-sample hindcast of simple precursors (polar field, geomagnetic aa minimum, spectral fit) under one scoring rule across cycles 13 to 25, with SILSO v2 vs alternative GN series as an explicit input uncertainty. Closest: arXiv 2502.00978, 2604.16183. Data: SILSO, WSO polar fields, aa index. Search: "solar cycle 25 prediction performance review cycle 26 precursor". Confidence open: MED (reviews tabulate forecasts but I did not confirm a standardised hindcast exercise with sunspot-series uncertainty propagated).
- **G2. Dependence of cycle statistics on which sunspot/group series is used.** The GN debate is unresolved; few prediction papers state sensitivity to series choice. Data: SILSO SN v2, GN series from Clette 2023 and Svalgaard. Search: "sunspot number recalibration version 2 controversy...". Confidence: MED.
- **G3. Extreme-storm Dst behaviour vs Burton-type models.** The Gannon storm gives a rare extreme-driver test; index semantics may break at extremes. A one-person project: fit Burton/O'Brien-McPherron coupling to OMNIWeb and quantify residual structure across all Dst < -250 nT events (small N). Closest: arXiv 2411.12490, 2511.08463. Search: "May 2024 Gannon storm Dst forecast skill lessons". Confidence: MED (many Gannon papers exist; I did not verify an extreme-event-only coupling refit).
- **G4. Starlink and debris TLE drag as storm sensors at scale.** Published samples: 12 satellites, 1 satellite, 523 reentries; tomography from Kyoto is 2026. Open: systematic event catalogue of storm-time decay jumps for every storm since 2020 using CelesTrak/Space-Track TLE history, related to Dst/Kp/F10.7, including the "preconditioning" claim (is it general or specific to May 2024?). Search: "Starlink satellites reentry geomagnetic storm 2024 drag study"; "thermospheric density derived from TLE history...". Confidence: MED for the preconditioning generalisation; LOW for the general catalogue (well-resourced groups are moving fast here).
- **G5. Unsolved TESS single/duo transits.** Hundreds of candidates (PHT 73 singles; 60 new duos; 5 working-group "unsolved"). A laptop project: period-alias pruning for duotransits using later TESS sectors and archival ZTF/ASAS-SN/WASP photometry, then posting predicted windows for amateur follow-up. Closest: Hawthorn 2024, Yao 2021. Search: "TESS single transit candidates catalog duotransit follow-up 2025...". Confidence: MED that many individual candidates remain unresolved; no 2025/2026 update to the Hawthorn list found.
- **G6. O4a data product reuse.** O4a strain, auxiliary channels and data-quality flags are fresh (Aug 2025). IAS-style independent searches set precedent. Laptop-scale entry: glitch/line census in auxiliary channels, or reanalysis of individual events after the May 2026 likelihood fix. Search: "GWOSC O4a data release 2025 open data catalog GWTC-4". Confidence: MED that auxiliary-channel studies are sparse; LOW on whether independent O4a searches are already posted (I did not search for them).
- **G7. Mars cross-instrument multi-year studies.** REMS (MY31 to 37+), InSight (about 1.4 MY), MCS (9 MY) are long; pairwise studies exist for the MY34 storm but no source found doing EOF/seasonal-decomposition comparison of REMS pressure tides against MCS column dust across all years. Search: "Curiosity REMS pressure long-term record interannual variability... MCS". Confidence: LOW to MED (search engine coverage of planetary journals is weak).
- **G8. InSight vortex catalogue beyond sol 390.** The public vortex catalogue covers sols 1 to 390; the mission ran longer. Extending detection with an event-detection pass over later pressure data is a direct fit to the user's library. Search: "InSight pressure data dust devils secondary analysis PDS atmospheres archive". Confidence: MED (later-sol vortex papers may exist; I did not check).

### Gaps
- Could not run ADS queries directly; "dataset+method not done" claims rest on web search only.
- No found consolidated review of Kp (as opposed to Dst) forecast skill after May 2024; Kp ML literature not searched.
- No specific numeric Cycle 26 disagreement table found (Karak review gives none); only one SFT estimate (158 +/- 45) located.
- Did not verify GWTC-5.0 contents or whether independent O4a search catalogues have appeared.
- Mars: did not check MAVEN, TGO, or Perseverance MEDA datasets; did not verify later-sol InSight vortex catalogues.

## 2. Which public archives are underused

### Takeaway
Most-used archives (OMNIWeb, SILSO, MAST TESS) are heavily mined; the underused value sits in combinations (TLE history x geomagnetic indices; TESS FFI singles x ground archival photometry; GWOSC auxiliary channels; REMS/InSight/MCS together) and in the newest releases (O4a, Starlink-era TLEs, Mars data after 2022).

### Cited Findings
- CelesTrak/Space-Track TLE history: used as a density sensor only recently at scale (2025 to 2026 papers), with acknowledged cadence/gap problems: [SWSC 2026](https://www.swsc-journal.org/10.1051/swsc/2026005); [Kyoto 2026](https://www.kyoto-u.ac.jp/en/research-news/2026-08-04); [arXiv 2505.13752](https://arxiv.org/html/2505.13752v1)
- MAST TESS FFIs: candidate pool (10,000 new from Cycle 1 in one 2026 preprint) far exceeds follow-up: [arXiv 2604.18579](https://arxiv.org/pdf/2604.18579)
- GWOSC O4a: includes auxiliary channels and data-quality products, not only strain: [GWOSC O4a](https://gwosc.org/O4/O4a)
- PDS Atmospheres Dust Devil Data Archive has entries still marked "coming soon": [PDS dust devil archive](https://pds-atmospheres.nmsu.edu/data_and_services/atmospheres_data/Field_and_Lab/dustdevils.html)
- PDS MCS archive extends to July 2024: [PDS Atmospheres MCS](https://atmos.nmsu.edu/data_and_services/atmospheres_data/MARS/mcs.html)
- Asteroid sparse survey photometry (ZTF, ATLAS) yields rotation periods for only about 15% of >5000 asteroids by convex inversion; strong 1-day cadence aliases (8, 12, 16, 24, 48 h) contaminate periodograms; survey periods sometimes disagree with the amateur ALCDEF database: [arXiv 2408.04096](https://arxiv.org/pdf/2408.04096); [arXiv 2106.16066](https://arxiv.org/pdf/2106.16066)

### Inferences
- Asteroid lightcurves: combining sparse ZTF/ATLAS with dense TESS or amateur ALCDEF data is a recognised but low-yield (15%) area; disagreements with ALCDEF are a concrete "check the catalog" project fitting the user's harmonic-fitting tools (confidence open MED). Search: "amateur asteroid lightcurve ZTF Gaia rotation period...".
- OMNIWeb and SILSO are saturated for straight methods; novelty must come from scoring/uncertainty framing (G1 to G3).

### Gaps
- No source found explicitly quantifying archive usage (download counts or citation counts) for any archive; "underused" is inferred from the recency and sample sizes of published studies.
- Minor Planet Center observation archive and amateur precovery work not covered by my searches (returned nothing relevant).

## 3. Published results later questioned

### Takeaway
Three documented disputes touch the user's planned topics: planetary-tide synchronisation of the solar cycle (active rebuttal chain 2022 to 2025), the sunspot group-number recalibration, and IAS-pipeline candidate counts changing between versions. Storm-Starlink causal claims are explicitly preliminary.

### Cited Findings
- Stefani et al. tidally synchronised dynamo: Nataf (2022) argued tidal forcing is about a thousandth of convective-zone accelerations and that "clocked" evidence can arise without forcing: [arXiv 2206.14809](https://arxiv.org/pdf/2206.14809). Scafetta called Nataf's model erroneous: [Solar Physics 2023](https://link.springer.com/article/10.1007/s11207-023-02118-5). Nataf reply: link "remains as unfounded as ever": [Nataf 2023](https://www.isterre.fr/IMG/pdf/2023_nataf_solar_physics.pdf). Stefani group defence: [Solar Physics 2023](https://link.springer.com/content/pdf/10.1007/s11207-023-02174-x.pdf); 2025 follow-up (QBO, bimodality, phase jumps): [arXiv 2503.22337](https://arxiv.org/pdf/2503.22337). Independent tidal-potential calc says evidence "still controversial": [Cionco et al. arXiv 2304.14168](https://arxiv.org/pdf/2304.14168)
- Group number reconstructions dispute (backbone vs alternatives): [arXiv 1704.07061](https://arxiv.org/pdf/1704.07061); [arXiv 1702.06183](https://arxiv.org/pdf/1702.06183); [arXiv 2011.05356](https://arxiv.org/pdf/2011.05356)
- IAS O3 HM candidate count changed from 14 (v1) to 11 (v2): [arXiv 2312.06631](https://arxiv.org/html/2312.06631v2)
- GWTC-4.0 posterior release revised (v3, May 2026) to address a likelihood issue: [Zenodo 17602505](https://zenodo.org/records/17602505)
- Oct 2024 Starlink storm-reentry causation stated as preliminary by its authors: [arXiv 2411.01654](https://arxiv.org/abs/2411.01654v1)

### Inferences
- The tidal-synchronisation claim is testable with SILSO plus spectral fitting (is an 11.07 yr line statistically distinguishable from a noisy dynamo with AR(1) red noise?). This directly matches the user's "trend with AR(1) noise" and harmonic-fit tools. Confidence that it is unsettled: HIGH (both sides still publishing as of 2025). Risk: reputational, it is a contested area with advocacy on both sides.

### Gaps
- No neutral third-party adjudication of the tidal debate found.
- Did not search for questioned exoplanet single-transit claims (e.g. retracted CTOIs) or for questioned Mars results.

## 4. Amateur / citizen-science track record and tractability for one person

### Takeaway
Realistic amateur entry points with real publications: finding TESS single transits (PHT), timing follow-up transits with small telescopes (UNITE/Unistellar, Exoplanet Watch, co-authorship in AJ), rerunning public pipelines on GWOSC (IAS precedent, though by professionals), and TLE-based drag analyses (published by small groups from public TLEs). Laptop-only tractability is highest for TLE drag, sunspot-series statistics, single-transit period pruning and Mars pressure event detection; lowest for GW searches (compute heavy).

### Cited Findings
- PHT volunteers produced 90 new candidates in first two years, mostly singles; TOI-2180 b began as a PHT CTOI single transit and was confirmed as a long-period planet: [arXiv 2011.13944](https://ar5iv.arxiv.org/html/2011.13944); [TOI-2180 b](https://en.wikipedia.org/wiki/TOI-2180_b)
- TIC 393818343 b (TOI-6883 b): warm Jupiter confirmed by UNITE and Exoplanet Watch citizen observers who caught the predicted transit; amateurs co-authors in AJ: [Space.com](https://space.com/warm-jupiter-citizen-scientists); [NASA citizen science](https://science.nasa.gov/get-involved/citizen-science/talented-teams-tackle-toasty-planet)
- TOI-4465 b (102-day period, 12-hour transit, ~6 MJup): single TESS transit, recovered by 24 Unistellar citizen scientists in 10 countries: [AOL/Space reprint](https://www.aol.com/astronomers-backyard-enthusiasts-together-detect-180700181.html)
- PHT volunteers flagged a long-period planet in a binary (second-longest TESS orbit at the time): [Simons Foundation](https://www.simonsfoundation.org/?p=14472)
- Visual Survey Group (amateur) found a Jupiter-like planet in TESS data (around 2021): [IEEE Spectrum](https://spectrum.ieee.org/exoplanet-citizen-science)
- Starlink drag storm studies were done from public TLEs by small university groups, demonstrating laptop feasibility: [arXiv 2410.16254](https://arxiv.org/html/2410.16254v2)
- IAS pipeline is public on GitHub, so rerunning on new GWOSC data is possible in principle: [arXiv 2312.06631](https://arxiv.org/html/2312.06631v2)

### Inferences
Rough tractability (one person, laptop, weeks):
- S5/drag (TLE history x Kp/Dst event study): HIGH tractability; data small; risk of being scooped by active groups (Kyoto, FOI, NASA).
- S2 (sunspot series, precursor hindcast, AR(1) null for tidal line): HIGH tractability; novelty depends on careful framing.
- S1 (extreme-storm Dst coupling refit): HIGH tractability; small N of extreme events limits strength of claims.
- S3 (single/duo transit pruning, ephemeris windows for amateur networks): MED; FFI light-curve download (e.g. via lightkurve) is laptop-feasible per target, survey-wide is heavy; real value is predicted windows posted to ExoFOP.
- S7 (InSight vortex extension, REMS tide EOFs): MED to HIGH; PDS formats are clunky but volumes are small.
- S6 (GWOSC): LOW for new-event searches (template banks need clusters); MED for single-event reanalysis or auxiliary-channel glitch/line census.
- S4 (asteroid rotation/orbit): MED; period disagreement vs ALCDEF is concrete; orbit determination novelty unlikely without new astrometry.

### Gaps
- RNAAS search returned no specific amateur-authored notes; RNAAS listing was not reachable via search.
- No data found on how many PHT or duotransit candidates have since been resolved (ExoFOP not queried).
- No amateur contributions found for GW or Mars atmospheric analysis; may simply be absent.
- Minor Planet Center amateur discovery statistics not obtained.
