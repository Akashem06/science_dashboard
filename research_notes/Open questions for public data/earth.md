# Open questions for public data: seismology, geodesy, solid Earth

Scope: frontier gaps near planned projects E1 to E8 (location, aftershock forecasting, Gutenberg-Richter, GPS steps on the San Andreas, microseisms, paleomag, plate reconstructions, InSAR). Research done 2026-11-30 with 15 web searches/fetches. Most findings come from abstracts, agency pages and search snippets, not full papers. Each gap lists the search I ran and my confidence that it is still open. No finished questions are written here; these are gaps, nearest existing work, and data.

Coverage note: E6 (paleomagnetism) and E7 (plate reconstructions) were not searched in this pass (budget). E1 (location) was only touched through catalog work.

## 1. What do recent reviews (2018 to 2026) list as open problems?

### Takeaway
Across the six topics the open problems repeat. Statistical aftershock models (ETAS, 1980s-era) still beat physics-based ones. b-value changes as a foreshock signal are real but small and very sensitive to analyst choices. The microseism amplitude trend is now measured globally, but why the secondary band intensifies more slowly is unexplained. GNSS seasonal signals mix real loading with technical artefacts. Hayward creep may not be steady over decades (a 2026 result that is still submitted, not published).

### Cited Findings

**b-value variation and foreshock discrimination (E3, E2)**
- The Foreshock Traffic-Light System (FTLS, Gulia and Wiemer 2019) classifies a sequence as foreshock-like if b drops after a M6+ event. Dascher-Cousineau, Lay and Brodsky (2020) found that analyst choices change the FTLS outcome for Ridgecrest 2019, that results are ambiguous, and that a low b before a large event is partly self-fulfilling. [par.nsf.gov 10197709](https://par.nsf.gov/biblio/10197709)
- Gulia and Wiemer's reply (2021) listed at least six methodological deviations (e.g. a "safety" Mc increment of +0.4 instead of +0.2) that change the warning levels. The disagreement is still unresolved. [par.nsf.gov 10323501](https://par.nsf.gov/biblio/10323501); [Gulia & Wiemer draft, Unibo](https://cris.unibo.it/handle/11585/854900)
- A Seismica reviewer called FTLS "a controversial topic that has been the subject of many papers over the last four years". The main open issues they named were Mc sensitivity and short-term aftershock incompleteness (STAI), which limits how early a valid b can be measured. [Seismica review](https://seismica.library.mcgill.ca/article/download/1084/1272)
- Kumamoto 2016: spatial b-value maps showed signs of preslip that the whole-sequence FTLS missed. The authors propose adding spatial b variability to the FTLS. [arXiv 2104.01598](https://arxiv.org/pdf/2104.01598)
- b-positive (van der Elst 2021) uses only positive magnitude differences between successive events, which makes it robust to STAI. It still finds b decreases and recoveries in several foreshock sequences, but warns these may be "too subtle" for real-time alarms. [USGS pub 70222946](https://pubs.usgs.gov/publication/70222946); [Eos highlight](https://eos.org/editor-highlights/a-new-robust-estimator-of-earthquake-magnitude-distribution)
- Gulia et al. (2023) applied b-positive to Ridgecrest and found the foreshock pattern "less pronounced" than with b(M_th). [summary via search; see arXiv 2306.09574 context](https://arxiv.org/pdf/2306.09574)
- Follow-up estimators: "b-more-incomplete" and "b-more-positive" (Lippiello et al.), with a 2025 variant for regional catalogs. They report that traditional estimators underestimate b. [arXiv 2306.09574](https://arxiv.org/pdf/2306.09574); [arXiv 2504.04663](https://arxiv.org/html/2504.04663v1)

**Aftershock / ETAS forecast skill (E2)**
- Hardebeck et al. 2024, "Aftershock forecasting", Annu. Rev. Earth Planet. Sci., doi 10.1146/annurev-earth-040522-102129. Their points: simple 1980s statistical models "remain the best available"; physics-based (stress change) forecasts sometimes match them but do not beat them; dynamic triggering and background conditions are unsolved; ML catalogs and ML forecasts are a new opportunity. [USGS summary](https://www.usgs.gov/publications/aftershock-forecasting); [Annual Reviews](https://annualreviews.org/doi/10.1146/annurev-earth-040522-102129)
- Mizrahi et al. 2024, Reviews of Geophysics 62, e2023RG000823. Reviews the operational forecasting systems of Italy, New Zealand and the US. Its expert elicitation named ETAS the good default model. [USGS listing](https://www.usgs.gov/publications/developing-testing-and-communicating-earthquake-forecasts-current-practices-and-future)
- A harmonized European ETAS model (NHESS 2025) beats both a time-independent benchmark and a globally calibrated ETAS, which suggests regional calibration matters. [NHESS 25, 991, 2025](https://nhess.copernicus.org/articles/25/991/2025/)
- Hardebeck's Ridgecrest work: off-fault aftershocks cluster where stress similarity is high, but density varies a lot inside those lobes, so other background conditions also play a role. [USGS seminar](https://earthquake.usgs.gov/contactus/menlo/seminars/1262)

**Microseism climate trends (E5)**
- Aster, Lee, Simons, Ringler, Anthony (2026), JGR Solid Earth, doi 10.1029/2025JB032422. Data: 73 stations with at least 20 years of continuous vertical data, late 1980s to Oct 2025. Bands: secondary 4 to 10 s, primary 14 to 20 s, plus eight 2 s bands. Primary trends are positive at 3 sigma at 84% of stations, secondary at 63%. Mean acceleration trend is 0.17 +/- 0.04 %/yr (primary) and 0.11 +/- 0.05 %/yr (secondary). The longest periods intensify most, and spectral broadening is about 0.01 %/yr. [USGS pub page](https://www.usgs.gov/publications/global-primary-and-secondary-microseism-multi-decade-geographic-variation-secular)
- Open items the paper itself states: why the secondary band trend is lower (under-observed crossing seas in remote regions, or more unidirectional swell?); drivers such as ENSO and storm fetch are attributed, not shown; the 20-year station requirement makes geographic coverage uneven. [same](https://www.usgs.gov/publications/global-primary-and-secondary-microseism-multi-decade-geographic-variation-secular)
- Aster, McNamara, Bromirski 2008 (SRL), foundational multidecadal paper: secondary microseism amplitude scales with the square of standing wave height. [USGS](https://pubs.usgs.gov/publication/70031912); [PDF](https://data-ww3.ifremer.fr/BIB/Aster_etal_SRL2008.pdf)
- Bromirski 2023, "Climate-induced decadal ocean wave height variability from microseisms: 1931 to 2021", reconstructs Pacific coast wave heights back to 1931 from analog-era records. [eScholarship PDF](https://escholarship.org/content/qt8qw696m2/qt8qw696m2.pdf?t=s704tm)

**GNSS time-series noise and seasonal signals (E4)**
- It is hard to separate real seasonal loading from technical artefacts such as draconitic (GPS orbit-period, about 351 d) errors. A commentary argues that Himalayan horizontal seasonal signals exceed loading-model predictions and warns against over-interpretation. [PMC7070017](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7070017/)
- Seasonal terms left unmodelled leak into the noise model; adding more seasonal terms biases velocity uncertainties. About 7 years (white) and 9 years (flicker) of data are needed to characterise noise, and longer for random walk. [GPS Solutions 2017, s10291-017-0674-x](https://link.springer.com/article/10.1007/s10291-017-0674-x)
- Whether random walk is present is disputed. One 2019 paper says it is rarely seen; a 2021 EPN study found it dominant in all components. The physical cause of flicker noise (orbits, EOPs, environmental loading) is not settled. [MDPI RS 11/10/1209](https://www.mdpi.com/2072-4292/11/10/1209); [RS 13 02783](https://mdpi-res.com/d_attachment/remotesensing/remotesensing-13-02783/article_deploy/remotesensing-13-02783.pdf)
- Constant-amplitude annual and semiannual terms may be wrong; Kalman or adaptive Wiener filtering is recommended instead. [Springer chapter 978-3-030-21718-1_7](https://link.springer.com/chapter/10.1007/978-3-030-21718-1_7)

**Bay Area slow slip and creep (E4, E8)**
- Calaveras creep from InSAR (1992 to 2011) ranges from 0 +/- 2 mm/yr (north) to 14 +/- 2 mm/yr (central) and was "mostly constant". [AGU abstract 2014](https://ui.adsabs.harvard.edu/abs/2014AGUFM.G31A0394C/abstract)
- USGS OFR 2024-1011 (Langbein et al.) compiles creepmeter data for the Hayward, Calaveras and San Andreas, 1980 to 2020. [OFR 2024-1011](https://pubs.usgs.gov/publication/ofr20241011)
- Lindsay, Taira, Bürgmann (SCEC 2024/25): surface creep from Sentinel-1 and ALOS-2 for 2015 to 2024, plus the 2007 and 2022 Alum Rock M~5 events on the Calaveras. [SCEC 25123 report](https://files.scec.org/s3fs-public/reports/2025/25123_report.pdf)
- Bürgmann et al. (SCEC Creep Workshop, March 2026): decadal accelerations of Hayward creep from InSAR, creepmeters and repeating earthquakes. Listed as submitted to Science, not yet peer reviewed. [slides](https://www.scec.org/wp-content/uploads/2026/03/2026_SCEC_Fault_Creep_Workshop_March_5_0930_Burgmann.pdf); [SCEC node](https://central.scec.org/node/57319)
- EGU26 abstract on the Hayward finds a persistent central low-slip patch with stronger shallow creep to the north. [EGU26-14372](https://meetingorganizer.copernicus.org/EGU26/EGU26-14372.html)

**InSAR subsidence in fast-growing cities (E8)**
- Wu, Wei, D'Hondt 2022 (GRL 49(7), doi 10.1029/2022GL098477): PS-InSAR on Sentinel-1 for 99 coastal cities, 2015 to 2020. The fastest subsidence is in South, Southeast and East Asia, and per press coverage 33 cities have parts sinking faster than 1 cm/yr. [URI Digital Commons](https://digitalcommons.uri.edu/gsofacpubs/1132)
- Tay et al. 2022 (Nature Sustainability): 48 large coastal cities, Sentinel-1 2014 to 2020, fastest peak rates in Asia. [NTU PDF](https://www3.ntu.edu.sg/CorpComms2/Releases/NR2022/NR_220920_sinkingcities/Sea-level%20rise%20from%20land%20subsidence%20in%20major%20coastal%20cities.pdf); [Nature Sust.](https://www.nature.com/articles/s41893-022-00947-z.pdf)
- South Asian inland cities appear mainly as one-off single-city studies: Rawalpindi about 50 mm/yr (2015 to 2022) [Frontiers 2024 via DOAJ](https://doaj.org/article/3c3b5039f04e430a9ffe63da31f8056c); Ludhiana 24.7 mm/yr mean (2019 to 2022) [RELX SDG](https://sdgresources.relx.com/node/19304); Kathmandu more than 100 mm/yr locally; Ahmedabad (2020 to 2023) [ISPRS Annals 2025](https://isprs-annals.copernicus.org/articles/X-G-2025/613/2025/); Karachi (2019 to 2020 only) [PMC8964713](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8964713/).

### Inferences
- In b-value work the frontier is now about methods (estimator choice under STAI, Mc choice, binning), not about collecting new sequences. Rerunning FTLS with b-positive and b-more-positive on sequences outside California, Italy and Japan looks like a natural extension of the published tests. I found no paper doing this systematically.
- The 2026 Aster et al. paper opens a station-scale question: does a single long-running station's secondary microseism trend agree with co-located wave buoys or reanalysis (ERA5, WAVEWATCH III hindcasts)? The paper's own hedges about secondary-band attribution make it a live problem.
- GNSS: before calling a seasonal residual tectonic, one could test whether it sits at the draconitic period rather than at exactly 1 year. The library's spectral fitting and AR(1) trend tools fit this check directly.
- Bay Area creep: if the Hayward decadal acceleration result is published, the Calaveras and Concord faults are the obvious comparison, and searches turned up almost no time-variable creep work on Concord.

### Gaps
- I could not read the full texts of Hardebeck et al. 2024 or Mizrahi et al. 2024, so their "future directions" sections are summarised only from abstracts.
- I did not find a 2023 to 2026 review that lists open problems in GNSS noise specifically. The closest is the review of 25+ years of GPS methods at [EPFL infoscience 228690](https://infoscience.epfl.ch/record/228690?ln=en), which is older than 2018.
- Slow slip (as opposed to steady creep) in the Bay Area was not found as a distinct literature in this pass.
- Not checked: whether the 2026 Hayward acceleration paper has appeared in Science since March 2026.

## 2. Where is coverage thin (regions, catalogs not yet analysed)?

### Takeaway
Coverage is thinnest in three places. (a) Induced seismicity in Alberta and British Columbia has b-value and productivity studies but, as far as I found, no peer-reviewed ETAS forecast-skill evaluation. (b) Himalayan and Indian catalogs are pieced together from many sources and have unstable Mc, and ETAS work there is mostly conference abstracts. (c) InSAR for South Asian inland cities is a patchwork of single-city, short-window studies that use different methods.

### Cited Findings
- Alberta Duvernay (Fox Creek): seismicity rate jumped from 1 Dec 2013 [Schultz et al. 2017 JGR](https://www.ualberta.ca/~ygu/publications/Schultz_et_al-2017-Journal_of_Geophysical_Research_Solid_Earth.pdf). Injected volume relates to earthquake productivity (Schultz et al. 2018) [PSU mirror](https://aglaw.psu.edu/wp-content/uploads/2020/05/304.full_.pdf).
- Annual a- and b-values for Fox Creek 2014 to 2020: the East has lower b and higher hazard, the West higher b. I could not confirm the full citation (found via an author page). [scite author page](https://scite.ai/authors/mauricio-reyes-canales-6Jd9pg)
- Kothari, Shcherbakov, Atkinson (preprint) model space, time and magnitude distributions of WCSB clusters. They find hydraulic fracturing makes swarm-like sequences with larger b. [ESSOAr](https://essopenarchive.org/doi/full/10.1002/essoar.10503731.2)
- AGS operates a provincial seismic network (mostly since 2013), and GSC published enhanced monitoring for central Alberta for 2020 to 2022. [AGS induced seismicity](https://ags.aer.ca/node/19953); [NRCan 2025](https://publications.gc.ca/collections/collection_2025/rncan-nrcan/m183-2/M183-2-9241-eng.pdf); [AGS OFR 2019-12](https://static.ags.aer.ca/files/document/OFR/OFR_2019_12.pdf)
- Himalaya: composite historical plus instrumental catalogs (1225 to 2017) split into 14 zones give b of about 0.80 to 1.03 [J. Earth Syst. Sci. 2019, IISc](https://eprints.iisc.ac.in/77697/1/Jou_ear_sys_128-3_2019.pdf); [Springer 2020](https://link.springer.com/article/10.1007/s12040-020-01544-4). For the NW Himalaya since 1980, Mc estimates vary widely between methods, and a stationary ETAS fits better. This is a conference abstract only. [AGU FM14](https://agu.confex.com/agu/fm14/webprogram/Paper17523.html)
- Central Himalaya ISC and USGS subset: Mc = 4.0, 989 events since 1994. [JJEES](https://jjees.hu.edu.jo/files/Vol15/No3/JJEES_Vol_15_No_3_P5.pdf)
- Global coastal InSAR surveys (99 and 48 cities) cover coastal cities only, so inland megacities such as Delhi, Lahore, Dhaka's hinterland and Kathmandu are absent or appear only in single-city papers [URI](https://digitalcommons.uri.edu/gsofacpubs/1132); [NTU](https://www3.ntu.edu.sg/CorpComms2/Releases/NR2022/NR_220920_sinkingcities/Sea-level%20rise%20from%20land%20subsidence%20in%20major%20coastal%20cities.pdf). The South Asian studies cited in section 1 use windows of 1 to 7 years.

### Inferences (with search log and confidence)
- **Gap A: pseudo-prospective ETAS forecast evaluation for Alberta Duvernay / Montney induced sequences.** Search: "Alberta induced seismicity catalog b-value ETAS Duvernay study". Result: b-value and productivity studies exist, but no ETAS skill test surfaced. Confidence it is open: medium-low. Kothari et al. come close, and a Google Scholar check on "ETAS hydraulic fracturing Alberta forecast" is still needed.
- **Gap B: FTLS or b-positive applied to Himalayan / South Asian M6+ sequences** (e.g. Gorkha 2015 and its M7.3 aftershock). Searches: the Himalaya catalog query above plus the FTLS query. Neither returned such a study. Confidence: medium. Mc (about 4 in global catalogs) may be too high for meaningful aftershock b-statistics, which could itself be why nobody has done it.
- **Gap C: a consistent multi-city, long-window InSAR subsidence comparison for South Asian inland cities**, especially now that OPERA-style products exist (North America only). Search: "InSAR subsidence South Asian cities Sentinel-1 global survey 2024" turned up only single-city work. Confidence: medium. Commercial and NGO products may exist that I did not find.
- **Gap D: Concord / Green Valley time-variable creep.** Search: "Bay Area fault creep rate InSAR GNSS Hayward Calaveras Concord time-variable creep 2024" found no Concord-specific time-variable work. Confidence: medium.
- **Gap E: secondary microseism trends at stations with fewer than 20 years of data in under-sampled ocean basins** (Indian Ocean, South Atlantic). Aster et al. 2026 say their coverage is uneven. Confidence: medium. Shorter records give weaker trends, so this may only support detecting variability rather than trends.

### Gaps
- Canada outside Alberta (eastern Canada, the Charlevoix and Western Quebec zones) was not searched.
- I did not search for ETAS calibration in regions such as Iran, Turkey after 2023, or East Africa.

## 3. Which published results have been questioned?

### Takeaway
The b-value literature is the most contested. FTLS results depend on analyst choices; high b-values in small induced or volcanic catalogs are biased upward by sample size; Mc methods disagree by about 0.4 magnitude units; and binned-magnitude estimators can be wrong. The GNSS seasonal-signal interpretation in the Himalaya has also been challenged.

### Cited Findings
- FTLS on Ridgecrest and Puerto Rico depended on choices and was ambiguous (Dascher-Cousineau et al. 2020), and was disputed in a reply (Gulia and Wiemer 2021). [critique](https://par.nsf.gov/biblio/10197709); [reply](https://par.nsf.gov/biblio/10323501)
- Geffers, Main, Naylor (2022): high b-values reported in volcanic and induced settings often come from small catalogs with narrow magnitude ranges, which bias b upward. For small catalogs, information criteria wrongly select GR with a biased b. [Edinburgh Research Archive](https://era.ed.ac.uk/items/2238db77-032f-4603-a49c-7aad6823f8cb/full); [SCEC abstract](https://central.scec.org/node/52356); [EGU2019-15352](https://meetingorganizer.copernicus.org/EGU2019/EGU2019-15352.pdf?EGUsphere)
- Central Italy (Lombardi et al. 2025): differences between methods average 0.4 in Mc and 0.3 in b. [Unibo PDF](https://cris.unibo.it/retrieve/f7c633bf-79e7-44c8-963c-5260ee0becab/130-Lombardi_et_al_2025.pdf)
- Common Mc methods miss departures from the exponential law, which causes severe b bias. [accepted version, Unina](https://www.iris.unina.it/retrieve/e268a732-c5e5-4c8f-e053-1705fe0a812c/paper_accepted_version.pdf)
- Tinti and Gasperini 2024: estimators designed for continuous magnitudes are inadequate for binned magnitudes. [Unibo PDF](https://cris.unibo.it/retrieve/f8f6a0d6-03be-413e-824d-ea23126faf15/125-Tinti_Gasperini_2024.pdf)
- STAI and windowing bias push b in the same direction as the claimed foreshock signal (van der Elst 2021). [USGS](https://pubs.usgs.gov/publication/70222946)
- Himalayan GNSS seasonal horizontals may be partly technical artefacts (draconitic). [PMC7070017](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7070017/)
- Random-walk noise in GNSS: conflicting findings (rare vs dominant). [MDPI 2019](https://www.mdpi.com/2072-4292/11/10/1209); [RS 2021](https://mdpi-res.com/d_attachment/remotesensing/remotesensing-13-02783/article_deploy/remotesensing-13-02783.pdf)
- The Bay Area "constant creep 1992 to 2011" finding [AGU 2014](https://ui.adsabs.harvard.edu/abs/2014AGUFM.G31A0394C/abstract) is in tension with the 2026 decadal-acceleration claim for the Hayward [SCEC 2026](https://www.scec.org/wp-content/uploads/2026/03/2026_SCEC_Fault_Creep_Workshop_March_5_0930_Burgmann.pdf). They cover different faults and windows, so this is a tension, not a contradiction.

### Inferences
- Published induced-seismicity b-values for Alberta (e.g. "swarm-like sequences with larger b") are exactly the kind of small-catalog result Geffers et al. warn about. Re-estimating them with a bias-aware method (b-positive, or the Geffers correction) is a replication target that I found no one has done. Confidence it is open: medium-low (no targeted search run).

### Gaps
- I did not find a published rebuttal or replication of the Aster et al. 2026 microseism trend result. It is recent.
- I did not check for critiques of Wu et al. 2022 (e.g. reference-frame or GNSS tie issues in PS-InSAR rates).

## 4. Public datasets: size and access friction

### Takeaway
Seismic catalogs and GNSS time series are laptop-easy. Continuous waveforms for microseism PSDs are moderate (use precomputed PSDs if possible). InSAR is easy only if you use pre-made displacement products (OPERA DISP-S1 for North America, EGMS for Europe). Raw Sentinel-1 processing for South Asia is heavy.

### Cited Findings
- OPERA DISP-S1-STATIC (static geometry layers for the DISP-S1 displacement product) was released as validated V1 on 15 July 2026, through ASF DAAC (Vertex, Earthdata Search). [NASA Earthdata alert](https://www.earthdata.nasa.gov/data/alerts-outages/opera-disp-s1-static-layers-product-released)
- USGS creepmeter and deformation data downloads exist for the Bay Area. [USGS deformation data download](https://earthquake.usgs.gov/monitoring/deformation/data/download.php); [OFR 2024-1011](https://pubs.usgs.gov/publication/ofr20241011)
- AGS / AER publish Alberta seismicity resources and a provincial network catalog. [AGS](https://ags.aer.ca/node/19953); [AER](https://www.aer.ca/node/4409)

### Inferences (background knowledge, NOT verified this session; check before use)
- USGS ComCat: FDSN event web service, CSV or GeoJSON, 20,000-event limit per query, so split by time. Easy. Global Mc is about M4.5; regional networks are lower.
- NCEDC (Northern California): catalog plus waveforms via FDSN; the double-difference relocated catalogs are what E1 and E3 need. Easy.
- EarthScope (formerly IRIS) FDSN dataselect via ObsPy: one station-year of 1 sps LHZ is a few MB, easy. MUSTANG noise-PSD / PDF metrics service gives precomputed PSDs that could skip raw waveforms for E5. Moderate.
- Nevada Geodetic Lab (UNR): about 20,000 stations of daily tenv3 time series in the IGS14/IGS20 frame plus step files (equipment changes and earthquakes). A plain HTTP download of about 1 MB per station. Very easy, and the step file is a ready label set for E4 step detection.
- EGMS: Copernicus, Europe-wide Sentinel-1 PS products (basic, calibrated, ortho), free with registration, downloaded by tile. Moderate (large CSVs).
- ASF HyP3: on-demand Sentinel-1 interferogram processing with a free quota, useful for South Asia where OPERA does not exist. Moderate to high friction.
- ML-derived high-resolution catalogs (e.g. Ridgecrest, Bay Area) are often on Zenodo. Hardebeck et al. name them as an opportunity. [USGS](https://www.usgs.gov/publications/aftershock-forecasting)

### Gaps
- I did not confirm current EGMS update coverage (2019 to 2023 vs later) or whether OPERA DISP-S1 displacement (not only the static layers) covers the whole of CONUS.
- I did not confirm the exact format or coverage period of the AGS catalog download.

## 5. Rough tractability for one person on a laptop

### Takeaway
High tractability: b-value re-estimation with bias-aware estimators, ETAS fits on regional catalogs, NGL GNSS seasonal and draconitic spectral checks, and single-station microseism trend versus wave reanalysis. Medium: OPERA/EGMS city subsidence time series. Low: raw InSAR processing for South Asian cities and physics-based aftershock models.

### Cited Findings
- ETAS is the expert-endorsed default, and statistical models are still the best available, so a solo ETAS study uses the field's reference model, not a toy. [Mizrahi 2024 listing](https://www.usgs.gov/publications/developing-testing-and-communicating-earthquake-forecasts-current-practices-and-future); [Hardebeck 2024](https://www.usgs.gov/publications/aftershock-forecasting)
- b-positive needs only the time-ordered list of magnitudes, which suits a small library. [USGS](https://pubs.usgs.gov/publication/70222946)
- Noise characterisation needs at least 7 to 9 years of data per station. [GPS Solutions 2017](https://link.springer.com/article/10.1007/s10291-017-0674-x)
- Microseism trend detection used stations with 20 or more years of data, and the trends are about 0.1 %/yr, so they need long records. [USGS 2026](https://www.usgs.gov/publications/global-primary-and-secondary-microseism-multi-decade-geographic-variation-secular)

### Inferences (mapped to the user's library)
| Gap area | Library tools that fit | Data friction | Tractability |
|---|---|---|---|
| FTLS / b-positive on non-CA sequences (E3) | event detection, simple inverse | ComCat / regional catalogs, low | High, but Mc limits outside dense networks |
| ETAS skill for Alberta induced seismicity (E2) | inverse problems (MLE) | AGS/NRCan catalog, low-moderate | High |
| Bias-aware re-estimation of published induced b-values | spectral/stat fitting | low | High |
| Draconitic vs annual seasonal in NGL GNSS (E4) | spectral fitting, AR(1) trend, seasonal decomposition | NGL, very low | High |
| Single-station secondary microseism vs buoy / ERA5 waves (E5) | spectral fitting, trend with AR(1), EOF | MUSTANG PSDs or FDSN, moderate | Medium-high |
| EOF of microseism PSDs across a network vs climate indices (E5) | EOF | moderate | Medium |
| Concord / Calaveras time-variable creep (E4/E8) | trend + step detection | creepmeters + NGL + OPERA, low-moderate | Medium-high |
| South Asian inland city subsidence comparison (E8) | trend, seasonal decomposition | raw Sentinel-1 via HyP3, high | Low-medium |
| E6/E7 paleomag and plate reconstructions | not researched | n/a | n/a |

### Gaps
- Compute cost of ETAS fits on large ML catalogs (millions of events) was not checked. It may need subsetting.
- No search was done on E6/E7 frontiers. Follow-up candidates: GPlates open datasets, the MagIC paleomag database, and true polar wander disputes.
