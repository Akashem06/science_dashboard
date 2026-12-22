# Cross-field sensor bridges and how independent researchers find and validate open questions

Scope: (A) "one sensor, another field" bridges and data-fusion gaps across Earth, ocean, atmosphere, space and life science that one person could work on with public data; (B) how independent researchers produce real results and check that a question is still open. Compiled 2026-11-30. This does not propose finished research questions; it lays out the landscape.

Search log (22 tool calls; one search was rate-limited and returned nothing usable):
1. microseism wave climate proxy trend (good)
2. GNSS-IR tide gauge / snow depth review (good)
3. seismometers thunder / turbines / COVID noise (FAILED, rate limit; re-run as #5)
4. RNAAS amateur TESS citizen science (partial)
5. Lecocq 2020 COVID seismic quieting (good)
6. tide gauge + GPS vertical land motion gap (good)
7. DAS submarine cable whales/waves/earthquakes review (good)
8. reanalysis of public data overturning published estimates (good)
9. Nic Lewis / Resplandy retraction (good)
10. fetch: earth.com on Nature 2026 coastal baseline study (good, secondary source)
11. gray whale strandings and solar activity (good; no follow-up found)
12. weather radar insects / aeroecology (good)
13. citationchaser (good)
14. Raspberry Shake peer-reviewed results (company-sourced counts)
15. Uri Alon, choosing a scientific problem (good)
16. Hunga Tonga Lamb wave, barometers, GNSS TEC (good)
17. fetch: RNAAS author guidelines (good, primary)
18. mining "future work" sections (good)
19. low-cost GNSS-IR water level, Raspberry Pi (good)

Overall confidence: high for the existence and key numbers of the bridges cited; medium for "how open" each bridge is (I did not run per-topic paper counts in OpenAlex/Scholar, which is the validation step described in section 4); low-to-medium for claims about tool features I could not fetch directly (Semantic Scholar, OpenAlex, ADS, Connected Papers).

## 1. Which sensor bridges have only a handful of papers or have been applied in only one region? (Part A catalogue)

### Takeaway
Several well-proven bridges rest on a small number of anchor papers, often one network or one region: microseism-as-wave-climate (about two global trend papers), DAS on seafloor telecom cables (a few cable-specific case studies, mostly Europe/Arctic/US Pacific Northwest), gray-whale strandings vs solar radio noise (one paper, no replication found), weather-radar insect monitoring (strong in the US, data-access-limited elsewhere), low-cost GNSS-IR water level (prototypes, no multi-site citizen network found), and tide-gauge vertical land motion (only a minority of gauges have colocated GNSS). These are the places where "known method, new region or new record length" is most plausible.

### Cited Findings

Seismology as ocean/atmosphere sensor (microseisms)
- Ocean waves generate seismic background noise; microseisms sit at longer periods than most human noise, so they act as an ocean-state proxy that many seismographs record worldwide ([PMC10620394, Aster et al. 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10620394)).
- Aster et al. 2023 (Nature Communications, doi 10.1038/s41467-023-42673-w) used 52 seismograph sites and found primary microseism intensity rising since the late 1980s; press coverage quotes wave energy rising about 0.27% per year, fastest in the North Atlantic ([Nature Comms](https://link.springer.com/article/10.1038/s41467-023-42673-w); [CSU press release](https://newsmediarelations.colostate.edu/2023/11/07/seismology-records-growing-rumble-of-climate-change/)).
- Records also show damping from Antarctic sea-ice growth/retreat and ENSO highs and lows ([The Conversation](https://theconversation.com/how-global-warming-shakes-the-earth-seismic-data-show-ocean-waves-gaining-strength-as-the-planet-warms-217068)).
- Earlier: Aster et al. 2010 (GRL) used Global Seismographic Network data 1972-2009 and found positive Northern Hemisphere trends; argued the primary (single-frequency) band is a better proxy than the volatile double-frequency band ([ADS 2010GeoRL..3714303A](https://ui.adsabs.harvard.edu/abs/2010GeoRL..3714303A)).
- Stated caveat: the primary band reflects seafloor forcing by waves in shallow water and is an imperfect proxy for overall ocean wave activity ([PMC10620394](https://pmc.ncbi.nlm.nih.gov/articles/PMC10620394)).

Seismology as human-activity sensor
- Lecocq et al. 2020, Science 369:1338-1343 (doi 10.1126/science.abd2438): COVID lockdowns cut high-frequency seismic noise by up to 50% for months, the longest and most prominent anthropogenic noise reduction on record; noise correlated with independent human-mobility data; code and data on GitHub ([USGS record](https://www.usgs.gov/publications/global-quieting-high-frequency-seismic-noise-due-covid-19-pandemic-lockdown-measures); [Caltech](https://authors.library.caltech.edu/104578)).

Fiber-optic DAS on seafloor telecom cables
- Toulon (France) telecom cable: DAS recorded earthquakes and seafloor effects of ocean waves shoaling ([Sladen et al. 2019, PMC6920424](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6920424/)).
- Svalbard: a 120 km cable segment captured whales, storms, ships and earthquakes ([Sci Rep 2022, PMC9649797](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9649797/)).
- Xenaki, Gerstoft, Williams and Abadi 2025 review of DAS theory and ocean applications, demonstrating with publicly available Ocean Observatories Initiative Regional Cabled Array DAS data (whales, ships, earthquakes) ([arXiv 2502.18344](https://arxiv.org/html/2502.18344v3)).
- Naveira Garabato et al. (EGUsphere preprint 2025) review distributed optical fibre sensing in physical oceanography (temperature, strain, currents) as a way to fill circulation-observing gaps ([egusphere-2025-3624](https://egusphere.copernicus.org/preprints/2025/egusphere-2025-3624/egusphere-2025-3624-ATC2.pdf)).

GNSS as water/snow sensor (GNSS-IR)
- GNSS interferometric reflectometry uses one upward antenna receiving direct and reflected signals; reviewed as a high-resolution supplement to sea-level observing ([MDPI Remote Sensing 2024](https://mdpi.com/2072-4292/16/10/1754)).
- gnssrefl (open-source Python, Larson): GNSS-IR vs a collocated tide gauge correlation better than 0.99; snow depth needs a user-defined snow-free bare-ground reflector height ([GPS Solutions, gnssrefl](https://link.springer.com/article/10.1007/s10291-024-01694-8)).
- Snow depth and soil moisture accuracy about 0.04 m and 0.04 m3/m3 (Larson 2016 WIREs Water) ([PDF](https://www.unavco.org/data/gps-gnss/derived-products/pbo-h2o/publications/overview/Larson_2016-WIRES_Water.pdf)).
- Low-cost: University of Bonn "Raspberry Pi Reflector" single-frequency GPS + Raspberry Pi, under US$150 (2021), Water Resources Research 2022; being deployed in the Rhine valley to validate SWOT water levels ([EGU24-14817](https://meetingorganizer.copernicus.org/EGU24/EGU24-14817.html); [Uni Bonn](https://www.uni-bonn.de/en/news/272-2022)). Reported limit: rivers at least about 40 m wide ([phys.org](https://phys.org/news/2022-11-low-cost-sensor-rivers.pdf)).
- ISPRS 2025/2026: u-blox F9P on solar Raspberry Pi processed with gnssrefl, RMSE 3.1 cm and r = 0.997 vs co-located tide gauge ([ISPRS Archives](https://isprs-archives.copernicus.org/articles/XLVIII-5-W4-2025/183/2026/)).

Tide gauges + GNSS (land motion vs sea level)
- Only a few tide gauges have GNSS receivers; one count gives 130 GNSS stations within 1 km of GLOSS tide gauges; VLM can vary over tens of km ([Ocean Science 2021](https://os.copernicus.org/articles/17/35/2021/); [Kleinherenbrink et al. 2018](https://os.copernicus.org/articles/14/187/2018/os-14-187-2018.pdf)).
- Kleinherenbrink et al. compared eight approaches to estimate VLM trends at 570 tide gauges from GNSS and altimetry ([ADS 2018AGUFM.G52A..05K](https://ui.adsabs.harvard.edu/abs/2018AGUFM.G52A..05K)).
- Snippet claim (unverified against original): only 14% of GLOSS gauges have colocated GNSS, per Woppelmann and Marcos 2016 ([Liu 2024 AGG PDF](https://www.irsm.cas.cz/materialy/acta_content/2024_doi/Liu_AGG_2024_0027.pdf)).
- Required VLM accuracy at tide gauges is about 0.5 mm/yr ([Springer TIGA chapter](https://link.springer.com/chapter/10.1007/1345_2022_150)).

Weather radar as biology sensor
- Bauer, Tielens, Haest review biological and weather-surveillance radars for insect monitoring and link them to essential biodiversity variables ([Phil Trans B, PMC11070259](https://pmc.ncbi.nlm.nih.gov/articles/PMC11070259)).
- PNAS: NEXRAD tracked Hexagenia mayfly emergence over western Lake Erie; more than 50% decline 2012-2019 ([NSF](https://www.nsf.gov/news/weather-radar-records-drastic-drop-mayfly)).
- 2025 Global Change Biology: NEXRAD shows fewer insects above warming areas across the contiguous US ([NSF PAR](https://par.nsf.gov/servlets/purl/10560268)).
- Open problems named: taxonomic identification, altitude-dependent sampling with range, and in many countries radar data are not available for ecology at all ([Hueppop et al. 2019 Ecography](https://researchonline.jcu.edu.au/71344/1/Hueppop_Ecography2019.pdf); [NSF PAR](https://par.nsf.gov/biblio/10560268)).

Space weather as biology driver
- Granger, Walkowicz, Fitak, Johnsen 2020 (Current Biology, doi 10.1016/j.cub.2020.01.028): 186 healthy live gray whale strandings (NOAA records); strandings about 4.3x more likely on days of high solar radio-frequency noise; authors stress correlation only ([Duke Today](https://today.duke.edu/2020/02/solar-storms-could-scramble-whales-navigational-sense); [EurekAlert](https://www.eurekalert.org/news-releases/580980)).
- My search found no replication, rebuttal or extension to other species or regions (see Gaps).

Atmosphere-ionosphere coupling (one event, many sensors)
- Hunga Tonga 15 Jan 2022: Japanese dense barometer and GNSS arrays show ionospheric disturbances moving at the Lamb wave speed ([Earth Planets Space 2022](https://link.springer.com/10.1186/s40623-022-01674-7)).
- A commercial dense weather-sensor network ("Soratena", Weathernews) recorded the few-hPa pressure pulse 8000 km away ([Hokkaido eprint](https://eprints.lib.hokudai.ac.jp/repo/huscap/all/90339/Earth%20Planets%20Space_74_112.pdf)).
- Separating tsunami-driven from Lamb-wave-driven ionospheric signatures is a named problem; many GNSS-TEC volcanic studies are near-field (within about 1000 km) ([Pure Appl Geophys 2023](https://link.springer.com/10.1007/s00024-023-03271-5)).

Citizen sensor networks
- Raspberry Shake claims 75 to 83+ peer-reviewed papers using its data (company count, treat as approximate) ([Raspberry Shake](https://raspberryshake.org/peer-reviews/)).
- 2021 Haiti Nippes earthquake: volunteer-hosted Raspberry Shake stations helped characterise rupture and aftershocks (Calais et al.) ([EurekAlert](https://www.eurekalert.org/news-releases/945548)).
- Wellington: Raspberry Shake + GeoNet effective for locating and characterising earthquakes (Seismica 2025) ([DOAJ](https://doaj.org/article/d091b9acc9ca404ebfe54140915d7dab)).

### Inferences
- "Thin" bridges by anchor-paper count (from what surfaced, not a systematic count): microseism wave-climate trends (essentially one research group, two global papers, 2010 and 2023); whale strandings vs solar noise (one paper, one species, one coast); low-cost GNSS-IR (prototype papers, single sites); Lamb-wave detection by citizen/commercial barometers (Japan-centric). These match the user's library well: trend with AR(1) noise, spectral fitting, event detection, and seasonal decomposition are exactly the tools these papers use.
- Region gaps likely to exist: microseism trends at Southern Hemisphere or Indian Ocean stations individually; GNSS-IR at existing geodetic stations near water that have never been processed (public RINEX archives); weather radar ecology outside the US/Europe where data are open (e.g. some national radar archives); VLM at the ~86% of GLOSS gauges without colocated GNSS (if the 14% figure holds).
- Fusion gaps the notes suggest: microseisms vs satellite/buoy wave reanalysis over the same decades; GNSS-IR snow depth vs SNOTEL or reanalysis; radar insect/bird biomass vs temperature trends; tide gauge minus GNSS minus altimetry closure at single sites.
- Seismic noise as a social/mobility sensor (Lecocq) has open public data and code, so regional reproduction plus extension (other disruptions, holidays, long-term urban growth) is cheap.

### Gaps
- I did not count papers per bridge in OpenAlex/Scholar; "handful of papers" is judged from search results, not measured. This is the first validation step for any candidate.
- Not covered due to tool budget: cosmic-ray neutron soil moisture, GRACE gravity as hydrology/earthquake bridge, infrasound networks (IMS), hydrophone T-phases, lightning networks vs TGFs, smartphone barometers (e.g. crowd pressure networks), geomagnetic induction in power grids, InSAR for groundwater. These are known bridges from background knowledge but have no sources in these notes.
- No follow-up to Granger 2020 surfaced; a targeted citation check (forward citations on the DOI) is needed before assuming it is unreplicated.
- Public DAS data availability beyond OOI was not confirmed.

## 2. What reproducibility or re-analysis efforts on public geoscience data have overturned or corrected published numbers?

### Takeaway
Several high-profile corrections came from re-analysing public data or re-running published calculations, at least one by an unaffiliated independent researcher (Nic Lewis on Resplandy et al. 2018, retracted 2019). Common failure modes: systematic errors treated as random (uncertainty underestimated), datum/reference-surface mismatches, single influential data points, and instrument calibration drift caught by an independent sensor.

### Cited Findings
- Resplandy et al. 2018 (Nature) ocean heat uptake from atmospheric O2/CO2: independent researcher Nic Lewis flagged a "major problem" within days of the 1 Nov 2018 publication; authors admitted systematic O2 errors were treated as random; Nature retracted in Sept 2019, noting the method itself remains valid ([phys.org](https://phys.org/news/2019-09-journal-nature-retracts-ocean-warming.html); [RealClimate, Keeling](https://www.realclimate.org/index.php/archives/2018/11/resplandy-et-al-correction-and-response/)).
- Corrected uncertainties roughly fourfold larger, central estimate little changed; republished in Scientific Reports as 1.29 plus/minus 0.79 x 10^22 J/yr (per secondary summaries; framing of Lewis varies by outlet) ([RealClimate](https://realclimate.org/?p=22025); [CBC](https://www.cbc.ca/1.4907377)).
- Satellite altimetry calibration error (early TOPEX record) masked sea-level-rise acceleration; found by comparing satellites with tide gauges (2017) ([Nature news](https://www.nature.com/articles/nature.2017.22312)). This is a sensor-fusion check, the same tide gauge + altimetry logic as section 1.
- Nature 2026 (University of Padova researchers, per press): of 385 coastal hazard assessments, more than 99% handled sea level and land elevation inadequately, about 90% never used measured sea level, about 1% aligned elevations correctly; corrected baselines raise people living below sea level to 77 to 132 million (48 to 68% increase); corrected elevation datasets released ([Earth.com, 1 May 2026](https://www.earth.com/news/errors-found-hundreds-of-sea-level-studies-change-global-coastal-hazard-maps/)). Secondary source; original paper not fetched.
- USGS (2026): an archived data-table error at ODP Site 882 propagated wrong alkenone sea-surface temperatures into several studies; correction proposed by comparing with nearby sites ([USGS](https://www.usgs.gov/publications/correcting-a-systematic-bias-ocean-drilling-project-site-882-alkenone-sea-surface)).
- Adjacent (climate economics, Nature 2024 damages paper): Uzbekistan data error found by removing one country at a time (leave-one-out) by Hsiang and graduate students Bearpark and Hogan; status reported differently by outlets ([Daily Herald via search](https://www.dailyherald.com/?p=1330043); [American Spectator](https://spectator.org/?p=689371), partisan source).

### Inferences
- Cheap, repeatable audit techniques visible in these cases: (1) re-derive uncertainty assuming errors are correlated not independent; (2) check vertical datum/reference surface; (3) leave-one-out sensitivity; (4) compare against an independent sensor (tide gauge vs altimeter). The user's AR(1) trend tool is directly relevant to (1): ignoring autocorrelation is the same class of error.
- Independent auditors gain traction fastest with a narrow, checkable technical claim, posted quickly and publicly, rather than a broad rebuttal (Lewis's critique was acknowledged because the arithmetic was verifiable).

### Gaps
- No systematic geoscience reproducibility study (e.g., a "many analysts" re-analysis of a geophysical dataset) surfaced in my searches; such studies may exist but I did not find them.
- Primary Nature 2026 coastal paper not fetched; authors and DOI unconfirmed here.

## 3. What do successful independent researchers say about picking tractable open problems? (with venues and case studies)

### Takeaway
The clearest guidance is Uri Alon's feasibility x interest framework: discard problems dominated on both axes, avoid "hard equals good", and spend weeks choosing. Independent and amateur researchers who publish usually join an existing pipeline (TESS follow-up networks, Raspberry Shake, AAVSO) or use fast, low-barrier venues such as RNAAS, which explicitly accepts works in progress, comments and null results.

### Cited Findings
- Alon 2009 (Molecular Cell 35:726-728): rank problems on feasibility and interest; erase any problem beaten on both; aim for top-right; many projects are hard and low-interest because of a belief that hard equals good; his lab bars committing to a problem before 3 months; interest is personal (test: do ideas keep returning for months) ([PubMed 19782018](https://pubmed.ncbi.nlm.nih.gov/19782018/); [PDF](https://li.me.jhu.edu/wp-content/uploads/Alon_2009.pdf)).
- Alon: career stage shifts the weighting; short-horizon researchers need problems high on both axes ([PDF](https://www.bri.forth.gr/files/HowToChooseGoodProblem.pdf)).
- RNAAS (Research Notes of the AAS): 1,500 words or fewer, one figure or table, abstract required; not peer reviewed, "moderated but not edited" (moderator Chris Lintott), online within days; accepts works in progress, comments/clarifications, null results, timely observations ([AAS](https://journals.aas.org/research-notes/)). No fee mentioned on that page.
- Amateur-coauthored TESS results: TOI-6883 b confirmed by NASA-funded amateur networks UNITE and Exoplanet Watch with the SETI Institute ([NASA](https://science.nasa.gov/get-involved/citizen-science/talented-teams-tackle-toasty-planet)); TOI-2180 b found by volunteers including citizen scientist Tom Jacobs, study led by Paul Dalba ([NASA](https://science.nasa.gov/?p=60569)).
- Visual Survey Group-style volunteers (Kristiansen, Jacobs, LaCourse and others) publish catalogues such as 97 and 52 eclipsing quadruple candidates from TESS full-frame images ([arXiv 2202.05790](https://arxiv.org/pdf/2202.05790); [arXiv 2510.27470](https://arxiv.org/pdf/2510.27470)).
- Dennis Conti (amateur) received the AAS Chambliss Amateur Achievement Award for exoplanet work tied to TESS follow-up ([Sky & Telescope](https://skyandtelescope.com/astronomy-news/the-2020-chambliss-amateur-achievement-award-goes-to-dennis-conti/)); AAVSO documented its contributions to TESS Year 1 ([JAAVSO](https://apps.aavso.org/jaavso/article/3526)).
- Independent critique route: Nic Lewis published a blog critique within days, which led to correction and retraction ([phys.org](https://phys.org/news/2019-09-journal-nature-retracts-ocean-warming.html)).
- Citizen seismology route: Raspberry Shake data in Haiti, Wellington, Arctic, Strasbourg and El Salvador papers ([Raspberry Shake citizen-science list](https://raspberryshake.org/peer-review-category/citizen-science/); [Frontiers 2020](https://www.frontiersin.org/journals/earth-science/articles/10.3389/feart.2020.00139/pdf)).

### Inferences
- Pattern across cases: the amateur supplies sustained attention to a public dataset (light curves, a station record) and a professional collaborator supplies context or follow-up. For earth/ocean work there is no exact RNAAS equivalent surfaced in my searches; RNAAS covers solar/space-physics-adjacent astronomy items (sunspots, TESS) directly.
- Venues known from background knowledge but NOT verified in this session: AGU ESS Open Archive (preprints), JOSS (software papers, needs a research-software contribution), Zenodo (DOI for code/data), EarthArXiv, Seismica (diamond open access; the Wellington paper is there per the DOAJ link above). Verify submission rules before relying on these.

### Gaps
- Could not verify ESS Open Archive, JOSS or Zenodo policies in this session (tool budget).
- Found no first-person essays by unaffiliated geoscientists on problem selection; Alon's essay is aimed at lab scientists. Hamming's "You and Your Research" is a likely second source but was not fetched.
- No RNAAS paper by a solo amateur in geoscience-adjacent topics was located.

## 4. How can someone verify a gap quickly (Google Scholar, Semantic Scholar, OpenAlex, ADS, Connected Papers)?

### Takeaway
The verifiable, sourced tools from this session are citation chasing (citationchaser) and future-work mining (an established but immature NLP area). A practical gap check combines: backward and forward citations from 2 to 3 anchor papers, a query for the specific (sensor, region, time span) triple, and reading the "future work" and "limitations" paragraphs of the anchor papers and their newest citers.

### Cited Findings
- citationchaser (Haddaway et al., Research Synthesis Methods 2022, doi 10.1002/jrsm.1563): automates backward (references) and forward (citing) chasing from seed DOIs; R package on CRAN (v0.0.4, Jan 2022) and a free Shiny web app accepting DOI lists or RIS/BibTeX; backend is Lens.org (PubMed, PMC, Crossref, Microsoft Academic Graph, CORE) ([CRAN](https://cran.r-project.org/web/packages/citationchaser/index.html); [GitHub](https://www.Github.com/nealhaddaway/citationchaser)).
- Future-work mining: Hu and Wan 2015 extract future-work sentences by regex and classify them as problem / method / evaluation / other ([arXiv 1507.02140](https://arxiv.org/pdf/1507.02140)); a later corpus with six types reached average F1 about 72.6% and notes existing tools cannot reliably find them at scale ([arXiv 2212.13860](https://arxiv.org/abs/2212.13860v1)).
- FutureGen (2025) uses LLMs to extract future-work sentences because they are often merged into conclusions/limitations, and warns LLM-generated directions can be overgeneralised or fabricated ([arXiv 2503.16561](https://arxiv.org/html/2503.16561v3)).
- Domain reviews often list open problems explicitly, e.g. radar aeroecology names taxonomic ID, altitude sampling and data access ([Hueppop 2019](https://researchonline.jcu.edu.au/71344/1/Hueppop_Ecography2019.pdf)); Tonga ionosphere work names tsunami vs Lamb-wave separation ([PAGEOPH 2023](https://link.springer.com/10.1007/s00024-023-03271-5)).
- ADS indexes geophysics as well as astronomy (e.g., GRL and AGU abstracts surfaced via ADS in this session) ([ADS 2010GeoRL](https://ui.adsabs.harvard.edu/abs/2010GeoRL..3714303A); [ADS AGU abstract](https://ui.adsabs.harvard.edu/abs/2018AGUFM.G52A..05K)).

### Inferences
- Suggested quick-check workflow (built from the above, not from a single source):
  1. Pick 2 to 3 anchor papers for the bridge; forward-chase them (citationchaser, or the "cited by" list in Scholar/OpenAlex/ADS). If no citing paper covers your region or record length, that is a candidate gap.
  2. Search the exact triple (sensor + target variable + region/time) with synonyms (e.g. "microseism" / "seismic noise" / "ocean wave proxy"); include AGU/EGU abstracts, which ADS indexes and which often precede papers by 1 to 2 years.
  3. Read future-work and limitations paragraphs of the anchors and of the newest 5 citers; check whether the newest citers already did the obvious extension.
  4. Check dataset reuse: how many papers cite the dataset DOI or software (e.g. gnssrefl, OOI DAS, NEXRAD) in the target region. Low reuse plus an open archive is the signature of a tractable gap.
  5. Look for AGU/EGU abstracts from the last 2 years without a following paper; these signal work in progress (risk of being scooped) or abandoned ideas (opportunity).
  6. Do the leave-one-out / datum / autocorrelation audit from section 2 on the anchor paper's own numbers; a reproduction is publishable even if the extension fails.
- LLM-suggested "gaps" need the same verification; FutureGen's authors report fabrication.

### Gaps
- Not verified this session (background knowledge only, confirm before relying): OpenAlex free API with works filtered by concept and cited-by counts; Semantic Scholar API and its "highly influential citations"; Connected Papers similarity graphs (limited free graphs per month); ADS full-text and "citations"/"references" operators plus data-link facets; Google Scholar "cited by" plus "search within citing articles". These are standard, but feature details and limits in late 2026 were not checked.
- No published study measuring how often a solo researcher's "gap" check misses prior work was found.
