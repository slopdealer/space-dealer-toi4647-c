# ExoFOP-TESS Community TOI (CTOI) Submission Form Packet: TIC 303204165.03 (TOI-4647 Inner Candidate c)

Prepared: 2026-12-06
Submitter: **Sean Russell** (`Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia`)
Public Branding: **Space Dealer · Slop Dealer Research Institute** (`https://slopdealer.com/research/papers/as-001/`)
Status: **LOCAL PREPARATION ONLY (NOT SUBMITTED TO EXOFOP)**

---

## 1. Exact ExoFOP-TESS CTOI Web-Form Fields (Paste-Ready)

| ExoFOP CTOI Form Field | Exact Value | Notes / Basis |
| --- | --- | --- |
| **TIC ID** | `303204165` | Host of known TOI-4647.01 (8.835 d, PC) and TOI-4647.02 (11.070 d, PC) |
| **Proposed CTOI Number** | `TIC 303204165.03` | Inner third transiting candidate (`TOI-4647` inner candidate `c`) |
| **Transit Epoch (BJD_TDB)** | `2459449.854856` | 5-sector refined trapezoid center (vetted discovery `T0 = 2459449.84971`) |
| **Transit Epoch Error (days)** | `0.0045` | Conservative 5-sector uncertainty (`~6.5 min`) |
| **Period (days)** | `3.2930656` | 5-sector refined period (vetted discovery `P = 3.293051 d`, `Delta P = +1.46e-5 d`) |
| **Period Error (days)** | `0.000025` | Conservative 5-sector linear uncertainty across S42-S84 (`~1,150 d` baseline) |
| **Duration (hours)** | `2.717` | 5-sector trapezoid `T14` (`t12/t14 = 0.20`; input discovery box `2.47 h`) |
| **Duration Error (hours)** | `0.35` | Conservative trapezoid duration uncertainty |
| **Depth (ppm)** | `205.5` | 5-sector PDCSAP box depth (trapezoid depth `211.3 ppm`, raw SAP `188.5 ppm`) |
| **Depth Error (ppm)** | `27.1` | Red-noise-adjusted (`beta = 1.357`, `SNR = 7.57`, 29 unmasked transits) |
| **Depth (mmag)** | `0.223` | `1.0857 * 205.5e-3` |
| **Depth Error (mmag)** | `0.029` | `1.0857 * 27.1e-3` |
| **Planet Radius (R_Earth)** | `1.51` | From 5-sector `205.5 +/- 27.1 ppm` & TIC v8.2 `R_* = 0.9680 +/- 0.0470 R_sun` (trapezoid `1.53 R_Earth`) |
| **Planet Radius Error (R_Earth)** | `0.12` | Propagated depth + stellar radius uncertainty (`1.514 +/- 0.124 R_Earth`) |
| **Insolation Flux (S_Earth)** | `543` | Derived from `a = 0.04476 AU` and TIC v8.2 `L_* = 1.088 L_sun` |
| **Equilibrium Temp (K)** | `1343` | Bond albedo `A_B = 0` (`1229 K` for `A_B = 0.3`) |
| **Detection SNR** | `7.57` | Red-noise-adjusted 5-sector box SNR (`10.64` refined white-noise peak) |
| **Sectors Observed** | `42, 43, 57, 70, 84` | 5 SPOC 2-min LC sectors (`S70` blind out-of-sample); 4 TPF sectors (`S42, 57, 70, 84`) |
| **Tag / Group** | `Space Dealer / Slop Dealer Research Institute` | Independent search by Sean Russell (Perth, WA, Australia) |
| **Companion Attachment** | `TIC303204165_CTOI_vetting_report_SpaceDealer_20261206.pdf` | 3-page human-readable vetting report with plots and tables |

---

## 2. Copy-Pasteable ExoFOP CTOI Notes Field (Plain Text, <= 1,500 chars)

```text
Inner super-Earth candidate around TOI-4647 (TIC 303204165; Tmag=9.59, V=10.07, d=116.88 pc, RUWE=1.041, Thin Disk 98.0%), recovered after masking known near-5:4 siblings TOI-4647.01 (8.835 d, PC) and TOI-4647.02 (11.070 d, PC). Detected across 5 TESS SPOC 2-min sectors (S42, S43, S57, blind out-of-sample S70, S84; 29 unmasked transits) with refined P=3.2930656 d, T0=2459449.854856 BJD_TDB, T14=2.72 h, PDCSAP box depth 205.5 +/- 27.1 ppm (red-noise SNR=7.57, R_p=1.51 +/- 0.12 R_Earth; trapezoid 211.3 ppm = 1.53 R_Earth). Raw SAP reproduces the transit (188.5 +/- 28.7 ppm, SNR=6.58, SAP/PDCSAP=0.92). Depths are stationary across sectors (chi2=5.74, dof=4, p=0.219; blind S70=148.3 +/- 61.5 ppm; min LOTO SNR=5.80; odd/even z=1.00; secondary z=-2.34; 4,000-trial null p=0.00025). Joint 4-sector 2D TPF modeling (S42, 57, 70, 84) favors the target over all Gaia DR4 neighbors by +9.45 nats (12,752:1 odds; 0/4 dipoles, max |POS_CORR z|=0.07). Six archival SG3 imaging obs (WIYN NESSI, SOAR, SAI, Shane) find 0 companions. Adaptive tempered-SMC yields FPP_raw=0.2625% (95% UB 0.319%, NFPP=2.7e-9, FPP_mult=0.0105% with 25x boost). Automated vetting passes 7/7 applicable checks (2 N/A: no Gaia epoch or public RV series). The 3-planet system is coplanar (0.15 deg spread), stable over 10^5 orbits for e<=0.04, and fits .01 TTVs. RV mass confirmation remains open (K~1.2-2.3 m/s; ESPRESSO/EXPRES/KPF/MAROON-X). Submitted by Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA).
```

---

## 3. Attached Vetting File & Archival Context

- **Vetting Summary PDF:** `TIC303204165_CTOI_vetting_report_SpaceDealer_20261206.pdf` (3 pages: executive summary & light curve, 4-sector 2D TPF pixel attribution & null tests, archival SG3 imaging, tempered-SMC posteriors, `7/7` applicable + `2` N/A automated checks, 3-planet dynamics/TTVs, and explicit open follow-up limits).
- **Host Star Prior Literature Check (`2026-12-06`):** `Lafarga et al. (2026, MNRAS, RAVEN)` validated `TOI-4647.01` (`8.835 d`) only; zero prior TOI/CTOI records or preprints report the `3.293 d` inner signal.
- **Public Data Provenance:** All 5 SPOC 2-min LC FITS, 4 SPOC TPF FITS, Gaia DR4 astrometry/photometry, and 2 WIYN NESSI contrast curves (`TIC303204165P-sh20220915b.dat`, `r.dat`) are public MAST/Gaia/ExoFOP products, SHA-256 indexed in the accompanying reproducibility bundle.
