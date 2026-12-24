#!/usr/bin/env python3
"""
Build a compact county-level JSON dataset for the U.S. Climate & Flood Risk Atlas.

Source : FEMA National Risk Index (NRI), county table, December 2025 (v1.20)
Input  : data/NRI_Table_Counties.csv   (3,232 counties x 465 columns)
         data/NRI_HazardInfo.csv       (hazard code -> display name)
Output : data/processed/counties.json

Standard library only. Run from anywhere:

    python3 scripts/build_county_dataset.py

Optional flags: --input PATH --hazard-info PATH --output PATH

Output schema
-------------
{
  "metadata": {
    "source": str, "version": str, "generated": ISO-8601 UTC str,
    "countyCount": int,
    "hazards": [{"code": "avln", "name": "Avalanche"}, ...]   # 18 hazards
  },
  "counties": [
    {
      "fips": "36103",            # STCOFIPS, zero-padded to 5 chars
      "county": "Suffolk",
      "state": "New York",
      "stateAbbr": "NY",
      "population": int|null,     # POPULATION (2020)
      "buildingValue": int|null,  # BUILDVALUE, US dollars, rounded to $1
      "area": float|null,         # AREA, square miles, 2 dp
      "overall": {
        "riskScore": float|null,       # RISK_SCORE only, full source precision
                                       #   (national percentile rank; see as_score)
        "riskRating": str|null,        # RISK_RATNG
        "ealTotal": int|null,          # EAL_VALT, US dollars/year, rounded to $1
        "ealBuildings": int|null,      # EAL_VALB, US dollars/year, rounded to $1
        "ealAgriculture": int|null,    # EAL_VALA, US dollars/year, rounded to $1
        "ealPopulationEquiv": int|null,  # EAL_VALPE, US dollars/year, rounded to $1
        "ealPopulationPersons": float|null,  # EAL_VALP, fatality-equivalents/year, 6 dp
        "ealScore": float|null,        # EAL_SCORE, full source precision
        "soviScore": float|null,       # SOVI_SCORE, full source precision
        "soviRating": str|null,        # SOVI_RATNG
        "reslScore": float|null,       # RESL_SCORE, full source precision
        "reslRating": str|null         # RESL_RATNG
      },
      "hazards": {
        "ifld": {"score": float|null,   # IFLD_RISKS, full source precision
                 "rating": str|null,    # IFLD_RISKR
                 "eal": int|null,       # IFLD_EALT, US dollars/year, rounded to $1
                 "ealBuildings": int|null,        # IFLD_EALB, $/year, rounded to $1
                 "ealAgriculture": int|null,      # IFLD_EALA, $/year, rounded to $1
                 "ealPopulationEquiv": int|null,  # IFLD_EALPE, $/year, rounded to $1
                 "ealPopulationPersons": float|null},  # IFLD_EALP, persons/year, 6 dp
        ...                             # all 18 hazard prefixes, lowercase
      }
    }, ...
  ]
}

Missing, blank, non-numeric, or sentinel (-9999) values become JSON null.
Rating strings are passed through verbatim (e.g. "Not Applicable",
"Insufficient Data", "No Rating"); only blank ratings become null.

EAL components are never zero-filled: a blank source value, or a component
FEMA does not model for that hazard (so the source column does not exist,
e.g. drought models agriculture only and several hazards have no agriculture
component), exports as null. The three dollar components
(buildings + agriculture + population equivalence) sum to the EAL total;
ealPopulationPersons is the underlying fatality-equivalents/year behind the
population-equivalence dollars and is not part of that dollar sum.
"""

import argparse
import csv
import json
import sys
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

# The 18 NRI hazards, in the order used across the atlas.
HAZARD_PREFIXES = [
    "AVLN", "CFLD", "CWAV", "DRGT", "ERQK", "HAIL", "HWAV", "HRCN",
    "ISTM", "IFLD", "LNDS", "LTNG", "SWND", "TRND", "TSUN", "VLCN",
    "WFIR", "WNTW",
]

# Fallback display names if NRI_HazardInfo.csv is unavailable.
FALLBACK_HAZARD_NAMES = {
    "AVLN": "Avalanche", "CFLD": "Coastal Flooding", "CWAV": "Cold Wave",
    "DRGT": "Drought", "ERQK": "Earthquake", "HAIL": "Hail",
    "HWAV": "Heat Wave", "HRCN": "Hurricane", "ISTM": "Ice Storm",
    "IFLD": "Inland Flooding", "LNDS": "Landslide", "LTNG": "Lightning",
    "SWND": "Strong Wind", "TRND": "Tornado", "TSUN": "Tsunami",
    "VLCN": "Volcanic Activity", "WFIR": "Wildfire",
    "WNTW": "Winter Weather",
}

SENTINELS = {-9999.0}


def parse_number(raw):
    """Return float(raw), or None for blank / non-numeric / sentinel values."""
    if raw is None:
        return None
    text = str(raw).strip()
    if not text:
        return None
    try:
        value = float(text)
    except ValueError:
        return None
    if value in SENTINELS:
        return None
    return value


def as_int(raw):
    value = parse_number(raw)
    return None if value is None else int(round(value))


def as_rounded(raw, digits=2):
    value = parse_number(raw)
    return None if value is None else round(value, digits)


def as_score(raw):
    """Percentile score at full source precision -- never pre-rounded.

    Scores are displayed at 1 dp with decimal half-up, rounded ONCE
    from the source value (the app's fmtScore; score_str in
    make_charts.py / make_hero_maps.py). Storing an intermediate
    rounding double-rounds: at the old 2 dp, Suffolk tornado raw
    74.745547... was stored as 74.75 and then displayed as 74.8,
    although direct half-up from source is 74.7 (red team round 5,
    R5-2; 2,817 of 57,314 scores displayed 0.1 too high). Even 4 dp
    storage would still double-round 7 values in v1.20, so the full
    source value is stored (the v1.20 CSV carries 15 decimal places).
    The JSON number is the binary float nearest the source text;
    display formatters recover its shortest round-trip decimal and
    apply the single half-up step to that.
    """
    if raw is None:
        return None
    text = str(raw).strip()
    if not text:
        return None
    try:
        value = Decimal(text)
    except InvalidOperation:
        return None
    if value in SENTINELS:
        return None
    return float(value)


def as_text(raw):
    if raw is None:
        return None
    text = str(raw).strip()
    return text or None


def load_hazard_names(path):
    """Read prefix -> display name from NRI_HazardInfo.csv, with fallback."""
    names = dict(FALLBACK_HAZARD_NAMES)
    if path and Path(path).exists():
        with open(path, newline="", encoding="utf-8-sig") as fh:
            for row in csv.DictReader(fh):
                prefix = (row.get("Prefix") or "").strip().upper()
                name = (row.get("Hazard") or "").strip()
                if prefix in names and name:
                    names[prefix] = name
    return names


def build_record(row):
    fips_raw = (row.get("STCOFIPS") or "").strip()
    # STCOFIPS can lose its leading zero (e.g. Alabama "1001"); pad to 5.
    fips = fips_raw.zfill(5) if fips_raw else None
    return {
        "fips": fips,
        "county": as_text(row.get("COUNTY")),
        "state": as_text(row.get("STATE")),
        "stateAbbr": as_text(row.get("STATEABBRV")),
        "population": as_int(row.get("POPULATION")),
        "buildingValue": as_int(row.get("BUILDVALUE")),
        "area": as_rounded(row.get("AREA")),
        "overall": {
            "riskScore": as_score(row.get("RISK_SCORE")),
            "riskRating": as_text(row.get("RISK_RATNG")),
            "ealTotal": as_int(row.get("EAL_VALT")),
            "ealBuildings": as_int(row.get("EAL_VALB")),
            "ealAgriculture": as_int(row.get("EAL_VALA")),
            "ealPopulationEquiv": as_int(row.get("EAL_VALPE")),
            "ealPopulationPersons": as_rounded(row.get("EAL_VALP"), 6),
            "ealScore": as_score(row.get("EAL_SCORE")),
            "soviScore": as_score(row.get("SOVI_SCORE")),
            "soviRating": as_text(row.get("SOVI_RATNG")),
            "reslScore": as_score(row.get("RESL_SCORE")),
            "reslRating": as_text(row.get("RESL_RATNG")),
        },
        "hazards": {
            prefix.lower(): {
                "score": as_score(row.get(f"{prefix}_RISKS")),
                "rating": as_text(row.get(f"{prefix}_RISKR")),
                "eal": as_int(row.get(f"{prefix}_EALT")),
                # row.get() returns None when FEMA does not model this
                # component for the hazard (no such source column) -> null.
                "ealBuildings": as_int(row.get(f"{prefix}_EALB")),
                "ealAgriculture": as_int(row.get(f"{prefix}_EALA")),
                "ealPopulationEquiv": as_int(row.get(f"{prefix}_EALPE")),
                "ealPopulationPersons": as_rounded(row.get(f"{prefix}_EALP"), 6),
            }
            for prefix in HAZARD_PREFIXES
        },
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    parser.add_argument(
        "--input", default=str(PROJECT_ROOT / "data" / "NRI_Table_Counties.csv"))
    parser.add_argument(
        "--hazard-info", default=str(PROJECT_ROOT / "data" / "NRI_HazardInfo.csv"))
    parser.add_argument(
        "--output", default=str(PROJECT_ROOT / "data" / "processed" / "counties.json"))
    args = parser.parse_args(argv)

    hazard_names = load_hazard_names(args.hazard_info)

    with open(args.input, newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        required = {"STCOFIPS", "COUNTY", "STATE", "STATEABBRV", "RISK_SCORE",
                    "EAL_VALT", "EAL_VALB", "EAL_VALA", "EAL_VALPE", "EAL_VALP"}
        missing_cols = required - set(reader.fieldnames or [])
        if missing_cols:
            sys.exit(f"Input is missing required columns: {sorted(missing_cols)}")
        rows = list(reader)

    counties = [build_record(row) for row in rows]

    fips_list = [c["fips"] for c in counties]
    duplicates = sorted({f for f in fips_list if fips_list.count(f) > 1})
    if duplicates:
        sys.exit(f"Duplicate STCOFIPS values found, aborting: {duplicates}")
    if any(f is None or len(f) != 5 for f in fips_list):
        sys.exit("Found a missing or malformed STCOFIPS value, aborting.")

    versions = sorted({(row.get("NRI_VER") or "").strip() for row in rows} - {""})
    version = "1.20"
    if versions:
        version = f"1.20 ({'; '.join(versions)})"

    payload = {
        "metadata": {
            "source": "FEMA National Risk Index, county table "
                      "(data/NRI_Table_Counties.csv)",
            "version": version,
            "generated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "countyCount": len(counties),
            "hazards": [
                {"code": prefix.lower(), "name": hazard_names[prefix]}
                for prefix in HAZARD_PREFIXES
            ],
        },
        "counties": counties,
    }

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, ensure_ascii=False, separators=(",", ":"))
        fh.write("\n")

    size_kb = output_path.stat().st_size / 1024
    print(f"Wrote {len(counties):,} counties x {len(HAZARD_PREFIXES)} hazards "
          f"to {output_path} ({size_kb:,.1f} KiB)")
    suffolk = next((c for c in counties if c["fips"] == "36103"), None)
    if suffolk:
        overall = suffolk["overall"]
        components = (overall["ealBuildings"] + overall["ealAgriculture"]
                      + overall["ealPopulationEquiv"])
        print("Spot-check Suffolk County, NY (36103): "
              f"riskScore={overall['riskScore']}, "
              f"ealTotal=${overall['ealTotal']:,}, "
              f"ealBuildings=${overall['ealBuildings']:,}, "
              f"ealAgriculture=${overall['ealAgriculture']:,}, "
              f"ealPopulationEquiv=${overall['ealPopulationEquiv']:,}, "
              f"ealPopulationPersons={overall['ealPopulationPersons']}, "
              f"componentsSum=${components:,}, "
              f"ifld.eal=${suffolk['hazards']['ifld']['eal']:,}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
