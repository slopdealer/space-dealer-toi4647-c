# TOI-4647: a 3.293-day, 1.51 Earth-radius inner transit candidate found by masking two known TESS planet candidates (AS-001)

> **Wording revised 9 December 2026.** The title and summary now state what was measured and credit earlier work. Earlier archived versions keep the title they were published under.

[![Zenodo DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24887360-blue?style=flat-square)](https://zenodo.org/records/24887360)
[![Concept DOI](https://img.shields.io/badge/Concept%20DOI-10.5281%2Fzenodo.24887359-0f4c81?style=flat-square)](https://doi.org/10.5281/zenodo.24887359)
[![Paper](https://img.shields.io/badge/Paper-AS--001%20on%20slopdealer.com-111827?style=flat-square)](https://slopdealer.com/research/papers/as-001/)
[![Program](https://img.shields.io/badge/Program-Space%20Dealer%20Astronomy-0f4c81?style=flat-square)](https://slopdealer.com/research/programs/astronomy/)
[![License: MIT](https://img.shields.io/badge/License-MIT-16a34a?style=flat-square)](LICENSE)

**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)  
**Paper ID:** `AS-001` | **Permanent Archive:** `10.5281/zenodo.24887360` | **Version:** `1.0.0` (2026-12-06)

---

## What We Found & Why It Matters

Orbiting **TOI-4647** (`TIC 303204165`, `Gaia DR4 2755335049255477504`) - a bright, quiet solar-type star (`V = 10.07`, `381` light-years away) already known to host two sub-Neptune candidates near a `5:4` orbital resonance (`8.835 d` and `11.070 d`) - we found a **3.293-day inner transit candidate not reported in ExoFOP or the NASA Exoplanet Archive as of 2026-12-06** hiding inside 5 sectors of NASA TESS 2-minute photometry.

- **A rocky-to-transitional inner world:** `TOI-4647 c` has a radius of **`1.51 +/- 0.12 R_Earth`** and orbits every **`3.2930656 days`** (`205.5 +/- 27.1 ppm` depth, `SNR = 7.57`), sitting right inside the exoplanet radius valley.
- **Independent multi-modal vetting passed:** The transit survives raw `SAP` flux verification (`188.5 ppm`, `SNR = 6.58`), a consistent but individually weak depth in held-out Sector `S70` (`SNR = 2.41`, 5-sector stationarity `p = 0.219`), **`12,752:1` 2D pixel localization** on the host star across 4 TPF sectors (`0/4` pointing dipoles), and **6 archival high-resolution imaging observations** (WIYN NESSI, SOAR, SAI, Shane; zero companions detected).
- **False-positive probability 0.26% over astrophysical scenarios (search false-alarm rate not included):** Integrating the WIYN NESSI 562/832 nm contrast curves directly into our Bayesian false-positive model yields **`FPP_raw = 0.2625%`** (`95%` upper bound `0.3190%`; `FPP_mult = 0.0105%` with a conservative 3-planet prior).
- **Prime radial-velocity target:** Because TOI-4647 is bright (`V = 10.07`) and quiet, `TOI-4647 c` produces a predicted RV semi-amplitude of `K ~ 1.17-1.67 m/s` (up to `2.25 m/s` at the upper radius bound), well within reach of `ESPRESSO`, `EXPRES`, `MAROON-X`, or `NEID` to measure its mass and test compact resonant-chain formation.

![TOI-4647 c Multi-Sector TESS Validation Summary](fig1_toi4647_validation.png)
*Figure 1: Multi-sector TESS phase-folded transit of `TOI-4647 c` (`P = 3.2930656 d`), sector-by-sector depth consistency including blind Sector `S70`, 4-sector 2D TPF pixel localization (`+9.45 nats`, `12,752:1` on target), and high-resolution imaging contrast constraints.*

---

## Verified Discovery & Vetting Summary

| Quantity | Verified Value | Notes |
| --- | --- | --- |
| Proposed CTOI Designation | `TIC 303204165.03` (`TOI-4647` inner candidate `c`) | Uncatalogued as of 2026-12-06 |
| Refined Orbital Period `P` | `3.2930656 d` | Vetted discovery `3.293051 d` across 5 SPOC sectors |
| Refined Mid-Transit `T0` | `2459449.854856 BJD_TDB` | Vetted discovery `2459449.84971 BJD_TDB` |
| Transit Depth (5-sector PDCSAP box) | `205.5 +/- 27.1 ppm` (`SNR = 7.57`) | Trapezoid `211.3 ppm`, `T14 = 2.717 h` |
| Reconciled Planet Radius `R_p` | `1.51 +/- 0.12 R_Earth` | Trapezoid `1.53 R_Earth`; TIC v8.2 `R_* = 0.968 +/- 0.047 R_sun` |
| Raw SAP Flux Parity | `188.5 +/- 28.7 ppm` (`SNR = 6.58`) | `SAP / PDCSAP = 0.917` (`mean CROWDSAP = 0.9972`) |
| Blind Out-of-Sample Sector `S70` | `148.3 +/- 61.5 ppm` (`SNR = 2.41`, `6` transits) | 5-sector stationarity `chi2 = 5.74` (`p = 0.219`), `min LOTO SNR = 5.80` |
| 4-Sector 2D TPF Pixel Odds | `+9.45 nats` (`12,752:1` target host 0) | `0/4` pointing dipoles, `max |POS_CORR z| = 0.0705` |
| Archival High-Res SG3 Imaging | `6` observations, `0` companions detected | WIYN NESSI 562/832 nm curves integrated in SMC; SOAR, SAI, Shane |
| Bayesian Validation (`FPP_raw`) | `0.2625%` (`95%` MC upper bound `0.3190%`) | Prior sensitivity (`0.5x-2.0x`): `[0.066%, 1.041%]`, `NFPP = 2.72e-9` |
| Multiplicity-Boosted (`FPP_mult`) | `0.0105%` (`25x` conservative 3-planet prior) | Outer `.01`/`.02` remain `PC`; lead with raw `FPP_raw = 0.26%` |
| Automated Quality Checks | **`7/7` applicable checks PASS (`2` N/A)** | N/A: Gaia epoch timing (no released epoch series), RV dedup (no public RVs) |
| 3-Planet Stability & TTVs | Stable `10^5` orbits for `e <= 0.04`; coplanar `0.15 deg` spread | Outer 5:4 pair fits `.01` TTVs (`chi2: 38.1 -> 0.26`); inner perturbation `0.26 min` |
| Radial-Velocity Mass Status | **OPEN** (statistically validated candidate) | Predicted `K = 1.17-1.67 m/s` (`1.51 R_E`) or `1.35-2.25 m/s` (`1.65 R_E` upper bound) |

---

## Archive Contents

Raw TESS FITS binaries are not mirrored here to keep this archive lightweight (`< 5 MB`); all 9 public MAST SPOC FITS files and 2 public ExoFOP WIYN NESSI contrast files are indexed by exact filename and SHA-256 hash in `tess_and_exofop_input_manifest.json`.

- `canonical_toi4647_numbers.json`: Single source of truth for all reconciled stellar, photometric, pixel, SMC, dynamical, kinematic, and novelty numbers.
- `toi4647_cand_c_vetting_dossier_scrubbed.json`: Full structured multi-modal vetting dossier (path-scrubbed).
- `tess_and_exofop_input_manifest.json`: Exact SHA-256 manifest of the 5 SPOC 2-minute light-curve FITS (`S42, S43, S57, S70, S84`), 4 SPOC TPF FITS (`S42, S57, S70, S84`), 2 WIYN NESSI contrast `.dat` files, and ExoFOP-TESS JSON snapshot.
- `verify_toi4647_bundle.py`: Zero-dependency Python 3 verification script reproducing all derived physical metrics, stationarity statistics, 4-sector pixel odds, SMC bounds, and bundle integrity checks.
- `fig1_toi4647_validation.png` and `fig1_toi4647_validation.pdf`: 300-DPI white-background validation summary figure (RNAAS format).
- `TIC303204165_CTOI_vetting_report_SpaceDealer_20261206.pdf`: 3-page human-readable ExoFOP-TESS CTOI vetting summary report.
- `exofop_ctoi_form_ready.md`: Structured ExoFOP-TESS CTOI parameter sheet and plain-text notes.
- `.zenodo.json`, `CITATION.cff`, `LICENSE`: Zenodo GitHub-integration metadata, citation file, and MIT license.

---

## Quick Verification

Requires only standard-library Python 3.9+ (pure CPU, no external downloads):

```bash
python verify_toi4647_bundle.py
```

Expected final line:

```text
OVERALL_PASS: True | Errors: 0
```

---

## Explicit Limits and Citation

1. **Radial-velocity mass confirmation remains open.** Candidate `c` is statistically validated from TESS photometry, 2D pixel modeling, Gaia DR4 astrometry, and archival high-resolution imaging, but has no published high-precision RV mass measurement yet.
2. **Automated check accounting:** `7/7` applicable automated checks pass; `2` checks are not applicable (`N/A`) because neither Gaia epoch astrometry/photometry nor a public RV time series exists for `TIC 303204165`.
3. **Prior literature:** `Lafarga et al. (2026, MNRAS, RAVEN)` validated `TOI-4647.01` (`8.835 d`) only. No prior catalog record or publication reports the `3.293 d` inner candidate as of `2026-12-06`.

If you use this archive or follow up `TOI-4647`, please cite `CITATION.cff` (Sean Russell, 2026, Space Dealer, Slop Dealer Research Institute, DOI `10.5281/zenodo.24887360`).

## Acknowledgements

This work uses public data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC); the NASA TESS mission, with data from the Mikulski Archive for Space Telescopes (MAST); the Exoplanet Follow-up Observing Program (ExoFOP), operated by the NASA Exoplanet Science Institute. Earlier designations and papers for individual objects are credited in the tables and notes above.
