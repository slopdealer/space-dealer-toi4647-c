# TOI-4647 (TIC 303204165) Inner Super-Earth Candidate c: Public Vetting & Reproducibility Archive

**Brand:** Space Dealer · Slop Dealer Research Institute  
**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)  
**Paper ID:** `AS-001` (`https://slopdealer.com/research/papers/as-001/`)  
**Programme Hub:** `https://slopdealer.com/research/programs/astronomy/`  
**Version:** `1.0.0` (2026-12-06)

---

## Overview

This lightweight reproducibility archive accompanies the announcement and statistical validation of a previously uncatalogued inner super-Earth transit candidate orbiting the bright solar-type thin-disk star **TOI-4647** (`TIC 303204165`, `Gaia DR4 2755335049255477504`, `Tmag = 9.591`, `V = 10.067`, `d = 116.88 pc`), discovered after masking the two known near-5:4 resonant sub-Neptune candidates `TOI-4647.01` (`8.835 d`, `PC`) and `TOI-4647.02` (`11.070 d`, `PC`).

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

Raw TESS FITS binaries are NOT mirrored here to keep this archive lightweight (`< 5 MB`); all 9 public MAST SPOC FITS files and 2 public ExoFOP WIYN NESSI contrast files are indexed by exact filename and SHA-256 hash in `tess_and_exofop_input_manifest.json`.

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

If you use this archive or follow up `TOI-4647`, please cite `CITATION.cff` (Sean Russell, 2026, Space Dealer, Slop Dealer Research Institute).
