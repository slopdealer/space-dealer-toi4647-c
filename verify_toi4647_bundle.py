"""Standalone zero-dependency verification script for the TOI-4647 candidate c bundle.

Run from inside the unpacked archive or repository root:
    python verify_toi4647_bundle.py

Pure CPU, Python standard library only. Checks bundle integrity, independently
recomputes key physical and statistical quantities from canonical JSONs, and
verifies zero leakage of private paths or internal workflow strings.
"""
from __future__ import annotations

import hashlib
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RSUN_OVER_REARTH = 109.07637070600963

REQUIRED_FILES = [
    "README.md",
    "LICENSE",
    "CITATION.cff",
    ".zenodo.json",
    "canonical_toi4647_numbers.json",
    "toi4647_cand_c_vetting_dossier_scrubbed.json",
    "tess_and_exofop_input_manifest.json",
    "fig1_toi4647_validation.png",
    "fig1_toi4647_validation.pdf",
    "TIC303204165_CTOI_vetting_report_SpaceDealer_20261206.pdf",
    "exofop_ctoi_form_ready.md",
]

FORBIDDEN_PATTERNS = [
    r"[A-Za-z]:[/\\](?:Users|Projects)",
    r"/(?:home|Users|opt)/[A-Za-z0-9_.-]+",
]


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    errors: list[str] = []
    checks_passed = 0

    def check(cond: bool, msg: str) -> None:
        nonlocal checks_passed
        if cond:
            checks_passed += 1
            print(f"[PASS] {msg}")
        else:
            errors.append(msg)
            print(f"[FAIL] {msg}")

    # 1. File existence & lightweight size budget (< 5 MB total)
    total_bytes = 0
    for rel in REQUIRED_FILES:
        p = ROOT / rel
        ok = p.exists() and p.stat().st_size > 0
        if ok:
            total_bytes += p.stat().st_size
            print(f"  file: {rel} ({p.stat().st_size} B, sha256={sha256_file(p)[:16]})")
        check(ok, f"Required file present and non-empty: {rel}")
    check(total_bytes < 5 * 1024 * 1024, f"Bundle total size < 5 MB ({total_bytes / 1e6:.2f} MB)")

    canon = json.loads((ROOT / "canonical_toi4647_numbers.json").read_text(encoding="utf-8"))
    dossier = json.loads(
        (ROOT / "toi4647_cand_c_vetting_dossier_scrubbed.json").read_text(encoding="utf-8")
    )
    manifest = json.loads(
        (ROOT / "tess_and_exofop_input_manifest.json").read_text(encoding="utf-8")
    )

    # 2. Reconciled planet radius recomputation
    r_star = float(canon["host_star"]["tic_v82"]["radius_rsun"])
    r_star_err = float(canon["host_star"]["tic_v82"]["radius_err_rsun"])
    depth_ppm = float(dossier["lightcurve"]["box"]["depth_ppm"])
    depth_err = float(dossier["lightcurve"]["box"]["err_ppm"])
    rp_calc = math.sqrt(depth_ppm * 1e-6) * r_star * RSUN_OVER_REARTH
    rp_err_calc = rp_calc * math.sqrt((0.5 * depth_err / depth_ppm) ** 2 + (r_star_err / r_star) ** 2)
    check(
        abs(rp_calc - 1.5138) < 0.002 and abs(rp_err_calc - 0.1241) < 0.003,
        f"Recomputed 5-sector box radius Rp = {rp_calc:.4f} +/- {rp_err_calc:.4f} R_Earth matches canonical 1.51 +/- 0.12 R_Earth",
    )

    # 3. 5-sector stationarity & blind S70 check
    ps = dossier["lightcurve"]["per_sector"]
    ws = [1.0 / (float(r["err_ppm"]) ** 2) for r in ps]
    wmean = sum(w * float(r["depth_ppm"]) for w, r in zip(ws, ps)) / sum(ws)
    chi2 = sum(w * ((float(r["depth_ppm"]) - wmean) ** 2) for w, r in zip(ws, ps))
    s70 = next(r for r in ps if int(r["sector"]) == 70)
    check(
        len(ps) == 5 and abs(wmean - 208.10) < 0.1 and abs(chi2 - 5.74) < 0.05 and float(s70["snr"]) > 2.3,
        f"5-sector stationarity recomputed exact: wmean={wmean:.2f} ppm, chi2={chi2:.2f}, blind S70 SNR={s70['snr']:.2f}",
    )

    # 4. 4-sector 2D TPF pixel odds recomputation
    summed = dossier["pixel_summary"]["summed_host_dlogL"]
    margin = float(summed[0]) - max(float(x) for x in summed[1:])
    odds = math.exp(margin)
    check(
        abs(margin - 9.4535) < 0.002 and abs(odds - 12752.0) < 5.0,
        f"4-sector TPF target margin +{margin:.4f} nats -> {odds:.0f}:1 odds verified",
    )

    # 5. Bayesian SMC validation bounds & honest 7/7 + 2 N/A automated checks
    smc = dossier["smc"]
    check(
        abs(float(smc["FPP_raw"]) - 0.0026247896) < 1e-6
        and abs(float(smc["FPP_multiplicity_boosted"]) - 0.0001052809) < 1e-6
        and float(smc["NFPP_raw"]) < 1e-8,
        f"Tempered-SMC FPP_raw={100*smc['FPP_raw']:.4f}%, FPP_mult={100*smc['FPP_multiplicity_boosted']:.4f}%, NFPP={smc['NFPP_raw']:.2e} verified",
    )
    ag = canon["bayesian_validation_smc"]["automated_quality_checks"]
    check(
        ag["applicable_passed"] == 7 and ag["applicable_total"] == 7 and ag["not_applicable_count"] == 2,
        "Honest check count verified: 7/7 applicable automated checks PASS, 2 N/A",
    )

    # 6. Public MAST & ExoFOP SHA-256 manifest completeness
    check(
        len(manifest["tess_spoc_lightcurves"]) == 5
        and len(manifest["tess_spoc_tpfs"]) == 4
        and len(manifest["wiyn_nessi_contrast_curves"]) == 2
        and len(manifest["exofop_snapshot"]["sha256"]) == 64,
        "Public input manifest has 5 SPOC LC + 4 SPOC TPF + 2 WIYN + 1 ExoFOP SHA-256 entries",
    )

    # 7. Generic path & hygiene scan across EVERY text file in bundle (including this script)
    text_exts = {".json", ".md", ".cff", ".py", ".txt"}
    leak_hits = []
    for p in sorted([q for q in ROOT.rglob("*") if ".git" not in q.parts]):
        if not p.is_file():
            continue
        if p.suffix.lower() in text_exts or p.name in ("LICENSE", ".zenodo.json"):
            content = p.read_text(encoding="utf-8", errors="ignore")
            for pat in FORBIDDEN_PATTERNS:
                if re.search(pat, content):
                    leak_hits.append(f"{p.name}:{pat}")
    check(len(leak_hits) == 0, f"Public path hygiene scan (hits={leak_hits})")

    print(f"Checks passed: {checks_passed} | Errors: {len(errors)}")
    print(f"OVERALL_PASS: {len(errors) == 0} | Errors: {len(errors)}")
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
