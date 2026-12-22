# Atmospheric science: open gaps reachable with public data on a laptop

Scope: frontier gaps near the planned atmosphere projects (A1 fog, A2 soundings, A3 atmospheric rivers, A5 forecast grading, A6 GLM lightning, A7 rapid intensification, A8 smoke), plus foehn/chinook winds. Notes collected 2026-11-30. About 20 searches; several primary papers were seen only as abstracts or search excerpts (marked). Confidence levels: High = a search aimed at the place/method combination returned nothing and a review or citing paper names the gap; Medium = the targeted search returned nothing but no paper names the gap; Low = based on snippets only.

## Q1. What do recent reviews and papers list as open problems, by topic?

### Takeaway
Each topic has an open problem that is stated in print. Coastal fog: the cause of the decline and whether it has stopped. Chinooks: the first ERA5 trend paper (2026) has not been replicated with station data. Atmospheric rivers: the detection algorithm matters more than the reanalysis. GLM: detection efficiency varies with storm type and with position in the field of view. Rapid intensification (RI): trends depend on the dataset and the threshold used. Smoke: low-cost sensor corrections are weakest at extreme concentrations. Forecast verification: I found no published analysis of the NDFD archive covering the 2020s.

### Cited Findings

**Coastal fog (A1)**
- California's 2026 climate-indicator report says long-term coastal fog trends depend on location, period and observing method. Airport records suggest the mid-to-late 20th century decline has stabilised. [OEHHA 2026 Coastal Fog indicator](https://oehha.ca.gov/sites/default/files/media/2026-09/07_CoastalFog.pdf) (seen via search excerpt)
- Central Valley (tule) fog has declined since 1980. The decline is linked to vehicle emission regulations (fewer aerosols) as well as warming. [OEHHA 2026 Central Valley Fog indicator](https://oehha.ca.gov/sites/default/files/media/2026-09/07_CentralValleyFog.pdf)
- PPIC says fog has kept declining since 2010, but more slowly. This conflicts with the "stabilised" reading above. [PPIC](https://ppic.org/?p=76136)
- Johnstone and Dawson (2010, PNAS) used West Coast airport ceiling records from 1951 onward, counting cloud base at or below 400 m as fog. They reported a roughly 33% drop in summer fog hours over the century and tied it to a weaker coast-inland temperature gradient and inversion. [UW news release](https://www.washington.edu/news/2010/12/13/decline-of-west-coast-fog-brought-higher-coastal-temperatures-last-60-years-2/); [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC2822705)
- Whether the warming argument holds is described as "still an open scientific question". The PDO (Pacific Decadal Oscillation) is raised as an alternative explanation for the century-scale trend. [UC Davis LAWR](https://lawr.ucdavis.edu/news/fog-free-san-francisco-scientists-ponder-californias-climate-future); [Eos review, Torregrosa, O'Brien and Faloona](https://eos.org/features/coastal-fog-climate-change-environment)
- Williams et al. (2015) found that urbanisation raised cloud base height and increased fog in coastal Southern California, so urban effects can push in the opposite direction. [cited in OEHHA 2026](https://oehha.ca.gov/sites/default/files/media/2026-09/07_CoastalFog.pdf)
- A MODIS-based fog and low-cloud record for 2000 to 2020 (NASA DEVELOP) found no discernible trend in Big Sur foggy days. It was validated against GOES only for 2000 to 2009. [NASA NTRS DEVELOP tech paper 2025](https://ntrs.nasa.gov/api/citations/20250008796/downloads/2025Sum_ARC_CaliforniaCoastEco_TechPaper_FD-final.pdf)
- The GOES fog and low-cloud indices of Torregrosa et al. cover only June to September 1999 to 2009 in coastal north and central California. [USGS pub](https://pubs.usgs.gov/publication/70160156)
- Still and Williams (2020) found a significant decline in low cloudiness in the Pacific Northwest over 1996 to 2017. [noted in search summary, not opened](https://pubs.usgs.gov/publication/70169068)
- In Europe, mist and fog days fell sharply over 1976 to 2006 (global visibility archive). The decline was estimated to contribute 10 to 20% of the daytime warming trend. [Vautard et al., ACP 2010](https://acp.copernicus.org/articles/10/4597/2010/acp-10-4597-2010.pdf)
- A 2026 study of Swedish airports found less fog in southern Sweden, likely linked to falling aerosol concentrations. [EGUsphere preprint 2026](https://egusphere.copernicus.org/preprints/2026/egusphere-2026-1795/)

**Foehn / chinook winds**
- A 2026 *Atmosphere-Ocean* paper (Yackel group, Univ. of Calgary) uses ERA5 with a physically based chinook detection algorithm. Search excerpts report a winter chinook frequency decline of about 1.13% per decade and weaker chinook warmth, linked to winter and spring cooling in southeastern Alberta since about 1980 and to more frequent northerly air masses. [Atmosphere-Ocean, doi 10.1080/07055900.2026.2716651](https://www.tandfonline.com/doi/full/10.1080/07055900.2026.2716651?af=R) (the full text returned 403; numbers come from search excerpts); [UCalgary release](https://educationnewscanada.com/article/education/level/university/1/1230474/altered-chinook-winds-result-in-cooler-springs-and-winters-study-finds.html); [CTV](https://www.ctvnews.ca/calgary/article/ucalgary-study-finds-climate-change-is-weakening-southern-alberta-chinooks/)
- The classic station definition (Longley 1972) counts 20 or more December to February days with maximum temperature above 5 C. [Alberta Agroclimatic Atlas](https://www1.agric.gov.ab.ca/$department/deptdocs.nsf/ba3468a2a8681f69872569d60073fde1/9cfe40cee400192187256ce7005d5123!OpenDocument)
- A 2026 *Scientific Reports* paper found that foehn (chinook) events, 24% of a 106-day study period, amplified winter CO2 losses from a montane peatland. Chinook impacts are still being studied one site at a time. [Sci. Rep. 2026](https://www.nature.com/articles/s41598-026-50725-6)
- California downslope winds: earlier work found little or no trend in Diablo or Santa Ana wind frequency or intensity, and "no studies exist on the long-term variability of Sundowners". [par.nsf.gov 10483800](https://par.nsf.gov/servlets/purl/10483800)
- Santa Ana winds: 71-year record. From January to March, hot Santa Ana events are increasing and cold ones decreasing. [Climate Dynamics 2021](https://link.springer.com/article/10.1007/s00382-021-05802-z) For the late 21st century, an 18% frequency drop is projected, largest in fall and spring. [SW CASC summary of Guzman-Morales et al.](https://swcasc.arizona.edu/publication/santa-ana-winds-southern-california-their-climatology-extremes-and-behavior-spanning)

**Atmospheric rivers (A3)**
- ARTMIP Tier 2: the spread among detection algorithms is larger than the spread among reanalyses. Relative-threshold algorithms agree better across reanalyses than absolute-threshold ones. [Collow et al. 2022, NASA NTRS](https://ntrs.nasa.gov/citations/20220018193)
- ARTMIP Tier 1 (Rutz et al. 2019): AR frequency, duration and seasonality vary widely between methods, while coastal landfall latitude distributions are similar. [PNNL summary](https://www.pnnl.gov/publications/atmospheric-river-tracking-method-intercomparison-project-artmip-quantifying)
- The 3rd ARTMIP workshop lists as open: AR "flavours" that current trackers ignore, the AR life cycle from genesis to decay ("what causes the genesis of ARs?"), and the need for objective physics-informed clustering. [3rd ARTMIP Workshop Report](https://portal.nersc.gov/cascade/artmip/workshop_report/3rd_ARTMIP_Workshop_Report_final.pdf); [DOE highlight](https://eesm.science.energy.gov/research-highlights/detection-uncertainty-matters-understanding-atmospheric-rivers)

**Forecast verification (A5)**
- MDL reports that NWS max/min temperature forecast skill has risen significantly since the late 1960s. [MDL paper](https://www.weather.gov/media/mdl/JNWPUpaper_200404.pdf) A 2017 study found NBM (National Blend of Models) temperature skill comparable to NDFD (National Digital Forecast Database), verified against both URMA and METARs. [AMS2017 NBM verification](https://www.weather.gov/media/mdl/AMS2017-NBMVerification.pdf)
- MDL runs a public NDFD verification site with basic statistics. [NOAA VLab NDFD verification](https://vlab.noaa.gov/web/mdl/ndfd-verification-help)
- Iowa Environmental Mesonet (IEM) archives MOS from about 2000 onward and the NBM, with CSV/JSON APIs. After 25 Feb 2020 the NBM is archived only for the 01, 07, 13 and 19 UTC cycles. [IEM MOS archive](https://mesonet.agron.iastate.edu/mos/); [IEM MOS download](https://www.mesonet.agron.iastate.edu/mos/fe.phtml)
- One example of independent single-site verification from the IEM archive: Mount Washington summit, GFS MOS vs NAM MOS vs NBM (2024). [KMWN MOS verification](https://mountwashington.org/wp-content/uploads/2024/08/KMWN_MOS_Verification.pdf)

**GLM lightning (A6)**
- GLM detection efficiency depends on flash area and length, cloud water and ice, flash height, brightness and distance from nadir. Detection falls toward the edge of the field of view because pixel thresholds rise there. [NOAA repository](https://repository.library.noaa.gov/view/noaa/65041); [Virts GLM science team 2023](https://goes-r.nsstc.nasa.gov/home/sites/default/files/2023-12/02_Virts_2023_GLM_science_team.pdf)
- False alarm rate is sensitive to the matching window used (plus or minus 200 ms vs 10 min), which changes previously reported performance. [Virts & Koshak, Earth and Space Science 2021](https://doaj.org/article/2ff0bd9ebe3d4ab6ab71fa57cb9876ba)
- A West Texas LMA (Lightning Mapping Array) vs GLM flash-density comparison over 46 months applied detection-efficiency corrections. Examples: about 50% reduction for medium-small flashes, and a 10 to 30% drop in flash detection efficiency per tenfold increase in ice water path. [Weiss GLM 2023 slides](https://goes-r.nsstc.nasa.gov/home/sites/default/files/2023-12/05_Weiss_GLM23.pdf) (slides only)
- In the western US 2020 to 2022, GOES-East and GOES-West GLM saw only 9% and 19% of the specific flashes that ignited fires, though they nearly always saw nearby lightning. Ignition flashes were larger and 3 to 4 times brighter. [Rudlosky 2023 GLM meeting](https://goes-r.nsstc.nasa.gov/home/sites/default/files/2023-12/04_GLM_Science_Meeting_2023_Rudlosky.pdf); [Rudlosky et al. JAMC 2025](https://www.ssec.wisc.edu/~jasono/papers/rudlosky_jamc_dec2025.pdf)
- The usual 2.5 mm/day "dry lightning" threshold does not capture ignition risk well. Ecoprovince-specific thresholds are proposed instead. [Kalashnikov et al. GRL 2023](https://doaj.org/article/065eefdbeebf4b67840687c2197f7588)

**Rapid intensification (A7)**
- Atlantic HURDAT2 1971 to 2020, three eras, no fixed RI threshold: mean peak 24 h intensification rates rose about 27% from the historical to the modern era. The intermediate and modern eras do not differ significantly. [Garner, Sci. Rep. 2023](https://www.nature.com/articles/s41598-023-42669-y.pdf)
- A study using a 30 kt/24 h threshold found no warming-linked RI trend over 1950 to 2014. A 95th-percentile definition gave a different answer (Bhatia et al. 2019). [summarised in Sci. Rep. 2023](https://link.springer.com/10.1038/s41598-023-42669-y)
- A Nature Communications paper argues that global intensification trend work has relied only on IBTrACS, likely adding systematic bias, and that global trend conclusions "must be treated with caution". [Nat. Commun. 2019, s41467-019-08471-z](https://link.springer.com/10.1038/s41467-019-08471-z)
- A 2026 arXiv preprint re-examines the Kossin-style ratio of major hurricanes. It argues the trend came mainly from fewer Category 1 observations, not more Category 3 to 5, and that the picture changes for 1979 to 2023. [arXiv 2603.07849](https://arxiv.org/pdf/2603.07849) (not peer reviewed)
- Near-coast intensification: about +3 kt/24 h globally over 1979 to 2020 (Balaguru et al. 2024, Earth's Future), attributed to lower shear. Not significant near the Gulf coast (2022 GRL, US coasts) or the west coast of Mexico. [PNNL 2024](https://www.pnnl.gov/publications/climate-change-will-increase-coastal-tropical-cyclone-intensification-rates-globally); [PNNL 2023](https://www.pnnl.gov/publications/increasing-hurricane-intensification-rate-near-us-atlantic-coast)
- Li et al. (2023, Nat. Commun.) found increasing offshore RI, but the offshore-ratio trend is not significant (p = 0.09). [Nat. Commun. 2023](https://www.nature.com/articles/s41467-023-40605-2.pdf)

**Smoke (A8)**
- The EPA PurpleAir correction was extended to smoke (Barkjohn et al. 2022). Twelve of thirteen ambient sensors met EPA targets. Uncorrected data respond nonlinearly above about 300 ug/m3. [PMC9784900](https://pmc.ncbi.nlm.nih.gov/articles/PMC9784900/)
- Jaffe et al. (AMT 2023): the EPA equation slightly underestimates PM2.5 in smoke, by about 20% above 600 ug/m3. They also propose a separate dust equation. [AMT discussion](https://amt.copernicus.org/preprints/amt-2020-413/amt-2020-413-ATC2.pdf) (seen via search excerpt)
- Camp Fire 2018, WRF-Chem: San Francisco-area PM2.5 peaked above 200 ug/m3 and stayed above 50 for nearly two weeks. [ACP 2020](https://acp.copernicus.org/articles/20/14597/2020/acp-20-14597-2020.pdf)
- During CalFiDE, smoke shading cut boundary-layer mixing (vertical velocity variance) by up to two orders of magnitude. The site appears to be inland, not the Bay. [ACP 2024 / Carroll et al.](https://acp.copernicus.org/articles/24/9059/2024/acp-24-9059-2024.pdf)
- A Bay Area 2020 smoke analysis showing a near-surface inversion trapping smoke exists only as a NASA student slide deck. [NTRS slides](https://ntrs.nasa.gov/api/citations/20210026780/downloads/Final%20Presentation%20SGG.pdf)

**Radiosondes (A2)**
- IGRA v2.2 holds quality-controlled radiosonde and pilot-balloon data from more than 2,800 stations. Raw IGRA2 is not homogenised, so trend work needs RHARM-type adjustments. RHARM uses GRUAN-mimicking adjustments since 2004 and statistical ones before, on 16 standard levels from 1978. [Clim. Dyn. 2025 wind trend](https://link.springer.com/article/10.1007/s00382-025-08005-y); [RHARM, AMT 2025](https://amt.copernicus.org/articles/18/2919/2025/)

### Inferences
- The chinook example in the brief is no longer untouched. ERA5 trends for southern Alberta were published in 2026. What remains open is whether station records (ECCC hourly data from Calgary, Lethbridge, Pincher Creek going back decades) reproduce an ERA5-detected decline. This matters because reanalysis at about 31 km smooths the Rockies lee. Other chinook zones also remain open: the Montana Rocky Mountain Front, the Colorado Front Range (Boulder windstorms) and the BC interior.
- Fog has an attribution problem that one person can test. Europe, Sweden and the Central Valley all point to aerosol reduction as a driver. The coastal California literature argues over temperature gradients and the PDO. A bridge would be to test whether the aerosol-driven explanation that works for radiation fog in Madrid (inland) differs in kind from advection fog in SF. The planned A1 SF vs Madrid comparison sits exactly on this contrast.
- The mismatch between "airport ceilings stabilised" and "satellite shows no trend 2000 to 2020" leaves room for a GOES-16/18 era (2017 onward) fog/low-cloud product compared directly with the ASOS ceiling series at SFO, OAK and HAF.
- For AR work, a single-algorithm "AR count is up" result is weak by construction. A defensible small project would run two or three simple detectors (absolute and relative IVT thresholds) on ERA5 and report the spread as the result.
- In RI work, the threshold and the dataset are the result. A small project could re-run one published RI trend with alternative thresholds and record-homogenisation choices (the 2026 arXiv paper does this for the category ratio).

### Gaps
- I could not open the 2026 *Atmosphere-Ocean* chinook paper (HTTP 403). Its data period, its use of station data, and its stated future work are unverified.
- I did not find an IPCC AR6 WG1 knowledge-gaps passage specific to these topics. Not searched in depth.
- I did not retrieve Bhatia et al. 2019 itself, so its caveats come second-hand.

## Q2. Where is coverage geographically or temporally thin?

### Takeaway
Gaps that look clearly open: no published fog trend study for Madrid-Barajas specifically; no GOES-based 2000 to 2020+ California coastal stratus trend; no long-term Sundowner or Diablo wind trend analysis; no published Bay Area vertical-profile study of smoke and the marine layer; no 2020s NDFD-archive skill trend analysis; and the chinook decline found with ERA5 has not been replicated with stations or extended to other chinook zones.

### Cited Findings
- **Madrid fog.** Searching "fog frequency trend Madrid Spain Iberian Peninsula airports decline" found no Madrid-Barajas trend paper. Madrid is cited only as a place where fog has been studied ([MDPI Atmosphere 11/1239](https://www.mdpi.com/2073-4433/11/11/1239)). Portuguese airports were studied over 17 years of half-hourly METARs ([UiTM/DOAJ record](https://openaccess.library.uitm.edu.my/Record/doaj-971ca3a05874455bb75008ba8707a38a)). AEMET has a technical note ([AEMET NT47](https://repositorio.aemet.es/bitstream/20.500.11765/18095/1/NT47ing-AIREP.pdf)). A 2025 NPG paper found a declining fog trend at an unnamed airport using ERA5 plus machine learning ([NPG 32/89](https://npg.copernicus.org/articles/32/89/2025/)). Confidence the gap is open: Medium. Spanish-language literature and AEMET reports were not searched.
- **GOES-era California stratus trend.** Searching "satellite stratus fog trend California coast 2000-2020 Torregrosa GOES" found GOES indices only for 1999 to 2009 ([USGS](https://pubs.usgs.gov/publication/70160156)) and MODIS for 2000 to 2020 in Big Sur only ([NTRS](https://ntrs.nasa.gov/api/citations/20250008796/downloads/2025Sum_ARC_CaliforniaCoastEco_TechPaper_FD-final.pdf)). Confidence: Medium.
- **SF fog after 2010.** Searching "Faloona San Francisco fog decline Johnstone Dawson..." found no peer-reviewed update of the 1951 to 2008 airport ceiling series. Only secondary sources (PPIC, OEHHA) discuss post-2010 behaviour. Confidence: Medium.
- **Sundowners (Santa Barbara).** "No studies exist on the long-term variability of Sundowners." [par.nsf.gov 10483800](https://par.nsf.gov/servlets/purl/10483800). Confidence: High (stated in print). Diablo winds: only earlier null-trend results were found. Confidence: Medium.
- **Chinook outside southern Alberta.** Searching "chinook foehn wind climatology trend Alberta" and "foehn chinook trend climate change western Canada paper 2023 2024 2025" found only the 2026 Alberta ERA5 paper. Confidence: Medium for Montana/Colorado/BC (not searched by name).
- **Bay Area smoke vertical structure.** Searching "wildfire smoke marine layer San Francisco Bay Area surface PM2.5 vertical mixing study" found only slides and model studies ([NTRS slides](https://ntrs.nasa.gov/api/citations/20210026780/downloads/Final%20Presentation%20SGG.pdf); [ACP 2020](https://acp.copernicus.org/articles/20/14597/2020/acp-20-14597-2020.pdf)). Confidence: Medium.
- **NDFD/NBM skill over the 2020s.** Searching "NWS National Digital Forecast Database archive verification temperature forecast skill trend" found 1986, 2004 and 2017 work only ([NOAA 1986](https://repository.library.noaa.gov/view/noaa/30542); [MDL 2004](https://www.weather.gov/media/mdl/JNWPUpaper_200404.pdf)). Confidence: Medium. ForecastAdvisor-type commercial comparisons were not checked.
- **GLM-era climatology of fire-season lightning in the Bay Area / NorCal Coast Ranges.** NLDN-based dry lightning work exists for central/northern California, 1987 to 2020 (about 46% of CG flashes were dry, May to October) ([escholarship](https://escholarship.org/content/qt35c697vj/qt35c697vj.pdf)). GLM ignition work covers the whole West for 2020 to 2022 ([JAMC 2025](https://www.ssec.wisc.edu/~jasono/papers/rudlosky_jamc_dec2025.pdf)). Confidence that a GLM-only coastal NorCal climatology is undone: Low to Medium.
- **Near-coast RI in the East Pacific / Mexico.** Coverage exists but shows no significant trend ([PNNL](https://www.pnnl.gov/publications/global-increase-nearshore-tropical-cyclone-intensification)), so the area is studied but unsettled.

### Inferences
- The strongest "known method, new place" candidates: (a) station-based chinook frequency trends at ECCC stations, compared with the ERA5 result; (b) Sundowner and Diablo frequency trends from ISD hourly winds plus ERA5 pressure gradients; (c) Madrid-Barajas fog/visibility trends with an aerosol covariate; (d) GOES-16/18 low-cloud trends vs SFO/OAK ceilings.
- Bridge ideas visible in the literature: fog decline and aerosol reduction (air-quality policy as a natural experiment, Central Valley vs Madrid); smoke shading suppressing mixing, measurable as a change in the diurnal temperature range at ASOS stations on smoke days vs PurpleAir PM.

### Gaps
- Non-English literature (Spanish, German foehn literature) was not searched, so Madrid and foehn gaps may be weaker than they look.
- Google Scholar was not queried directly. Web search is a weaker check for "nobody has done X".

## Q3. Which public datasets make each gap tractable?

### Takeaway
Every gap above can be worked on a laptop if you subset by station or region. Heavy items: full-disk GOES imagery and the 20-second GLM files (use pre-gridded products or small boxes), and global ERA5 (use the CDS API single-point/area extracts or the ARCO Zarr store).

### Cited Findings
- IEM MOS/NBM archive: free, CSV/JSON API, MOS from 2000, NBM partial cycles after Feb 2020. [IEM](https://mesonet.agron.iastate.edu/mos/fe.phtml)
- IGRA v2.2: more than 2,800 stations, not homogenised. RHARM is a homogenised alternative. [Clim. Dyn. 2025](https://link.springer.com/article/10.1007/s00382-025-08005-y); [AMT 2025](https://amt.copernicus.org/articles/18/2919/2025/)
- MDL NDFD verification statistics (summary-level). [VLab](https://vlab.noaa.gov/web/mdl/ndfd-verification-help)
- PurpleAir via the AirNow Fire and Smoke Map uses the EPA-corrected values. [EPA](https://www.epa.gov/node/263141)

### Inferences (dataset facts from background knowledge, not re-verified this session)
- NOAA ISD / Global Hourly: METAR ceiling, visibility and wind for SFO, OAK, MAD (LEMD), YYC. Free, roughly MB per station-year. Best for fog and chinook. Note ASOS conversion (mid-1990s) breaks in ceiling and visibility reporting. A known homogeneity trap: ASOS ceilometers report only up to 12,000 ft and changed observation practice.
- ECCC historical climate data: hourly data for Calgary International goes back decades. Free bulk CSV download. Station merges (e.g. Calgary Intl vs Calgary Intl CS) need stitching.
- ERA5: free with a CDS account. Point/area time series are small. The ARCO-ERA5 Zarr on Google Cloud avoids the queue.
- GOES-16/18 GLM L2 on AWS (noaa-goes16/18 buckets), roughly 20 s files, very large in aggregate. Gridded GLM products, or a box over California, keep it manageable. Mind the GOES-17 cooling issue and the GOES-West switch from 17 to 18 (2023) in any trend.
- HURDAT2 (small text file, Atlantic and NE Pacific) and IBTrACS (CSV/netCDF). Both free and small. ADT-HURSAT offers a homogenised alternative.
- AirNow / EPA AQS: free. PurpleAir API now needs a key and has usage costs (licence friction), but historical data can also come via EPA-corrected maps or the AQS collocation data.
- CW3E AR catalogs / ARTMIP: ARTMIP catalogs are on the NERSC portal. [ARTMIP portal](https://portal.nersc.gov/cascade/artmip/workshop_report/3rd_ARTMIP_Workshop_Report_final.pdf)

### Gaps
- I did not verify the current PurpleAir API pricing or licence terms, ARCO-ERA5 coverage dates, or ISD format changes in 2026.

## Q4. Assumptions or published numbers questioned by later work

### Takeaway
Several widely quoted numbers depend on method choices that later work questioned: the 33% fog decline (the period it covers and the cause), RI trends (threshold and dataset), the major-hurricane fraction trend, GLM detection efficiency and false alarm rate (matching window), the 2.5 mm dry-lightning threshold, the PurpleAir correction at extreme smoke concentrations, and single-algorithm AR climatologies.

### Cited Findings
- Fog decline: the airport series appears to have stabilised and satellites show no trend over 2000 to 2020, against the "continued slower decline" view. [OEHHA 2026](https://oehha.ca.gov/sites/default/files/media/2026-09/07_CoastalFog.pdf); [NTRS](https://ntrs.nasa.gov/api/citations/20250008796/downloads/2025Sum_ARC_CaliforniaCoastEco_TechPaper_FD-final.pdf); [PPIC](https://ppic.org/?p=76136)
- RI: 30 kt threshold vs percentile, IBTrACS vs ADT-HURSAT. [Nat. Commun. 2019](https://link.springer.com/10.1038/s41467-019-08471-z); [Sci. Rep. 2023](https://www.nature.com/articles/s41598-023-42669-y.pdf)
- Major-hurricane fraction (Kossin et al. 2020) re-examined. [arXiv 2603.07849](https://arxiv.org/pdf/2603.07849) (preprint)
- GLM false alarm rate depends on the matching window. [Virts & Koshak 2021](https://doaj.org/article/2ff0bd9ebe3d4ab6ab71fa57cb9876ba)
- Dry-lightning threshold. [Kalashnikov 2023](https://doaj.org/article/065eefdbeebf4b67840687c2197f7588)
- PurpleAir correction underestimates at more than 600 ug/m3. [Jaffe et al.](https://amt.copernicus.org/preprints/amt-2020-413/amt-2020-413-ATC2.pdf)
- AR climatology is dominated by the algorithm choice. [Collow et al. 2022](https://ntrs.nasa.gov/citations/20220018193)
- Santa Ana: older "no trend" findings vs a later finding that hot Santa Ana events are increasing and cold ones decreasing. [Clim. Dyn. 2021](https://link.springer.com/article/10.1007/s00382-021-05802-z)

### Inferences
- A recurring pattern: trend claims based on threshold-defined events (fog under 400 m ceiling, RI 30 kt, chinook above 5 C, dry lightning under 2.5 mm, AR IVT above 250) are sensitive to the threshold. A "threshold sensitivity surface" (trend as a function of threshold) is a cheap, honest test that fits the user's existing trend-with-AR(1) tooling.

### Gaps
- No direct published rebuttal of the 2026 chinook result exists yet (too recent).

## Q5. Rough tractability for one person

### Takeaway
Most tractable (days to weeks): chinook station replication, Sundowner/Diablo trends, Madrid vs SF fog with ISD, threshold-sensitivity RI on HURDAT2, IEM-based NBM/MOS verification at chosen stations. Moderate: GOES low-cloud trends, ERA5 multi-detector AR spread over California, PurpleAir/AirNow smoke-mixing diagnostics. Hardest: GLM climatology with detection-efficiency correction (data volume, instrument artifacts).

### Cited Findings
- Small-data sources: HURDAT2/IBTrACS (see Q3), IEM API ([IEM](https://mesonet.agron.iastate.edu/mos/)).
- Difficulty drivers for GLM: detection efficiency varies with flash size, ice and viewing angle ([NOAA repository](https://repository.library.noaa.gov/view/noaa/65041)).

### Inferences
| Gap | Data volume | Method difficulty | Fit with user library | Gap-open confidence |
|---|---|---|---|---|
| Chinook station replication + other zones | Small (ECCC/ISD hourly) | Low to medium (event detection, trend with AR(1)) | Strong | Medium |
| Sundowner / Diablo trend | Small (ISD + ERA5 point) | Low | Strong | High (Sundowner) / Medium |
| Madrid-Barajas fog trend with aerosol covariate | Small | Low to medium (ASOS/METAR homogeneity) | Strong | Medium |
| SF fog post-2010 ceilings vs GOES-16/18 | Medium (GOES subset) | Medium | Good (EOF, seasonal decomposition) | Medium |
| AR detector spread for California landfalls | Medium (ERA5 IVT) | Medium | Good | Low to Medium (ARTMIP covers much) |
| NBM/NDFD skill trend 2020s at chosen stations | Small | Low | Strong | Medium |
| RI threshold-sensitivity re-analysis | Tiny | Low | Strong | Low (many have tried; value is in the sensitivity framing) |
| GLM NorCal fire-season climatology | Large | High (detection efficiency, GOES-17 artifacts) | Moderate | Low to Medium |
| Smoke vs mixing / diurnal temperature range in the Bay | Small to medium | Medium (PurpleAir correction) | Good | Medium |

### Gaps
- Tractability ratings are my judgment, not sourced.
