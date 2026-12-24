#!/usr/bin/env python3
"""
QA suite for the U.S. Climate & Flood Risk Atlas.

Stdlib only. Validates the raw FEMA NRI county CSV and cross-validates
the processed artifacts (data/processed/counties.json,
maps/counties-10m.json, app/index.html) against it. All three artifacts
now exist and are required deliverables, so a missing one FAILS loudly
instead of skipping (round-2 tightening; see tests/qa_report_round2.md).

Exact-value policy (red-team #15): Suffolk assertions pin the exact CSV
values, not wide ranges, so a real data regression cannot slip through.
Processed JSON must retain scores at >= 4 decimal places (round 5,
R5-2: 2-dp storage double-rounds on display) and money to whole
dollars, so cross-validation tolerances are half a rounding unit
(0.00005 / $0.50) plus a small epsilon -- nothing wider.

Round 3 (red-team round-2 acceptance #2/#3/#5): `riskPercentile`
(RISK_SPCTL) must be gone from counties.json, the app, and scripts --
overall.riskScore (RISK_SCORE) is the only overall percentile. EAL
component fields (ealBuildings / ealAgriculture / ealPopulationEquiv /
ealPopulationPersons, overall and per hazard) must exist, cross-validate
against the CSV, sum to the EAL total, and be null -- never 0 -- where
the source cell is blank or the component is not modeled for that
hazard. Geometry patch, grep guards, and analysis-JSON headline
cross-checks are covered at the end of this file. These tests are coded
to the round-3 schema: if the rebuild has not landed, they FAIL loudly
rather than being weakened (see tests/qa_report_round3.md).

Round 4 (red-team round-3 N3-8 + acceptance conditions 1/3/5/6): the
grep guards now cover analysis/*.py as well as scripts/*.py, using AST /
tokenize analysis so quarantine *documentation* (prose sentences in
docstrings, comments, and metadata strings saying RISK_SPCTL is never
read, or "no fillna(0)") does not false-positive, while an actual code
read (df["RISK_SPCTL"], df.RISK_SPCTL, a bare column-name string) or an
actual .fillna(0) call still fails; a literal fillna(0) in pipeline
source is additionally allowed only inside an explicit policy/quarantine
statement on the same line. Added guards: exact FEMA attribution in
every chart-generating script (discovered by savefig) AND verbatim in
README.md, docs/methodology.md, and every content draft; placeholder
absence in content/*.md publishable text (checklist/
build-notes sections and "- [ ]" checklist lines excluded) plus an
absolute ban on "[slot:" anywhere under content/. See
tests/qa_report_round4.md.

Round-4 correction (review/methodology_round4.md sections 0-1; binding):
the combined-flood estimand is EAL over ALL 3,232 records. The 88
territory counties DO have published inland/coastal flood EAL (coastal
EAL published for 588 records); they lack SOVI/RESL/RISK_SCORE only.
Suffolk combined flood is therefore "#33 of 3,232" (national combined
flood $66.3B/yr = 43.1% of all-record EAL), required in README,
sensitivity findings, the Suffolk case study, and every content draft,
with denominator 3,232 pinned in analysis/sensitivity.json and
analysis/suffolk.json and the rank recomputed over all 3,232 records.
"#33 of 3,144" (scored universe) is allowed ONLY as a clearly labelled
robustness check: banned outright in content drafts, and elsewhere
allowed only under a robustness heading or with an explicit
robustness/scored-universe-check label next to it. The false rationale
(territory coastal-flood EAL/component "unknown", flood total as a
"lower bound" / "at least $66.3B") is banned on README, content/,
analysis/*.md, and docs/; review/ and tests/ history are excluded
because they legitimately quote the rejected forms.

Round 5 (red-team R5-2, double rounding): counties.json stored scores
at 2 dp, so half-up display rounding to 1 dp rounded an already-rounded
value -- 2,817 of 57,314 displayed scores sat one tenth above direct
half-up rounding from the CSV (Suffolk tornado 74.7455... -> stored
74.75 -> displayed 74.8, vs 74.7 direct). TestRound5NoDoubleRounding
asserts, for every score field and county, that stored values retain
>= 4-dp precision AND that half-up display rounding of the stored
value equals half-up rounding of the raw CSV value. Note exactly-4-dp
storage still fails the second assertion for 7 values in this dataset
(raw just below an x.x5 boundary, e.g. 84.649967... -> 84.6500 -> 84.7
vs 84.6 direct), so in practice >= 5 dp / full precision is required;
the display-equality assertion, not the dp count, is the acceptance
test. Suffolk tornado 74.7 and RESL 94.1 are pinned. See
tests/qa_report_round5.md.

Run from the project root or anywhere:
    python3 -m unittest tests.test_atlas -v
    python3 tests/test_atlas.py -v
"""
import ast
import csv
import io
import json
import re
import tokenize
import unittest
from collections import Counter
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
COUNTIES_CSV = PROJECT_ROOT / "data" / "NRI_Table_Counties.csv"
HAZARD_CSV = PROJECT_ROOT / "data" / "NRI_HazardInfo.csv"
COUNTIES_JSON = PROJECT_ROOT / "data" / "processed" / "counties.json"
TOPO_JSON = PROJECT_ROOT / "maps" / "counties-10m.json"
APP_HTML = PROJECT_ROOT / "app" / "index.html"
MISSING_GEOJSON = PROJECT_ROOT / "maps" / "missing_counties.geojson"
GEOMETRY_NOTES = PROJECT_ROOT / "maps" / "geometry_notes.md"
SCRIPTS_DIR = PROJECT_ROOT / "scripts"
ANALYSIS_DIR = PROJECT_ROOT / "analysis"

EXPECTED_ROWS = 3232
EXPECTED_HAZARDS = 18
EXPECTED_SCORED = 3144          # 3,232 - 88 Insufficient Data
EXPECTED_INSUFFICIENT = 88
SUFFOLK_FIPS = "36103"

# Suffolk County, NY (36103) -- exact values from NRI v1.20 CSV.
SUFFOLK_RISK_SCORE = 97.328244274809165
SUFFOLK_RISK_RATING = "Relatively High"
SUFFOLK_IFLD_EALT = 193341418.62192827     # rounds to $193,341,419
SUFFOLK_EAL_VALT = 320508679.0706194       # rounds to $320,508,679
SUFFOLK_RISK_RANK = 85      # of 3,144 scored counties, by RISK_SCORE desc
SUFFOLK_IFLD_EAL_RANK = 40  # by IFLD_EALT desc

# Known geometry<->data join gaps (2017-vintage TopoJSON vs NRI v1.20
# county definitions; see tests/qa_report.md). These lists are pinned
# EXACTLY: any change -- a fix, or a new breakage -- must fail loudly
# and force a conscious update here, never pass silently.
KNOWN_UNMAPPED_CSV_FIPS = {
    "02063",  # Chugach, AK
    "02066",  # Copper River, AK
    "09110",  # Capitol Planning Region, CT
    "09120",  # Greater Bridgeport Planning Region, CT
    "09130",  # Lower Connecticut River Valley Planning Region, CT
    "09140",  # Naugatuck Valley Planning Region, CT
    "09150",  # Northeastern Connecticut Planning Region, CT
    "09160",  # Northwest Hills Planning Region, CT
    "09170",  # South Central Connecticut Planning Region, CT
    "09180",  # Southeastern Connecticut Planning Region, CT
    "09190",  # Western Connecticut Planning Region, CT
}
KNOWN_ORPHAN_GEOMETRY_FIPS = {
    "02261",  # Valdez-Cordova, AK (split into 02063 + 02066)
    "09001",  # Fairfield, CT (legacy county)
    "09003",  # Hartford, CT
    "09005",  # Litchfield, CT
    "09007",  # Middlesex, CT
    "09009",  # New Haven, CT
    "09011",  # New London, CT
    "09013",  # Tolland, CT
    "09015",  # Windham, CT
    "69085",  # (no NRI county row)
}
EXPECTED_GEOMETRIES = 3231
EXPECTED_MATCHED = EXPECTED_ROWS - len(KNOWN_UNMAPPED_CSV_FIPS)  # 3,221

# Rounding tolerances for processed JSON (scores >= 4dp since round 5
# R5-2 -- half a 4-dp unit; money whole $). Tightened from the old
# 2-dp tolerance (0.005), which let double rounding through.
SCORE_TOL = 0.00005 + 1e-9
MONEY_TOL = 0.5 + 1e-6
PERSONS_TOL = 0.5e-6 + 1e-9   # ealPopulationPersons exported at 6 dp

# Round-3 EAL component schema: JSON field -> (overall CSV col, hazard
# CSV suffix). A hazard component FEMA does not model has NO source
# column at all (e.g. no CFLD_EALA, drought has only DRGT_EALA); the
# exported value must then be null, never 0.
COMPONENT_FIELDS = {
    "ealBuildings": ("EAL_VALB", "EALB"),
    "ealAgriculture": ("EAL_VALA", "EALA"),
    "ealPopulationEquiv": ("EAL_VALPE", "EALPE"),
    "ealPopulationPersons": ("EAL_VALP", "EALP"),
}
DOLLAR_COMPONENTS = ("ealBuildings", "ealAgriculture", "ealPopulationEquiv")
# Raw CSV component sums are not perfectly exact: max |total - sum| over
# all counties/hazards is ~$10.06 (TRND, FIPS 48085). JSON rounding adds
# at most $2 (3 components + total, each +/-$0.50). The per-county test
# therefore allows the county's own raw residual + $2, capped globally:
COMPONENT_SUM_CAP = 15.0
COMPONENT_ROUNDING_SLACK = 2.0

# Suffolk exact EAL components (CSV, NRI v1.20).
SUFFOLK_EAL_VALB = 277471031.84660614
SUFFOLK_EAL_VALA = 2738687.8035810236
SUFFOLK_EAL_VALPE = 40298959.06470162
SUFFOLK_EAL_VALP = 2.941529848386295
SUFFOLK_IFLD_EALB = 191609716.5408006
SUFFOLK_IFLD_EALA = 26364.150888306023
SUFFOLK_IFLD_EALPE = 1705337.930239864
SUFFOLK_IFLD_EALP = 0.124477221185391
SUFFOLK_CFLD_EALT = 25320023.42742216
SUFFOLK_CFLD_EALB = 24737192.299914848
SUFFOLK_CFLD_EALPE = 582830.9470520798
SUFFOLK_CFLD_EALP = 0.042542393867918
SUFFOLK_HWAV_EALT = 6734394.465224433
SUFFOLK_HWAV_EALB = 9.036446825262402
SUFFOLK_HWAV_EALA = 19955.225832331005
SUFFOLK_HWAV_EALPE = 6714430.202945237
SUFFOLK_HWAV_EALP = 0.490104394375554

# Base geometries superseded by the missing-counties patch (must be
# dropped when the patch is drawn; documented in maps/geometry_notes.md
# and in the patch file's own metadata).
SUPERSEDED_GEOMETRY_FIPS = {
    "09001", "09003", "09005", "09007", "09009", "09011", "09013",
    "09015",  # historic CT counties
    "02261",  # Valdez-Cordova, AK (split into 02063 + 02066)
}

REQUIRED_OVERALL_COLUMNS = [
    "STCOFIPS", "STATE", "STATEABBRV", "COUNTY", "POPULATION",
    "RISK_VALUE", "RISK_SCORE", "RISK_RATNG", "RISK_SPCTL",
    "EAL_SCORE", "EAL_RATNG", "EAL_SPCTL",
    "EAL_VALT", "EAL_VALB", "EAL_VALP", "EAL_VALA",
    "SOVI_SCORE", "SOVI_RATNG", "SOVI_SPCTL",
    "RESL_SCORE", "RESL_RATNG", "RESL_SPCTL",
    "NRI_VER",
]

# Percentile/score columns that must lie in [0, 100] when populated.
OVERALL_PERCENTILE_COLUMNS = [
    "RISK_SCORE", "RISK_SPCTL", "EAL_SCORE", "EAL_SPCTL",
    "SOVI_SCORE", "SOVI_SPCTL", "RESL_SCORE", "RESL_SPCTL",
    "ALR_NPCTL", "ALR_VRA_NPCTL",
]


def load_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        return reader.fieldnames or [], list(reader)


def to_float(value):
    """Return float(value) or None for blank/unparseable cells."""
    if value is None:
        return None
    if isinstance(value, (int, float)):
        return float(value)
    text = str(value).strip().replace(",", "").replace("$", "")
    if text in ("", "-", "NA", "N/A", "null", "None"):
        return None
    try:
        return float(text)
    except ValueError:
        return None


class RawDataBase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.columns, cls.rows = load_csv(COUNTIES_CSV)
        cls.hazard_columns, cls.hazard_rows = load_csv(HAZARD_CSV)
        cls.by_fips = {r["STCOFIPS"]: r for r in cls.rows}
        cls.hazard_prefixes = [r["Prefix"] for r in cls.hazard_rows]


class TestRawCounties(RawDataBase):
    def test_row_count(self):
        self.assertEqual(len(self.rows), EXPECTED_ROWS,
                         f"expected {EXPECTED_ROWS} county rows, got {len(self.rows)}")

    def test_required_overall_columns_present(self):
        missing = [c for c in REQUIRED_OVERALL_COLUMNS if c not in self.columns]
        self.assertEqual(missing, [], f"missing required columns: {missing}")

    def test_stcofips_unique_and_five_digit(self):
        fips = [r["STCOFIPS"] for r in self.rows]
        bad = [f for f in fips if not re.fullmatch(r"\d{5}", f or "")]
        self.assertEqual(bad[:10], [], f"STCOFIPS not 5-digit: {bad[:10]}")
        dupes = [f for f, n in Counter(fips).items() if n > 1]
        self.assertEqual(dupes, [], f"duplicate STCOFIPS: {dupes}")

    def test_no_negative_total_eal(self):
        negatives, blanks = [], 0
        for r in self.rows:
            val = to_float(r["EAL_VALT"])
            if val is None:
                blanks += 1
            elif val < 0:
                negatives.append((r["STCOFIPS"], val))
        self.assertEqual(negatives[:10], [], f"negative EAL_VALT: {negatives[:10]}")
        self.assertEqual(blanks, 0, f"{blanks} counties missing EAL_VALT")

    def test_risk_percentiles_within_0_100(self):
        cols = list(OVERALL_PERCENTILE_COLUMNS)
        for prefix in self.hazard_prefixes:
            cols += [f"{prefix}_RISKS", f"{prefix}_EALS", f"{prefix}_ALR_NPCTL"]
        checked = 0
        for col in cols:
            if col not in self.columns:
                continue
            for r in self.rows:
                val = to_float(r[col])
                if val is None:
                    continue  # e.g. Not Applicable / Insufficient Data hazards
                checked += 1
                self.assertGreaterEqual(val, 0.0, f"{col} < 0 for {r['STCOFIPS']}: {val}")
                self.assertLessEqual(val, 100.0, f"{col} > 100 for {r['STCOFIPS']}: {val}")
        self.assertGreater(checked, 0)
        print(f"\n[qa] percentile/score cells range-checked: {checked:,}")

    def test_scored_vs_insufficient_counts(self):
        scored = [r for r in self.rows if to_float(r["RISK_SCORE"]) is not None]
        insufficient = [r for r in self.rows if r["RISK_RATNG"] == "Insufficient Data"]
        self.assertEqual(len(scored), EXPECTED_SCORED)
        self.assertEqual(len(insufficient), EXPECTED_INSUFFICIENT)
        # Every Insufficient Data county must have a blank score (not 0),
        # and vice versa: blank score <=> Insufficient Data rating.
        for r in insufficient:
            self.assertIsNone(to_float(r["RISK_SCORE"]),
                              f"{r['STCOFIPS']} Insufficient Data but has RISK_SCORE")
        blank = [r for r in self.rows if to_float(r["RISK_SCORE"]) is None]
        self.assertEqual({r["STCOFIPS"] for r in blank},
                         {r["STCOFIPS"] for r in insufficient})

    def test_suffolk_county_case_study_exact(self):
        """Exact pinned values (red-team #15) -- no wide ranges."""
        self.assertIn(SUFFOLK_FIPS, self.by_fips, "Suffolk County 36103 missing")
        s = self.by_fips[SUFFOLK_FIPS]
        self.assertEqual(s["COUNTY"], "Suffolk")
        self.assertEqual(s["STATEABBRV"], "NY")
        self.assertEqual(int(s["POPULATION"]), 1524969)

        risk_score = to_float(s["RISK_SCORE"])
        ifld_ealt = to_float(s["IFLD_EALT"])
        eal_valt = to_float(s["EAL_VALT"])
        self.assertAlmostEqual(risk_score, SUFFOLK_RISK_SCORE, delta=1e-9)
        self.assertEqual(round(risk_score, 1), 97.3)
        self.assertEqual(s["RISK_RATNG"], SUFFOLK_RISK_RATING)
        self.assertAlmostEqual(ifld_ealt, SUFFOLK_IFLD_EALT, delta=0.01)
        self.assertEqual(round(ifld_ealt), 193341419)
        self.assertAlmostEqual(eal_valt, SUFFOLK_EAL_VALT, delta=0.01)
        self.assertEqual(round(eal_valt), 320508679)
        self.assertAlmostEqual(to_float(s["IFLD_RISKS"]), 98.314249363867688,
                               delta=1e-9)
        self.assertEqual(s["IFLD_RISKR"], "Relatively High")

        # Ranks: 1 + count(strictly greater). Assert no tie at Suffolk's
        # values so the rank is unambiguous (red-team #16).
        scored = [to_float(r["RISK_SCORE"]) for r in self.rows
                  if to_float(r["RISK_SCORE"]) is not None]
        self.assertEqual(len(scored), EXPECTED_SCORED)
        self.assertEqual(scored.count(risk_score), 1, "tie at Suffolk RISK_SCORE")
        risk_rank = 1 + sum(v > risk_score for v in scored)
        self.assertEqual(risk_rank, SUFFOLK_RISK_RANK)

        ifld_vals = [to_float(r["IFLD_EALT"]) for r in self.rows
                     if to_float(r["IFLD_EALT"]) is not None]
        self.assertEqual(ifld_vals.count(ifld_ealt), 1, "tie at Suffolk IFLD_EALT")
        ifld_rank = 1 + sum(v > ifld_ealt for v in ifld_vals)
        self.assertEqual(ifld_rank, SUFFOLK_IFLD_EAL_RANK)

        print(f"\n[qa] Suffolk 36103 exact: RISK_SCORE={risk_score} "
              f"(rank #{risk_rank}/{len(scored)}, {s['RISK_RATNG']}) "
              f"IFLD_EALT=${ifld_ealt:,.2f} (rank #{ifld_rank}) "
              f"EAL_VALT=${eal_valt:,.2f}")


class TestHazardInfo(RawDataBase):
    def test_eighteen_hazards(self):
        self.assertEqual(len(self.hazard_rows), EXPECTED_HAZARDS,
                         f"expected 18 hazards, got {len(self.hazard_rows)}")
        prefixes = self.hazard_prefixes
        self.assertEqual(len(set(prefixes)), EXPECTED_HAZARDS, "hazard prefixes not unique")
        self.assertIn("IFLD", prefixes)
        print(f"\n[qa] hazard prefixes: {', '.join(prefixes)}")

    def test_each_hazard_has_county_columns(self):
        for prefix in self.hazard_prefixes:
            for suffix in ("_EALT", "_RISKS", "_RISKR"):
                self.assertIn(prefix + suffix, self.columns,
                              f"county CSV missing {prefix + suffix}")


# ---------------------------------------------------------------------------
# Processed artifacts: required deliverables, fail loudly if absent.
# ---------------------------------------------------------------------------

class ProcessedBase(RawDataBase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        for path in (COUNTIES_JSON, TOPO_JSON, APP_HTML):
            if not path.exists():
                raise AssertionError(
                    f"required artifact missing: {path} "
                    "(round 2: artifacts must exist, no silent skip)")
        cls.payload = json.loads(COUNTIES_JSON.read_text(encoding="utf-8"))
        cls.records = cls.payload["counties"]
        cls.proc_by_fips = {}
        for rec in cls.records:
            cls.proc_by_fips.setdefault(rec.get("fips"), []).append(rec)


class TestProcessedCountiesJson(ProcessedBase):
    def test_counties_json_shape_and_suffolk_exact(self):
        self.assertEqual(len(self.records), EXPECTED_ROWS,
                         f"counties.json has {len(self.records)} records, "
                         f"raw CSV has {EXPECTED_ROWS}")
        suffolk_list = self.proc_by_fips.get(SUFFOLK_FIPS, [])
        self.assertEqual(len(suffolk_list), 1, "counties.json Suffolk 36103 not unique")
        s = suffolk_list[0]
        self.assertEqual(s["county"], "Suffolk")
        self.assertEqual(s["stateAbbr"], "NY")
        self.assertEqual(len(s["hazards"]), EXPECTED_HAZARDS)
        self.assertEqual(set(s["hazards"]),
                         {p.lower() for p in self.hazard_prefixes})
        # Exact processed values, tied to the pinned CSV values. Round 5
        # (R5-2): stored at >= 4 dp, so pin to the raw value within half
        # a 4-dp unit -- NOT the old 2-dp pin (97.33), which encoded the
        # double-rounding defect.
        self.assertAlmostEqual(s["overall"]["riskScore"], SUFFOLK_RISK_SCORE,
                               delta=SCORE_TOL)
        self.assertNotEqual(s["overall"]["riskScore"], 97.33)
        self.assertEqual(s["overall"]["riskRating"], SUFFOLK_RISK_RATING)
        self.assertEqual(s["overall"]["ealTotal"], 320508679)
        self.assertEqual(s["hazards"]["ifld"]["eal"], 193341419)
        self.assertAlmostEqual(s["hazards"]["ifld"]["score"], 98.314249363867688,
                               delta=SCORE_TOL)
        print(f"\n[qa] counties.json Suffolk exact: {s['overall']} "
              f"ifld={s['hazards']['ifld']}")

    def test_processed_duplicate_fips_and_score_ranges(self):
        """Red-team #16: no duplicate FIPS, every score in [0,100] or null."""
        fips = [r.get("fips") for r in self.records]
        bad = [f for f in fips if not (isinstance(f, str)
                                       and re.fullmatch(r"\d{5}", f))]
        self.assertEqual(bad[:10], [], f"processed FIPS not 5-digit strings: {bad[:10]}")
        dupes = sorted(f for f, n in Counter(fips).items() if n > 1)
        self.assertEqual(dupes, [], f"duplicate FIPS in counties.json: {dupes}")
        self.assertEqual(set(fips), set(self.by_fips),
                         "counties.json FIPS set != raw CSV FIPS set")

        null_risk = 0
        hazard_cells = 0
        for rec in self.records:
            o = rec["overall"]
            # Round 3: riskPercentile (RISK_SPCTL) must not exist at all;
            # absence is asserted exhaustively in TestRound3NoRiskPercentile.
            self.assertNotIn("riskPercentile", o,
                             f"{rec['fips']} overall still has riskPercentile")
            for key in ("riskScore", "ealScore", "soviScore", "reslScore"):
                val = o[key]
                if val is None:
                    if key == "riskScore":
                        null_risk += 1
                    continue
                self.assertIsInstance(val, (int, float),
                                      f"{rec['fips']} {key} not numeric/null: {val!r}")
                self.assertGreaterEqual(val, 0.0, f"{rec['fips']} {key} < 0: {val}")
                self.assertLessEqual(val, 100.0, f"{rec['fips']} {key} > 100: {val}")
            self.assertGreaterEqual(o["ealTotal"], 0,
                                    f"{rec['fips']} ealTotal < 0")
            self.assertEqual(len(rec["hazards"]), EXPECTED_HAZARDS,
                             f"{rec['fips']} hazard count != 18")
            for prefix, h in rec["hazards"].items():
                hazard_cells += 1
                if h["score"] is not None:
                    self.assertGreaterEqual(h["score"], 0.0,
                                            f"{rec['fips']} {prefix} score < 0")
                    self.assertLessEqual(h["score"], 100.0,
                                         f"{rec['fips']} {prefix} score > 100")
                if h["eal"] is not None:
                    self.assertGreaterEqual(h["eal"], 0,
                                            f"{rec['fips']} {prefix} eal < 0")
        self.assertEqual(null_risk, EXPECTED_INSUFFICIENT,
                         "null riskScore count must be exactly the 88 "
                         "Insufficient Data counties")
        # Tie/order check at the top (red-team #16): exactly 4 counties
        # score >= 99.9, max is exactly 100.0 (Los Angeles 06037).
        top = sorted((r["overall"]["riskScore"], r["fips"])
                     for r in self.records
                     if r["overall"]["riskScore"] is not None)[-5:]
        self.assertEqual(sum(1 for v, _ in top if v >= 99.9), 4,
                         f"expected 4 counties >= 99.9, top5={top}")
        self.assertEqual(top[-1], (100.0, "06037"))
        print(f"\n[qa] processed: {len(fips)} unique FIPS, {hazard_cells:,} "
              f"hazard cells range-checked, null riskScore={null_risk}, "
              f"top5 risk={top}")

    # -- cross-validation -------------------------------------------------
    def _assert_field_matches(self, fips, label, csv_value, json_value, tol):
        """CSV blank <=> JSON null (never 0); else within rounding tol."""
        if csv_value is None:
            self.assertIsNone(
                json_value,
                f"{fips} {label}: CSV blank but JSON={json_value!r} "
                "(must be null, not 0)")
        else:
            self.assertIsNotNone(
                json_value,
                f"{fips} {label}: CSV={csv_value} but JSON is null")
            self.assertAlmostEqual(
                json_value, csv_value, delta=tol,
                msg=f"{fips} {label}: JSON {json_value} vs CSV {csv_value} "
                    f"differs by more than rounding tolerance {tol}")

    def _cross_validate_county(self, row):
        fips = row["STCOFIPS"]
        matches = self.proc_by_fips.get(fips, [])
        self.assertEqual(len(matches), 1, f"{fips} appears {len(matches)}x in JSON")
        rec = matches[0]
        self.assertEqual(rec["county"], row["COUNTY"], f"{fips} county name")
        self.assertEqual(rec["stateAbbr"], row["STATEABBRV"], f"{fips} stateAbbr")
        self.assertEqual(rec["population"], int(row["POPULATION"]),
                         f"{fips} population")
        o = rec["overall"]
        self._assert_field_matches(fips, "riskScore",
                                   to_float(row["RISK_SCORE"]), o["riskScore"],
                                   SCORE_TOL)
        self._assert_field_matches(fips, "ealTotal",
                                   to_float(row["EAL_VALT"]), o["ealTotal"],
                                   MONEY_TOL)
        self._assert_field_matches(fips, "ealScore",
                                   to_float(row["EAL_SCORE"]), o["ealScore"],
                                   SCORE_TOL)
        self._assert_field_matches(fips, "soviScore",
                                   to_float(row["SOVI_SCORE"]), o["soviScore"],
                                   SCORE_TOL)
        self._assert_field_matches(fips, "reslScore",
                                   to_float(row["RESL_SCORE"]), o["reslScore"],
                                   SCORE_TOL)
        self.assertEqual(o["riskRating"], row["RISK_RATNG"],
                         f"{fips} riskRating")
        for field, (overall_col, _suffix) in COMPONENT_FIELDS.items():
            self.assertIn(field, o, f"{fips} overall missing {field}")
            tol = PERSONS_TOL if field == "ealPopulationPersons" else MONEY_TOL
            self._assert_field_matches(fips, f"overall {field}",
                                       to_float(row.get(overall_col)),
                                       o[field], tol)
        self.assertEqual(set(rec["hazards"]),
                         {p.lower() for p in self.hazard_prefixes},
                         f"{fips} hazard keys")
        for prefix in self.hazard_prefixes:
            h = rec["hazards"][prefix.lower()]
            self.assertEqual(h["rating"], row[f"{prefix}_RISKR"],
                             f"{fips} {prefix} rating")
            self._assert_field_matches(fips, f"{prefix} score",
                                       to_float(row[f"{prefix}_RISKS"]),
                                       h["score"], SCORE_TOL)
            self._assert_field_matches(fips, f"{prefix} eal",
                                       to_float(row[f"{prefix}_EALT"]),
                                       h["eal"], MONEY_TOL)
            for field, (_overall_col, suffix) in COMPONENT_FIELDS.items():
                self.assertIn(field, h, f"{fips} {prefix} missing {field}")
                tol = (PERSONS_TOL if field == "ealPopulationPersons"
                       else MONEY_TOL)
                # row.get: component not modeled for this hazard -> no
                # source column -> JSON must be null, never 0.
                self._assert_field_matches(
                    fips, f"{prefix} {field}",
                    to_float(row.get(f"{prefix}_{suffix}")), h[field], tol)

    def test_cross_validation_deterministic_sample(self):
        """counties.json vs raw CSV: every 97th county (deterministic,
        no RNG) + Suffolk + top-5 EAL counties + first Insufficient
        Data county. ~40 counties x (5 overall + 18x2 hazard) fields."""
        sample_fips = {r["STCOFIPS"] for r in self.rows[::97]}
        sample_fips.add(SUFFOLK_FIPS)
        top_eal = sorted(self.rows,
                         key=lambda r: to_float(r["EAL_VALT"]),
                         reverse=True)[:5]
        sample_fips.update(r["STCOFIPS"] for r in top_eal)
        first_insufficient = next(r for r in self.rows
                                  if r["RISK_RATNG"] == "Insufficient Data")
        sample_fips.add(first_insufficient["STCOFIPS"])
        # The top-EAL five are pinned too, so the sample cannot drift.
        self.assertEqual([r["STCOFIPS"] for r in top_eal],
                         ["06037", "17031", "06065", "48201", "04013"])
        for fips in sorted(sample_fips):
            with self.subTest(fips=fips):
                self._cross_validate_county(self.by_fips[fips])
        print(f"\n[qa] cross-validated {len(sample_fips)} counties "
              f"(every 97th + Suffolk + top-5 EAL + 1 insufficient): "
              f"{sorted(sample_fips)}")

    def test_null_handling_insufficient_and_not_applicable(self):
        """Full-population null checks: the 88 Insufficient Data counties
        and every Not Applicable hazard cell must be JSON null, not 0."""
        insufficient = [r for r in self.rows
                        if r["RISK_RATNG"] == "Insufficient Data"]
        self.assertEqual(len(insufficient), EXPECTED_INSUFFICIENT)
        for row in insufficient:
            rec = self.proc_by_fips[row["STCOFIPS"]][0]
            self.assertIsNone(rec["overall"]["riskScore"],
                              f"{row['STCOFIPS']} riskScore must be null")
            self.assertNotIn("riskPercentile", rec["overall"],
                             f"{row['STCOFIPS']} riskPercentile must be absent "
                             "(round 3), not null")
            self.assertEqual(rec["overall"]["riskRating"], "Insufficient Data")
            # ...but they still carry a real EAL total (not null, not 0).
            self.assertIsNotNone(rec["overall"]["ealTotal"])
            self.assertGreater(rec["overall"]["ealTotal"], 0)

        na_cells = 0
        for row in self.rows:
            rec = self.proc_by_fips[row["STCOFIPS"]][0]
            for prefix in self.hazard_prefixes:
                if row[f"{prefix}_RISKR"] == "Not Applicable":
                    na_cells += 1
                    h = rec["hazards"][prefix.lower()]
                    self.assertIsNone(
                        h["score"],
                        f"{row['STCOFIPS']} {prefix} NA but score={h['score']!r}")
                    self.assertIsNone(
                        h["eal"],
                        f"{row['STCOFIPS']} {prefix} NA but eal={h['eal']!r} "
                        "(must be null, not 0)")
        self.assertGreater(na_cells, 0)
        print(f"\n[qa] null handling: {len(insufficient)} insufficient-data "
              f"counties + {na_cells:,} Not Applicable hazard cells all null")


class TestTopoJson(ProcessedBase):
    def test_counties_topojson(self):
        payload = json.loads(TOPO_JSON.read_text(encoding="utf-8"))  # valid JSON
        objects = payload.get("objects") if isinstance(payload, dict) else None
        self.assertIsInstance(objects, dict, "counties-10m.json: no TopoJSON 'objects'")
        self.assertIn("counties", objects,
                      f"counties-10m.json objects lack 'counties' (have {sorted(objects)})")
        geometries = objects["counties"].get("geometries", [])
        self.assertEqual(len(geometries), EXPECTED_GEOMETRIES,
                         f"geometry count changed: {len(geometries)} "
                         f"(pinned {EXPECTED_GEOMETRIES})")
        ids = []
        for geom in geometries:
            gid = geom.get("id")
            if gid is None and isinstance(geom.get("properties"), dict):
                gid = geom["properties"].get("GEOID") or geom["properties"].get("FIPS")
            self.assertIsNotNone(gid, "geometry without id")
            ids.append(str(gid).zfill(5) if str(gid).isdigit() else str(gid))
        dupes = sorted(g for g, n in Counter(ids).items() if n > 1)
        self.assertEqual(dupes, [], f"duplicate geometry ids: {dupes}")
        self.assertIn(SUFFOLK_FIPS, ids, "counties-10m.json missing Suffolk geometry 36103")
        print(f"\n[qa] counties-10m.json geometries: {len(geometries)}, "
              f"unique ids: {len(set(ids))}")

    def test_geometry_join_coverage_exact_known_gaps(self):
        """Pin the join gaps exactly: 11 unmapped CSV FIPS + 10 orphan
        geometries. A crosswalk fix OR a new breakage both fail here
        until KNOWN_* lists above are consciously updated."""
        payload = json.loads(TOPO_JSON.read_text(encoding="utf-8"))
        geometries = payload["objects"]["counties"]["geometries"]
        geom_ids = {str(g["id"]).zfill(5) for g in geometries}
        csv_ids = set(self.by_fips)
        unmapped = csv_ids - geom_ids
        orphans = geom_ids - csv_ids
        matched = csv_ids & geom_ids
        self.assertEqual(len(matched), EXPECTED_MATCHED)
        self.assertEqual(
            unmapped, KNOWN_UNMAPPED_CSV_FIPS,
            f"unmapped CSV FIPS changed.\n  now:      {sorted(unmapped)}\n"
            f"  pinned:   {sorted(KNOWN_UNMAPPED_CSV_FIPS)}\n"
            f"  new gaps: {sorted(unmapped - KNOWN_UNMAPPED_CSV_FIPS)}\n"
            f"  resolved: {sorted(KNOWN_UNMAPPED_CSV_FIPS - unmapped)}")
        self.assertEqual(
            orphans, KNOWN_ORPHAN_GEOMETRY_FIPS,
            f"orphan geometry FIPS changed.\n  now:      {sorted(orphans)}\n"
            f"  pinned:   {sorted(KNOWN_ORPHAN_GEOMETRY_FIPS)}\n"
            f"  new:      {sorted(orphans - KNOWN_ORPHAN_GEOMETRY_FIPS)}\n"
            f"  resolved: {sorted(KNOWN_ORPHAN_GEOMETRY_FIPS - orphans)}")
        print(f"\n[qa] join coverage: {len(matched)} matched, "
              f"{len(unmapped)} unmapped CSV {sorted(unmapped)}, "
              f"{len(orphans)} orphan geometries {sorted(orphans)}")


class TestAppHtml(ProcessedBase):
    def test_app_html(self):
        # app/index.html exists: this test must RUN, never skip. Absence
        # already fails in ProcessedBase.setUpClass.
        html = APP_HTML.read_text(encoding="utf-8", errors="replace")
        self.assertGreater(len(html), 1000, "app/index.html suspiciously small")
        self.assertNotIn("lorem", html.lower(), "app/index.html contains placeholder lorem text")
        self.assertIn("counties.json", html, "app/index.html does not reference counties.json")
        self.assertIn("counties-10m.json", html,
                      "app/index.html does not reference counties-10m.json")
        self.assertIn(SUFFOLK_FIPS, html, "app/index.html has no Suffolk 36103 hook")
        # R8-2 guard: B/A/P split pointer must exist in BOTH the static
        # case-study text and the JS that replaces it on load.
        self.assertGreaterEqual(
            html.count("buildings/agriculture/population-equivalence split"),
            2, "split pointer missing from static or dynamic case-study text")
        # R9-4/R10-4: the pointer must be inside the specific dynamic
        # assignment that overwrites #case-study-text within
        # renderHeaderStats -- not merely anywhere later in the file
        # (static HTML, comments, or unrelated JS must not satisfy it).
        fn_start = html.find("function renderHeaderStats")
        self.assertNotEqual(fn_start, -1, "renderHeaderStats not found")
        fn_end = html.find("\nfunction ", fn_start + 1)
        if fn_end == -1:
            fn_end = len(html)
        marker = 'document.getElementById("case-study-text").innerHTML ='
        assign_start = html.find(marker, fn_start, fn_end)
        self.assertNotEqual(
            assign_start, -1,
            "case-study-text innerHTML assignment absent from "
            "renderHeaderStats")
        # Assignment ends at the first semicolon outside a string literal
        # (the assigned text itself contains semicolons inside strings).
        i = assign_start + len(marker)
        in_str = False
        while i < fn_end:
            ch = html[i]
            if in_str:
                if ch == "\\":
                    i += 1
                elif ch == '"':
                    in_str = False
            elif ch == '"':
                in_str = True
            elif ch == ";":
                break
            i += 1
        self.assertLess(i, fn_end,
                        "case-study-text innerHTML assignment unterminated")
        assignment = html[assign_start:i]
        self.assertIn("buildings/agriculture/population-equivalence split",
                      assignment,
                      "split pointer absent from dynamic case-study "
                      "innerHTML assignment in renderHeaderStats")
        print(f"\n[qa] app/index.html: {len(html):,} bytes, data refs + "
              f"Suffolk hook present")


# ---------------------------------------------------------------------------
# Round 3: RISK_SPCTL purge, EAL components, geometry patch, grep guards,
# analysis-JSON headline cross-checks (red-team round-2 acceptance #2/#3/#5).
# ---------------------------------------------------------------------------

def _find_key_paths(obj, key, path=""):
    """Yield paths where dict key `key` occurs anywhere in nested JSON."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == key:
                yield f"{path}/{k}"
            yield from _find_key_paths(v, key, f"{path}/{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from _find_key_paths(v, key, f"{path}[{i}]")


class TestRound3NoRiskPercentile(ProcessedBase):
    def test_no_risk_percentile_key_anywhere_in_counties_json(self):
        hits = list(_find_key_paths(self.payload, "riskPercentile"))
        self.assertEqual(hits[:10], [],
                         f"riskPercentile still in counties.json at "
                         f"{hits[:10]} ({len(hits)} occurrences); round-3 "
                         "rebuild must drop RISK_SPCTL entirely")

    def test_overall_risk_score_matches_csv_risk_score_full_population(self):
        """Every county: JSON riskScore == CSV RISK_SCORE (+/- rounding),
        blank <=> null. Aggregated so one failure lists all offenders."""
        mismatches = []
        for row in self.rows:
            fips = row["STCOFIPS"]
            rec = self.proc_by_fips[fips][0]
            csv_val = to_float(row["RISK_SCORE"])
            json_val = rec["overall"]["riskScore"]
            if csv_val is None:
                if json_val is not None:
                    mismatches.append((fips, "csv blank", json_val))
            elif json_val is None or abs(json_val - csv_val) > SCORE_TOL:
                mismatches.append((fips, csv_val, json_val))
        self.assertEqual(mismatches[:10], [],
                         f"{len(mismatches)} riskScore mismatches vs CSV "
                         f"RISK_SCORE, first: {mismatches[:10]}")
        print(f"\n[qa] riskScore == RISK_SCORE for all {len(self.rows)} "
              "counties (88 null)")


class TestRound3EalComponents(ProcessedBase):
    def test_component_fields_exist_overall_and_per_hazard(self):
        missing = []
        for rec in self.records:
            for field in COMPONENT_FIELDS:
                if field not in rec["overall"]:
                    missing.append((rec["fips"], "overall", field))
            for prefix, h in rec["hazards"].items():
                for field in COMPONENT_FIELDS:
                    if field not in h:
                        missing.append((rec["fips"], prefix, field))
        self.assertEqual(missing[:10], [],
                         f"{len(missing)} missing EAL component fields, "
                         f"first: {missing[:10]} (round-3 rebuild not "
                         "landed, or schema drift)")

    def test_components_cross_validate_full_population(self):
        """CSV blank / column-absent (not modeled) <=> JSON null, never 0;
        present values within rounding tolerance. All 3,232 x (overall +
        18 hazards) x 4 components."""
        mismatches = []
        checked = nulls = 0
        for row in self.rows:
            fips = row["STCOFIPS"]
            rec = self.proc_by_fips[fips][0]
            cells = [("overall", rec["overall"],
                      {f: row.get(c) for f, (c, _s)
                       in COMPONENT_FIELDS.items()})]
            for prefix in self.hazard_prefixes:
                cells.append((prefix, rec["hazards"][prefix.lower()],
                              {f: row.get(f"{prefix}_{s}")
                               for f, (_c, s) in COMPONENT_FIELDS.items()}))
            for label, obj, csv_cells in cells:
                for field, raw in csv_cells.items():
                    if field not in obj:
                        continue  # existence asserted separately
                    csv_val, json_val = to_float(raw), obj[field]
                    checked += 1
                    tol = (PERSONS_TOL if field == "ealPopulationPersons"
                           else MONEY_TOL)
                    if csv_val is None:
                        nulls += 1
                        if json_val is not None:
                            mismatches.append((fips, label, field,
                                               "csv blank/absent", json_val))
                    elif json_val is None or abs(json_val - csv_val) > tol:
                        mismatches.append((fips, label, field,
                                           csv_val, json_val))
        self.assertEqual(mismatches[:10], [],
                         f"{len(mismatches)} component mismatches, "
                         f"first: {mismatches[:10]}")
        print(f"\n[qa] EAL components cross-validated: {checked:,} cells, "
              f"{nulls:,} null (blank/not-modeled)")

    def test_components_sum_to_eal_total(self):
        """Dollar components (non-null ones; not-modeled = null and
        excluded, as FEMA's own total excludes them) sum to the EAL
        total within the county's raw CSV residual + $2 rounding slack,
        and within a $15 global cap. Overall and per hazard."""
        violations = []
        worst = (0.0, None)
        checked = 0
        for row in self.rows:
            fips = row["STCOFIPS"]
            rec = self.proc_by_fips[fips][0]
            cells = [("overall", rec["overall"]["ealTotal"],
                      rec["overall"], to_float(row["EAL_VALT"]),
                      [to_float(row.get(c)) for f, (c, _s)
                       in COMPONENT_FIELDS.items()
                       if f in DOLLAR_COMPONENTS])]
            for prefix in self.hazard_prefixes:
                h = rec["hazards"][prefix.lower()]
                cells.append((prefix, h["eal"], h,
                              to_float(row[f"{prefix}_EALT"]),
                              [to_float(row.get(f"{prefix}_{s}"))
                               for f, (_c, s) in COMPONENT_FIELDS.items()
                               if f in DOLLAR_COMPONENTS]))
            for label, json_total, obj, csv_total, csv_comps in cells:
                if json_total is None:
                    continue
                if any(f not in obj for f in DOLLAR_COMPONENTS):
                    continue  # existence asserted separately
                json_sum = sum(obj[f] for f in DOLLAR_COMPONENTS
                               if obj[f] is not None)
                raw_residual = abs(csv_total - sum(
                    c for c in csv_comps if c is not None))
                diff = abs(json_total - json_sum)
                checked += 1
                if diff > worst[0]:
                    worst = (diff, (fips, label))
                if diff > raw_residual + COMPONENT_ROUNDING_SLACK \
                        or diff > COMPONENT_SUM_CAP:
                    violations.append((fips, label, json_total, json_sum,
                                       round(diff, 2),
                                       round(raw_residual, 2)))
        self.assertEqual(violations[:10], [],
                         f"{len(violations)} component-sum violations, "
                         f"first: {violations[:10]}")
        print(f"\n[qa] component sums checked: {checked:,}, worst "
              f"|total-sum| ${worst[0]:.2f} at {worst[1]}")

    def test_null_not_zero_for_na_and_blank_insufficient(self):
        """Not Applicable hazard cells: eal + all components null.
        Insufficient Data cells whose CSV EAL is blank: likewise null.
        (Insufficient/No-Rating cells WITH a CSV EAL value -- e.g. the 88
        territory counties for several hazards -- keep that real value;
        nulling or zeroing it would fabricate. See qa_report_round3.)"""
        violations = []
        na_cells = blank_insufficient = kept_insufficient = 0
        for row in self.rows:
            rec = self.proc_by_fips[row["STCOFIPS"]][0]
            for prefix in self.hazard_prefixes:
                rating = row[f"{prefix}_RISKR"]
                h = rec["hazards"][prefix.lower()]
                csv_eal = to_float(row[f"{prefix}_EALT"])
                if rating == "Not Applicable":
                    na_cells += 1
                    expect_null = True
                elif rating == "Insufficient Data" and csv_eal is None:
                    blank_insufficient += 1
                    expect_null = True
                elif rating == "Insufficient Data":
                    kept_insufficient += 1
                    expect_null = False
                else:
                    continue
                if expect_null:
                    for field in ("eal",) + tuple(COMPONENT_FIELDS):
                        if field in h and h[field] is not None:
                            violations.append((row["STCOFIPS"], prefix,
                                               rating, field, h[field]))
                elif h["eal"] is None:
                    violations.append((row["STCOFIPS"], prefix, rating,
                                       "eal nulled despite CSV value",
                                       csv_eal))
        self.assertEqual(violations[:10], [],
                         f"{len(violations)} NA/Insufficient null "
                         f"violations, first: {violations[:10]}")
        print(f"\n[qa] NA cells {na_cells:,}, blank-Insufficient "
              f"{blank_insufficient:,}, Insufficient-with-EAL kept "
              f"{kept_insufficient:,}")


class TestRound3SuffolkExactComponents(ProcessedBase):
    def test_suffolk_overall_components_exact(self):
        s = self.proc_by_fips[SUFFOLK_FIPS][0]
        o = s["overall"]
        self.assertNotIn("riskPercentile", o)
        # Round 5 (R5-2): >= 4-dp storage; was pinned to the 2-dp value
        # 97.33, which is exactly the pre-rounding being removed.
        self.assertAlmostEqual(o["riskScore"], SUFFOLK_RISK_SCORE,
                               delta=SCORE_TOL)
        self.assertNotEqual(o["riskScore"], 97.33)
        self.assertEqual(o["ealTotal"], 320508679)
        self.assertEqual(o["ealBuildings"], round(SUFFOLK_EAL_VALB))
        self.assertEqual(o["ealAgriculture"], round(SUFFOLK_EAL_VALA))
        self.assertEqual(o["ealPopulationEquiv"], round(SUFFOLK_EAL_VALPE))
        self.assertAlmostEqual(o["ealPopulationPersons"], SUFFOLK_EAL_VALP,
                               delta=PERSONS_TOL)
        self.assertEqual(o["ealPopulationPersons"], 2.94153)
        # CSV-side pins (exact, so JSON pins above cannot drift together).
        row = self.by_fips[SUFFOLK_FIPS]
        self.assertAlmostEqual(to_float(row["EAL_VALB"]), SUFFOLK_EAL_VALB,
                               delta=0.01)
        self.assertAlmostEqual(to_float(row["EAL_VALA"]), SUFFOLK_EAL_VALA,
                               delta=0.01)
        self.assertAlmostEqual(to_float(row["EAL_VALPE"]), SUFFOLK_EAL_VALPE,
                               delta=0.01)
        self.assertAlmostEqual(to_float(row["EAL_VALP"]), SUFFOLK_EAL_VALP,
                               delta=1e-12)

    def test_suffolk_hazard_components_exact(self):
        s = self.proc_by_fips[SUFFOLK_FIPS][0]
        ifld = s["hazards"]["ifld"]
        self.assertEqual(ifld["eal"], 193341419)
        self.assertEqual(ifld["ealBuildings"], round(SUFFOLK_IFLD_EALB))
        self.assertEqual(ifld["ealAgriculture"], round(SUFFOLK_IFLD_EALA))
        self.assertEqual(ifld["ealPopulationEquiv"],
                         round(SUFFOLK_IFLD_EALPE))
        self.assertAlmostEqual(ifld["ealPopulationPersons"],
                               SUFFOLK_IFLD_EALP, delta=PERSONS_TOL)
        cfld = s["hazards"]["cfld"]
        self.assertEqual(cfld["eal"], round(SUFFOLK_CFLD_EALT))
        self.assertEqual(cfld["ealBuildings"], round(SUFFOLK_CFLD_EALB))
        # Coastal agriculture is not modeled (no CFLD_EALA column): null.
        self.assertIsNone(cfld["ealAgriculture"])
        self.assertEqual(cfld["ealPopulationEquiv"],
                         round(SUFFOLK_CFLD_EALPE))
        self.assertAlmostEqual(cfld["ealPopulationPersons"],
                               SUFFOLK_CFLD_EALP, delta=PERSONS_TOL)
        hwav = s["hazards"]["hwav"]  # ~99.7% population-equivalence
        self.assertEqual(hwav["eal"], round(SUFFOLK_HWAV_EALT))
        self.assertEqual(hwav["ealBuildings"], round(SUFFOLK_HWAV_EALB))
        self.assertEqual(hwav["ealAgriculture"], round(SUFFOLK_HWAV_EALA))
        self.assertEqual(hwav["ealPopulationEquiv"],
                         round(SUFFOLK_HWAV_EALPE))
        self.assertAlmostEqual(hwav["ealPopulationPersons"],
                               SUFFOLK_HWAV_EALP, delta=PERSONS_TOL)
        for code in ("avln", "vlcn"):  # Not Applicable
            h = s["hazards"][code]
            self.assertEqual(h["rating"], "Not Applicable")
            self.assertIsNone(h["eal"])
            for field in COMPONENT_FIELDS:
                self.assertIsNone(h[field], f"suffolk {code} {field}")
        tsun = s["hazards"]["tsun"]  # Insufficient Data, blank in CSV
        self.assertEqual(tsun["rating"], "Insufficient Data")
        self.assertIsNone(tsun["eal"])
        for field in COMPONENT_FIELDS:
            self.assertIsNone(tsun[field], f"suffolk tsun {field}")


class TestRound3GeometryPatch(RawDataBase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        if not MISSING_GEOJSON.exists():
            raise AssertionError(f"geometry patch missing: {MISSING_GEOJSON}")
        cls.patch = json.loads(MISSING_GEOJSON.read_text(encoding="utf-8"))
        cls.features = cls.patch.get("features", [])

    def test_patch_has_11_features_joining_to_nri(self):
        self.assertEqual(self.patch.get("type"), "FeatureCollection")
        self.assertEqual(len(self.features), 11,
                         f"patch has {len(self.features)} features, want 11")
        fips = []
        for feat in self.features:
            props = feat.get("properties") or {}
            code = props.get("FIPS") or props.get("GEOID") or feat.get("id")
            self.assertIsNotNone(code, f"patch feature without FIPS: {props}")
            code = str(code).zfill(5)
            fips.append(code)
            self.assertIn(code, self.by_fips,
                          f"patch FIPS {code} has no NRI county row")
            geom = feat.get("geometry") or {}
            self.assertIn(geom.get("type"), ("Polygon", "MultiPolygon"),
                          f"{code} geometry type {geom.get('type')}")
            coords = []

            def walk(node):
                if isinstance(node, list) and node and \
                        isinstance(node[0], (int, float)):
                    coords.append(node)
                elif isinstance(node, list):
                    for child in node:
                        walk(child)
            walk(geom.get("coordinates"))
            self.assertGreater(len(coords), 10, f"{code} too few vertices")
            for lon, lat in coords:
                self.assertTrue(-180 <= lon <= 180 and -90 <= lat <= 90,
                                f"{code} coord out of range: {lon},{lat}")
        self.assertEqual(len(set(fips)), 11, f"patch FIPS not unique: {fips}")
        self.assertEqual(set(fips), KNOWN_UNMAPPED_CSV_FIPS,
                         "patch FIPS != the 11 counties missing from base "
                         f"geometry: {sorted(set(fips))}")

    def test_patch_plus_base_covers_all_3232_and_superseded_documented(self):
        payload = json.loads(TOPO_JSON.read_text(encoding="utf-8"))
        base_ids = {str(g["id"]).zfill(5)
                    for g in payload["objects"]["counties"]["geometries"]}
        patch_ids = {str((f.get("properties") or {}).get("FIPS")).zfill(5)
                     for f in self.features}
        drawn = (base_ids - SUPERSEDED_GEOMETRY_FIPS) | patch_ids
        # 69085 (Northern Islands, MP) has no NRI row: the only drawn
        # geometry allowed outside the NRI set.
        self.assertEqual(drawn - set(self.by_fips), {"69085"})
        self.assertEqual(set(self.by_fips) - drawn, set(),
                         "NRI counties still without geometry after patch")
        self.assertEqual(len(drawn & set(self.by_fips)), EXPECTED_ROWS)
        # Superseded list documented in both places a maintainer looks.
        metadata_text = json.dumps(self.patch.get("metadata", {}))
        notes = GEOMETRY_NOTES.read_text(encoding="utf-8") \
            if GEOMETRY_NOTES.exists() else ""
        for code in sorted(SUPERSEDED_GEOMETRY_FIPS):
            self.assertIn(code, metadata_text,
                          f"superseded {code} not in patch metadata")
            self.assertIn(code, notes,
                          f"superseded {code} not in geometry_notes.md")
        self.assertIn("69085", metadata_text)
        print(f"\n[qa] geometry: base {len(base_ids)} - superseded "
              f"{len(SUPERSEDED_GEOMETRY_FIPS)} + patch {len(patch_ids)} "
              f"= {len(drawn & set(self.by_fips))}/3232 NRI counties")


def _pipeline_python_files():
    """All pipeline Python: scripts/*.py + analysis/*.py (round 4: the
    analysis/ half is where fillna(0) hid in round 3, N3-8)."""
    return sorted(SCRIPTS_DIR.glob("*.py")) + sorted(ANALYSIS_DIR.glob("*.py"))


def _is_zero_literal(node):
    return (isinstance(node, ast.Constant)
            and isinstance(node.value, (int, float))
            and not isinstance(node.value, bool)
            and node.value == 0)


def _fillna_zero_calls(path):
    """Actual .fillna(0) CALLS via AST. Mentions inside docstrings,
    comments, or metadata strings ("No fillna(0). ...") are not calls
    and do not count; fillna(0), fillna(0.0), fillna(value=0), and
    fillna({...: 0}) / fillna([0]) all count."""
    tree = ast.parse(path.read_text(encoding="utf-8", errors="replace"),
                     filename=str(path))
    hits = []
    for node in ast.walk(tree):
        if not (isinstance(node, ast.Call)
                and isinstance(node.func, ast.Attribute)
                and node.func.attr == "fillna"):
            continue
        values = list(node.args) + [kw.value for kw in node.keywords]
        flat = []
        for value in values:
            if isinstance(value, ast.Dict):
                flat.extend(value.values)
            elif isinstance(value, (ast.List, ast.Tuple)):
                flat.extend(value.elts)
            else:
                flat.append(value)
        if any(_is_zero_literal(v) for v in flat):
            hits.append((path.name, node.lineno,
                         ast.get_source_segment(
                             path.read_text(encoding="utf-8",
                                            errors="replace"), node)
                         or "fillna(0)"))
    return hits


def _risk_spctl_reads(path):
    """Actual RISK_SPCTL reads in Python code, distinguishing quarantine
    documentation from use:
    - a NAME token RISK_SPCTL in code (df.RISK_SPCTL, a variable) counts;
      mentions in comments/docstrings do not (tokenize separates them);
    - a string constant that IS a column reference counts: exactly
      "RISK_SPCTL" (df["RISK_SPCTL"], usecols=[...]) or an all-uppercase
      column list containing it ("RISK_SCORE,RISK_SPCTL");
    - a prose sentence mentioning it ("RISK_SPCTL is never read: ...",
      "Quarantined field: RISK_SPCTL is defined as ...") does not count.
    """
    source = path.read_text(encoding="utf-8", errors="replace")
    hits = []
    try:
        tokens = tokenize.generate_tokens(io.StringIO(source).readline)
        for tok in tokens:
            if tok.type == tokenize.NAME and tok.string == "RISK_SPCTL":
                hits.append((path.name, tok.start[0],
                             "code identifier RISK_SPCTL"))
    except tokenize.TokenError:
        hits.append((path.name, 0, "TOKENIZE ERROR"))
    tree = ast.parse(source, filename=str(path))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            text = node.value.strip()
            if text == "RISK_SPCTL" or (
                    "RISK_SPCTL" in text
                    and re.fullmatch(r"[A-Z0-9_,\s]+", text)):
                hits.append((path.name, node.lineno,
                             f"column-name string {text!r}"))
    return hits


class TestRound3GrepGuards(unittest.TestCase):
    """Source-text guards. Quarantine mentions of RISK_SPCTL in docs/ and
    review/ are allowed (they document the anomaly); app, scripts, and
    analysis are pipeline surfaces and must not use it. In Python, prose
    quarantine documentation is distinguished from code reads by AST /
    tokenize (round 4, N3-8); in the app HTML a line may mention
    RISK_SPCTL only as an explicit quarantine/do-not-use note."""

    QUARANTINE_MARKERS = ("quarantin", "do not use", "not used",
                          "never use", "anomal", "deprecated")

    def _lines_with(self, paths, needle):
        hits = []
        for path in paths:
            if not path.exists():
                hits.append((str(path), 0, "FILE MISSING"))
                continue
            for i, line in enumerate(
                    path.read_text(encoding="utf-8", errors="replace")
                    .splitlines(), 1):
                if needle in line:
                    hits.append((path.name, i, line.strip()[:160]))
        return hits

    def test_no_risk_percentile_in_app_or_scripts(self):
        paths = [APP_HTML] + sorted(SCRIPTS_DIR.glob("*.py")) \
            + sorted(ANALYSIS_DIR.glob("*.py"))
        hits = self._lines_with(paths, "riskPercentile")
        self.assertEqual(hits[:10], [],
                         f"riskPercentile still referenced ({len(hits)} "
                         f"lines), first: {hits[:10]}")

    def test_no_risk_spctl_use_in_app_or_scripts(self):
        # App HTML: line-level quarantine-marker rule (unchanged).
        hits = [h for h in self._lines_with([APP_HTML], "RISK_SPCTL")
                if not any(m in h[2].lower()
                           for m in self.QUARANTINE_MARKERS)]
        # Python pipeline (scripts/ + analysis/, round 4): AST/tokenize
        # read detection, prose quarantine notes allowed.
        for path in _pipeline_python_files():
            hits.extend(_risk_spctl_reads(path))
        self.assertEqual(hits[:10], [],
                         f"RISK_SPCTL still read in app/scripts/analysis "
                         f"({len(hits)} hits), first: {hits[:10]}")

    def test_no_fillna_zero_in_scripts(self):
        # Round 4: scripts/ + analysis/, AST call detection so prose
        # "no fillna(0)" documentation does not false-positive and a
        # real call in analysis/ cannot hide (red-team N3-8).
        hits = []
        for path in _pipeline_python_files():
            hits.extend(_fillna_zero_calls(path))
        self.assertEqual(hits, [],
                         f"fillna(0) conflates NA with $0: {hits}")

    def test_no_literal_fillna_zero_except_explicit_policy(self):
        """Round 4 literal guard (scripts/*.py AND analysis/*.py): the
        text fillna(0) may appear only inside an explicit policy /
        quarantine statement on the same line (e.g. the shipped
        "na_policy": "No fillna(0). ..." metadata, or a docstring
        missing-data policy). The AST guard above independently fails
        any actual .fillna(0) call, so a policy comment cannot launder
        a real call on the same line."""
        literal = re.compile(r"fillna\(\s*0(?:\.0+)?\s*\)")
        policy = re.compile(
            r"(?:\bno\b|\bnever\b|\bnot\b|\bwithout\b|\bavoid\w*\b|"
            r"quarantin\w*|na_policy|missing-data policy)"
            r"[^\"'\n]{0,60}fillna\(\s*0", re.IGNORECASE)
        hits = []
        for path in _pipeline_python_files():
            for i, line in enumerate(
                    path.read_text(encoding="utf-8", errors="replace")
                    .splitlines(), 1):
                if literal.search(line) and not policy.search(line):
                    hits.append((str(path.relative_to(PROJECT_ROOT)), i,
                                 line.strip()[:160]))
        self.assertEqual(hits, [],
                         "literal fillna(0) outside an explicit policy/"
                         f"quarantine statement: {hits}")

    def test_no_risk_spctl_read_in_analysis(self):
        """Round 4 explicit: analysis/*.py must not READ RISK_SPCTL
        (code identifier or column-name string). Prose quarantine notes
        documenting that it is never read remain allowed; see
        _risk_spctl_reads. (Scripts + app are covered by
        test_no_risk_spctl_use_in_app_or_scripts.)"""
        hits = []
        for path in sorted(ANALYSIS_DIR.glob("*.py")):
            hits.extend(_risk_spctl_reads(path))
        self.assertEqual(hits, [],
                         f"RISK_SPCTL read in analysis/*.py: {hits}")

    def test_no_dollar_zero_na_labels(self):
        # Charts: no "$0" NA-label logic (red-team N2). A "$0" literal is
        # allowed only as (a) the axis-origin/true-zero formatter case or
        # (b) explicit explanatory text ("not $0", "never counted as
        # $0"); any other $0 -- e.g. `label = money(v) if v > 0 else
        # "$0"` -- fails.
        charts = SCRIPTS_DIR / "make_charts.py"
        allowed_markers = ("not $0", "never", "axis origin", "no-data",
                           "no data")
        hits = []
        if charts.exists():
            for i, line in enumerate(
                    charts.read_text(encoding="utf-8", errors="replace")
                    .splitlines(), 1):
                if "$0" in line and not any(m in line.lower()
                                            for m in allowed_markers):
                    hits.append((i, line.strip()[:160]))
        self.assertEqual(hits, [],
                         f"make_charts.py $0 label logic remains: {hits}")
        # App: "$0" is legitimate only for a real numeric zero in the
        # money formatter; null must never map to "$0".
        html = APP_HTML.read_text(encoding="utf-8", errors="replace")
        bad = re.findall(r'null\s*\?\s*"\$0"|===\s*null[^;{]{0,40}'
                         r'return\s*"\$0"|!=\s*null[^;{]{0,40}:\s*"\$0"',
                         html)
        self.assertEqual(bad, [], f"app maps null to $0: {bad}")


def _combined_flood_entry(mapping, what):
    """The combined-flood entry of a sensitivity.json mapping (views or
    suffolk.ranks_by_view). The historical key
    "flood_eal_fema_consistent" is preferred; if the correction renamed
    it, the unique flood key that is not the complete-case view is used.
    Ambiguity or absence fails loudly -- the denominator/rank pins that
    follow are unchanged either way."""
    if "flood_eal_fema_consistent" in mapping:
        return mapping["flood_eal_fema_consistent"]
    candidates = [k for k in mapping
                  if "flood" in k and "complete" not in k]
    if len(candidates) != 1:
        raise AssertionError(
            f"sensitivity.json {what}: cannot identify the combined-"
            f"flood entry (flood keys: {sorted(mapping)}); expected "
            "'flood_eal_fema_consistent' or one non-complete-case "
            "flood key")
    return mapping[candidates[0]]


class TestRound3AnalysisJsonHeadlines(RawDataBase):
    """Headline values in analysis/*.json recomputed from the raw CSV.
    Missing file = skip with reason (parallel work), never silent pass."""

    def _load(self, name):
        path = ANALYSIS_DIR / name
        if not path.exists():
            self.skipTest(f"analysis/{name} does not exist yet")
        return json.loads(path.read_text(encoding="utf-8"))

    def _sum(self, col, rows=None):
        return sum(to_float(r[col]) for r in (rows or self.rows)
                   if to_float(r.get(col)) is not None)

    def test_normalization_headlines(self):
        import statistics
        data = self._load("normalization.json")
        total = self._sum("EAL_VALT")
        self.assertAlmostEqual(data["national"]["total_eal_usd"], total,
                               delta=1.0)
        per_capita = sorted(to_float(r["EAL_VALT"]) / int(r["POPULATION"])
                            for r in self.rows)
        self.assertAlmostEqual(
            data["national"]["eal_per_capita_distribution_usd"]["median"],
            statistics.median(per_capita), delta=1e-6)
        ordered = sorted((to_float(r["EAL_VALT"]) for r in self.rows),
                         reverse=True)
        cumulative, counties50 = 0.0, None
        for i, value in enumerate(ordered, 1):
            cumulative += value
            if cumulative >= total / 2:
                counties50 = i
                break
        self.assertEqual(data["national"]["counties_for_50pct"], counties50)
        ascending = sorted(ordered)
        n = len(ascending)
        gini = (2 * sum((i + 1) * v for i, v in enumerate(ascending))) \
            / (n * total) - (n + 1) / n
        self.assertAlmostEqual(data["national"]["gini_county_eal"], gini,
                               delta=1e-9)
        suf = data["suffolk_county_ny_36103"]
        row = self.by_fips[SUFFOLK_FIPS]
        self.assertAlmostEqual(suf["eal_total_usd"],
                               to_float(row["EAL_VALT"]), delta=0.01)
        self.assertAlmostEqual(
            suf["eal_per_capita_usd"],
            to_float(row["EAL_VALT"]) / int(row["POPULATION"]), delta=1e-6)
        self.assertEqual(suf["absolute_rank"], 68)
        self.assertEqual(suf["per_capita_rank"], 3129)
        self.assertAlmostEqual(data["flood_share"]
                               ["national_inland_flood_eal_usd"],
                               self._sum("IFLD_EALT"), delta=1.0)
        self.assertAlmostEqual(
            data["flood_share"]["national_coastal_flood_eal_usd_"
                                "applicable_only"],
            self._sum("CFLD_EALT"), delta=1.0)
        # Sensitivity block: scored-only (n=3,144) universe.
        sens = data["sensitivity_scored_only_n3144"]
        scored = [r for r in self.rows
                  if to_float(r["RISK_SCORE"]) is not None]
        self.assertEqual(len(scored), EXPECTED_SCORED)
        self.assertAlmostEqual(
            sens["median_eal_per_capita_usd"],
            statistics.median([to_float(r["EAL_VALT"])
                               / int(r["POPULATION"]) for r in scored]),
            delta=1e-6)
        print(f"\n[qa] normalization.json headlines verified vs CSV "
              f"(total ${total:,.0f}, median/capita "
              f"${statistics.median(per_capita):,.2f}, Gini {gini:.4f})")

    def test_decomposition_headlines(self):
        data = self._load("eal_decomposition.json")
        national = data["composite_national"]
        self.assertAlmostEqual(national["buildings"]["sum"],
                               self._sum("EAL_VALB"), delta=1.0)
        self.assertAlmostEqual(national["agriculture"]["sum"],
                               self._sum("EAL_VALA"), delta=1.0)
        self.assertAlmostEqual(national["population_equivalence"]["sum"],
                               self._sum("EAL_VALPE"), delta=1.0)
        self.assertAlmostEqual(national["total"]["sum"],
                               self._sum("EAL_VALT"), delta=1.0)
        self.assertAlmostEqual(national["population_persons"]["sum"],
                               self._sum("EAL_VALP"), delta=1e-6)
        rate = data["population_equivalence_rate"]["composite_national"]
        self.assertAlmostEqual(
            rate["ratio_weighted_total_dollars_over_total_persons"],
            13700000.0, delta=1.0)
        suf = data["composite_suffolk"]
        self.assertAlmostEqual(suf["buildings"]["value"],
                               SUFFOLK_EAL_VALB, delta=0.01)
        self.assertAlmostEqual(suf["agriculture"]["value"],
                               SUFFOLK_EAL_VALA, delta=0.01)
        self.assertAlmostEqual(suf["population_equivalence"]["value"],
                               SUFFOLK_EAL_VALPE, delta=0.01)
        self.assertAlmostEqual(suf["population_persons"]["value"],
                               SUFFOLK_EAL_VALP, delta=1e-9)
        per_hazard = {h["prefix"]: h for h in data["per_hazard"]}
        self.assertEqual(set(per_hazard), set(self.hazard_prefixes))
        self.assertAlmostEqual(per_hazard["IFLD"]["national"]["total"]
                               ["sum"], self._sum("IFLD_EALT"), delta=1.0)
        self.assertAlmostEqual(per_hazard["CFLD"]["national"]["total"]
                               ["sum"], self._sum("CFLD_EALT"), delta=1.0)
        # flood_family under the binding EAL estimand (all 3,232
        # records): the both-observed subset sum (n=588) and the
        # national combined total are DIFFERENT quantities with
        # distinct keys -- pin both exact meanings, recomputed.
        both = [r for r in self.rows
                if to_float(r["IFLD_EALT"]) is not None
                and to_float(r["CFLD_EALT"]) is not None]
        flood = data["flood_family"]
        self.assertEqual(flood["n_all_records"], EXPECTED_ROWS)
        self.assertEqual(flood["n_coastal_published"], len(both))
        self.assertEqual(flood["n_coastal_published_territory_no_score"],
                         EXPECTED_INSUFFICIENT)
        self.assertEqual(
            flood["n_counties_both_flood_hazards_observed"], len(both))
        self.assertAlmostEqual(
            flood["both_observed_subset_ifld_plus_cfld_usd"],
            sum(to_float(r["IFLD_EALT"]) + to_float(r["CFLD_EALT"])
                for r in both), delta=1.0)
        national_combined = sum(
            to_float(r["IFLD_EALT"]) + (to_float(r["CFLD_EALT"]) or 0.0)
            for r in self.rows)
        self.assertAlmostEqual(
            flood["national_combined_flood_eal_usd_per_year"],
            national_combined, delta=1.0)
        self.assertAlmostEqual(
            flood["national_combined_share_of_national_eal_pct"],
            100.0 * national_combined / self._sum("EAL_VALT"),
            delta=1e-9)
        self.assertEqual(flood["suffolk_combined_rank_of_3232"], 33)
        self.assertAlmostEqual(flood["suffolk_combined"],
                               SUFFOLK_IFLD_EALT + SUFFOLK_CFLD_EALT,
                               delta=0.01)
        # Co-occurrence headline: counties with >=2 hazards each >=25%
        # of county EAL (NA hazards excluded, never zero-filled shares).
        count_2plus = 0
        for row in self.rows:
            total = to_float(row["EAL_VALT"])
            if not total:
                continue
            shares = [to_float(row[f"{p}_EALT"]) / total
                      for p in self.hazard_prefixes
                      if to_float(row[f"{p}_EALT"]) is not None]
            if sum(1 for s in shares if s >= 0.25) >= 2:
                count_2plus += 1
        self.assertEqual(data["cooccurrence"]["n_counties_2plus"],
                         count_2plus)
        print(f"\n[qa] eal_decomposition.json headlines verified vs CSV "
              f"(persons {self._sum('EAL_VALP'):,.1f}/yr, "
              f"2+ dominant hazards in {count_2plus} counties)")

    def test_sensitivity_json_if_present(self):
        candidates = sorted(ANALYSIS_DIR.glob("*sensitiv*.json"))
        if not candidates:
            self.skipTest("no analysis/*sensitiv*.json yet "
                          "(sensitivity analysis not landed; the "
                          "scored-only sensitivity block inside "
                          "normalization.json is covered above)")
        # Schema pinned 2026-12-23 round 3 (analysis/sensitivity.json):
        # views.<view>.{n,suffolk_value,suffolk_rank,median} +
        # suffolk.ranks_by_view + metadata.verification.
        data = json.loads(candidates[0].read_text(encoding="utf-8"))
        self.assertEqual(data["metadata"]["rows"], EXPECTED_ROWS)
        self.assertEqual(data["metadata"]["scored_counties"],
                         EXPECTED_SCORED)
        self.assertAlmostEqual(
            data["metadata"]["verification"]
                ["component_sum_vs_eal_valt_max_abs_diff_usd"],
            10.060578227043152, delta=1e-6)
        self.assertAlmostEqual(
            data["metadata"]["verification"]["implied_vsl_median_usd"],
            13700000.0, delta=1.0)
        row = self.by_fips[SUFFOLK_FIPS]

        def rank_of(values, target):
            return 1 + sum(1 for v in values if v > target)

        views = data["views"]
        scored = [r for r in self.rows
                  if to_float(r["RISK_SCORE"]) is not None]
        self.assertEqual(views["composite_score"]["n"], EXPECTED_SCORED)
        self.assertAlmostEqual(views["composite_score"]["suffolk_value"],
                               SUFFOLK_RISK_SCORE, delta=1e-9)
        self.assertEqual(views["composite_score"]["suffolk_rank"],
                         rank_of([to_float(r["RISK_SCORE"]) for r in scored],
                                 SUFFOLK_RISK_SCORE))
        self.assertEqual(views["eal_total"]["n"], EXPECTED_ROWS)
        self.assertAlmostEqual(views["eal_total"]["suffolk_value"],
                               SUFFOLK_EAL_VALT, delta=0.01)
        self.assertEqual(views["eal_total"]["suffolk_rank"], 68)
        per_capita = to_float(row["EAL_VALT"]) / int(row["POPULATION"])
        self.assertAlmostEqual(views["eal_per_capita"]["suffolk_value"],
                               per_capita, delta=1e-6)
        self.assertEqual(views["eal_per_capita"]["suffolk_rank"], 3129)
        # Combined flood EAL, recomputed under the binding EAL estimand
        # (methodology_round4 sections 0-1): all 3,232 records. Inland
        # EAL is published everywhere; coastal EAL is published for 588
        # records (500 scored + all 88 territory counties, which lack
        # SOVI/RESL/RISK_SCORE only); the remaining 2,644 are coastal
        # "Not Applicable" (structural absence, no coastal component).
        # Complete-case (588 with coastal EAL) stays a sensitivity view.
        suf_flood = SUFFOLK_IFLD_EALT + SUFFOLK_CFLD_EALT
        all_vals = [to_float(r["IFLD_EALT"])
                    + (to_float(r["CFLD_EALT"]) or 0.0) for r in self.rows]
        self.assertEqual(len(all_vals), EXPECTED_ROWS)
        self.assertEqual(rank_of(all_vals, suf_flood), 33)
        combined_view = _combined_flood_entry(views, "views")
        self.assertEqual(combined_view["n"], EXPECTED_ROWS)
        self.assertAlmostEqual(combined_view["suffolk_value"],
                               suf_flood, delta=0.01)
        self.assertEqual(combined_view["suffolk_rank"],
                         rank_of(all_vals, suf_flood))
        both = [r for r in self.rows
                if to_float(r["CFLD_EALT"]) is not None]
        self.assertEqual(views["flood_eal_complete_case"]["n"], len(both))
        self.assertEqual(
            views["flood_eal_complete_case"]["suffolk_rank"],
            rank_of([to_float(r["IFLD_EALT"]) + to_float(r["CFLD_EALT"])
                     for r in both], suf_flood))
        suf = data["suffolk"]
        self.assertEqual(suf["coastal_score_n"], 500)
        self.assertEqual(suf["coastal_score_rank_of_500"], 8)
        self.assertEqual(suf["ranks_by_view"]["coastal_flood_eal"]["rank"],
                         4)
        self.assertEqual(suf["ranks_by_view"]["coastal_flood_eal"]
                         ["of_n"], 588)
        self.assertEqual(suf["ranks_by_view"]["inland_flood_eal"]["rank"],
                         SUFFOLK_IFLD_EAL_RANK)
        print(f"\n[qa] sensitivity.json headlines verified vs CSV "
              f"(Suffolk combined-flood rank "
              f"#{combined_view['suffolk_rank']}/{combined_view['n']} "
              "all-record EAL estimand, "
              f"#{views['flood_eal_complete_case']['suffolk_rank']}/588 "
              "complete-case)")


class TestRound4PublishableGuards(unittest.TestCase):
    """Red-team round-3 N3-8 + acceptance conditions 1/3/5: cross-surface
    consistency guards that round 3 lacked. Publishable surfaces are
    README.md, analysis/*.md, content/*.md (review/ and tests/ history
    are excluded -- they legitimately quote the losing forms)."""

    # Exact FEMA attribution (review/methodology_fixes.md section 9),
    # checked as three fragments so string concatenation line-breaks in
    # source do not matter.
    ATTRIBUTION_FRAGMENTS = (
        "This product uses the Federal Emergency Management Agency's "
        "National Risk Index dataset API or downloadable datasets but is "
        "not endorsed by FEMA",
        "The Federal Government or FEMA cannot vouch for the data or "
        "analyses derived from these data",
        "after the data have been retrieved from the Agency's "
        "website(s)",
    )

    @staticmethod
    def _normalized(text):
        # Drop quote characters (concatenated literals) and collapse
        # whitespace, so a phrase split across source lines still
        # matches. Applied to both source and expected fragments.
        return re.sub(r"\s+", " ",
                      text.replace('"', " ").replace("'", "'"))

    def test_exact_attribution_in_chart_generating_scripts(self):
        """Every script that savefig()s a chart/map (scripts/ + analysis/,
        discovered dynamically) must carry the exact FEMA attribution
        wording -- a paraphrase ("not endorsed by FEMA") fails. The
        known four chart scripts are pinned so discovery cannot shrink
        silently if a savefig call is renamed away."""
        chart_scripts = [p for p in _pipeline_python_files()
                         if "savefig" in p.read_text(
                             encoding="utf-8", errors="replace")]
        names = {p.name for p in chart_scripts}
        for expected in ("make_charts.py", "make_hero_maps.py",
                         "normalization_analysis.py",
                         "sensitivity_analysis.py"):
            self.assertIn(expected, names,
                          f"{expected} no longer discovered as a "
                          "chart-generating script (savefig missing?)")
        failures = []
        for path in chart_scripts:
            text = self._normalized(path.read_text(
                encoding="utf-8", errors="replace"))
            for fragment in self.ATTRIBUTION_FRAGMENTS:
                if self._normalized(fragment) not in text:
                    failures.append((path.name, fragment[:60] + "..."))
        self.assertEqual(failures, [],
                         "chart-generating scripts missing exact FEMA "
                         f"attribution fragments: {failures}")

    def test_combined_flood_convention_string_consistent(self):
        """Binding EAL estimand (methodology_round4 sections 0-1):
        Suffolk combined-flood EAL rank is "#33 of 3,232" over ALL
        records -- the 88 territory counties have published coastal
        flood EAL and lack SOVI/RESL/RISK_SCORE only. The canonical
        string is required verbatim in README, sensitivity findings,
        the Suffolk case study, and every content draft (pinned by
        name so a surface cannot silently drop the denominator).

        "#33 of 3,144" (scored universe) survives ONLY as a clearly
        labelled robustness check. Pragmatic rule (documented choice):
        banned outright in content drafts (publishable copy carries
        the headline estimand, not the robustness variant); on README,
        analysis/*.md, and docs/*.md each occurrence must sit under a
        heading containing "robustness" or carry an explicit
        robustness / scored-universe-check label within 260 chars
        before or 160 chars after it. A bare "sensitivity" mention
        nearby (e.g. the complete-case check) does not qualify."""
        surfaces = ([PROJECT_ROOT / "README.md"]
                    + sorted(ANALYSIS_DIR.glob("*.md"))
                    + sorted((PROJECT_ROOT / "content").glob("*.md"))
                    + sorted((PROJECT_ROOT / "docs").glob("*.md")))
        scored_form = re.compile(r"#\s*33\s*(?:of|/)\s*3,?144\b")
        robustness_label = re.compile(
            r"robustness|scored[- ]universe\s+"
            r"(?:check|robustness|sensitivity|comparison)|"
            r"alternative[- ]universe|universe[- ]sensitivity",
            re.IGNORECASE)
        hits = []
        for path in surfaces:
            rel = str(path.relative_to(PROJECT_ROOT))
            in_content = rel.startswith("content/")
            # Split into heading sections so a robustness heading
            # labels everything under it; collapse line breaks inside
            # each section so a wrapped "#33 of\n3,144" is caught.
            heading = ""
            section_lines = []

            def scan(heading, lines):
                text = re.sub(r"\s+", " ", "\n".join(lines))
                for match in scored_form.finditer(text):
                    if in_content:
                        allowed = False
                    elif "robustness" in heading.lower():
                        allowed = True
                    else:
                        window = text[max(0, match.start() - 260):
                                      match.end() + 160]
                        allowed = bool(robustness_label.search(window))
                    if not allowed:
                        start = max(0, match.start() - 60)
                        hits.append((rel, text[start:match.end() + 40]))

            for line in path.read_text(
                    encoding="utf-8", errors="replace").splitlines():
                if re.match(r"#{1,6}\s", line):
                    scan(heading, section_lines)
                    heading, section_lines = line, [line]
                else:
                    section_lines.append(line)
            scan(heading, section_lines)
        self.assertEqual(
            hits[:10], [],
            f"'#33 of 3,144' outside a clearly labelled robustness "
            f"context (banned outright in content/) on publishable "
            f"surfaces ({len(hits)}), first: {hits[:10]}")
        for rel in ("README.md", "analysis/suffolk_case_study.md",
                    "analysis/sensitivity_findings.md",
                    "content/github_release_notes.md",
                    "content/linkedin_post.md",
                    "content/medium_article.md",
                    "content/storymaps_outline.md"):
            text = re.sub(r"\s+", " ", (PROJECT_ROOT / rel).read_text(
                encoding="utf-8", errors="replace"))
            self.assertIn("#33 of 3,232", text,
                          f"{rel} does not carry the canonical "
                          "combined-flood string '#33 of 3,232' "
                          "(all-record EAL estimand)")

    def test_no_false_territory_coastal_unknown_or_flood_lower_bound(self):
        """The falsified rationale must not survive anywhere publishable
        (methodology_round4 section 0): territory coastal-flood EAL is
        PUBLISHED (588 records incl. all 88 territories), so no surface
        may call the coastal EAL/component (or combined flood loss)
        "unknown", and the national combined flood total ($66.3B/yr =
        43.1% of all-record EAL) is a total, not a "lower bound" /
        "at least" figure. Surfaces: README, content/, analysis/*.md,
        docs/. A general "unknown is never zero" principle with no
        coastal/flood subject, an explicitly negated correction ("not
        unknown", "false claim", "not a lower bound"), and non-flood
        lower bounds (e.g.
        co-occurrence counts in eal_decomposition.md) remain allowed."""
        surfaces = ([PROJECT_ROOT / "README.md"]
                    + sorted(ANALYSIS_DIR.glob("*.md"))
                    + sorted((PROJECT_ROOT / "content").glob("*.md"))
                    + sorted((PROJECT_ROOT / "docs").glob("*.md")))
        unknown_patterns = [
            re.compile(r"coastal(?:-flood| flood)?\s+"
                       r"(?:eal|component|flood eal|flood component)"
                       r"[^.;]{0,140}?\bunknown\b"),
            re.compile(r"combined[- ]flood[^.;]{0,80}?\bunknown\b"),
            re.compile(r"\bflood loss is unknown\b"),
        ]
        negation = re.compile(
            r"\bnot unknown\b|\bnever unknown\b|n't unknown\b|"
            r"\bfalse\b|\bincorrect\b")
        hits = []
        for path in surfaces:
            rel = str(path.relative_to(PROJECT_ROOT))
            text = re.sub(r"\s+", " ", path.read_text(
                encoding="utf-8", errors="replace")).lower()
            for pattern in unknown_patterns:
                for match in pattern.finditer(text):
                    if negation.search(match.group(0)):
                        continue  # explicit correction, not the claim
                    start = max(0, match.start() - 60)
                    hits.append((rel, text[start:match.end() + 40]))
            # Flood-total lower-bound phrasing, sentence by sentence so
            # legitimate non-flood lower bounds do not false-positive.
            for sentence in re.split(r"(?<=[.;])\s+", text):
                # Explicitly negated correction ("not a lower bound")
                # is the fix, not the defect: strip it before checking.
                sentence = re.sub(
                    r"\b(?:not|never|no longer|isn't|is not)\s+"
                    r"(?:a\s+)?lower bound\b", "", sentence)
                if "lower bound" in sentence and re.search(
                        r"flood|coastal|66\.3", sentence):
                    hits.append((rel, sentence[:200]))
                if re.search(r"at least\s+\$?\s*66\.3|"
                             r"at least\s+43\.1\s*%", sentence):
                    hits.append((rel, sentence[:200]))
        self.assertEqual(
            hits[:10], [],
            f"false territory-coastal-unknown / flood lower-bound "
            f"phrasing still on publishable surfaces ({len(hits)}), "
            f"first: {hits[:10]}")

    def test_combined_flood_rank_33_of_3232_in_analysis_json(self):
        """The 33 / 3,232 EAL estimand pinned in the machine-readable
        layer, not just prose: sensitivity.json (combined-flood view,
        flood_scope, ranks_by_view) and suffolk.json (publishable +
        audit sections). That 33 is the CORRECT rank over all 3,232
        records is recomputed from the raw CSV in
        TestRound3AnalysisJsonHeadlines.test_sensitivity_json_if_present."""
        sens = json.loads((ANALYSIS_DIR / "sensitivity.json")
                          .read_text(encoding="utf-8"))
        view = _combined_flood_entry(sens["views"], "views")
        self.assertEqual(view["suffolk_rank"], 33)
        self.assertEqual(view["n"], 3232)
        self.assertEqual(sens["flood_scope"]
                         ["suffolk_combined_flood_rank"], 33)
        self.assertEqual(sens["flood_scope"]
                         ["suffolk_combined_flood_rank_denominator_n"],
                         3232)
        by_view = _combined_flood_entry(
            sens["suffolk"]["ranks_by_view"], "suffolk.ranks_by_view")
        self.assertEqual(by_view["rank"], 33)
        self.assertEqual(by_view["of_n"], 3232)
        suffolk = json.loads((ANALYSIS_DIR / "suffolk.json")
                             .read_text(encoding="utf-8"))
        for section in ("publishable_rounded", "audit_raw_values"):
            focus = suffolk[section]["flood_focus"]
            self.assertEqual(focus["combined_national_rank"], 33,
                             f"suffolk.json {section} combined rank")
            self.assertEqual(
                focus["combined_national_rank_denominator_n"], 3232,
                f"suffolk.json {section} combined denominator")

    # Full exact FEMA non-endorsement attribution (both sentences),
    # whitespace-normalized so line wrapping does not matter.
    EXACT_ATTRIBUTION = (
        "This product uses the Federal Emergency Management Agency's "
        "National Risk Index dataset API or downloadable datasets but is "
        "not endorsed by FEMA. The Federal Government or FEMA cannot "
        "vouch for the data or analyses derived from these data after "
        "the data have been retrieved from the Agency's website(s).")

    def test_exact_attribution_in_readme_methodology_content(self):
        """Exact FEMA non-endorsement phrase verbatim in README.md,
        docs/methodology.md, and every content draft (pinned by name).
        A paraphrase, a truncated first sentence, or attribution only
        in a checklist/build-notes section of a draft still counts as
        present text here -- placement is a human/red-team check; this
        guard proves the exact wording exists on each surface."""
        expected = self._normalized(self.EXACT_ATTRIBUTION)
        failures = []
        for rel in ("README.md", "docs/methodology.md",
                    "content/github_release_notes.md",
                    "content/linkedin_post.md",
                    "content/medium_article.md",
                    "content/storymaps_outline.md"):
            text = self._normalized((PROJECT_ROOT / rel).read_text(
                encoding="utf-8", errors="replace"))
            if expected not in text:
                failures.append(rel)
        self.assertEqual(failures, [],
                         "exact FEMA attribution phrase missing from: "
                         f"{failures}")

    def test_no_slot_placeholders_anywhere_in_content(self):
        """Absolute ban: no "[slot:" placeholder (incl. the "*[slot:"
        italic form) anywhere under content/, checklist and
        build-notes sections included -- unlike the publishable-text
        placeholder guard below, there is no internal-section
        exemption for slot markers."""
        hits = []
        for path in sorted((PROJECT_ROOT / "content").rglob("*")):
            if not path.is_file():
                continue
            text = path.read_text(encoding="utf-8", errors="replace")
            for i, line in enumerate(text.splitlines(), 1):
                if re.search(r"\[slot\s*:", line, re.IGNORECASE):
                    hits.append((str(path.relative_to(PROJECT_ROOT)), i,
                                 line.strip()[:160]))
        self.assertEqual(hits, [],
                         f"'[slot:' placeholders remain in content/: "
                         f"{hits}")

    def test_no_placeholders_in_content_publishable_text(self):
        """Round-3 condition 5: no "[slot", "to be added", "to be
        completed", etc. in text that will be posted. Checklist /
        build-notes sections and "- [ ]" checklist lines are internal
        and excluded; everything else in content/*.md is treated as
        publishable draft text and must be placeholder-free."""
        patterns = [
            r"\[slot", r"to be added", r"to be completed",
            r"to be confirmed", r"links? to be", r"\[link",
            r"\bTODO\b", r"\bTBD\b", r"\bplaceholder", r"\blorem\b",
        ]
        combined = re.compile("|".join(patterns), re.IGNORECASE)
        hits = []
        for path in sorted((PROJECT_ROOT / "content").glob("*.md")):
            skip_level = None
            for i, line in enumerate(path.read_text(
                    encoding="utf-8", errors="replace").splitlines(), 1):
                heading = re.match(r"^(#{1,6})\s+(.*)", line)
                if heading:
                    level = len(heading.group(1))
                    if skip_level is not None and level <= skip_level:
                        skip_level = None
                    if re.search(r"checklist|build notes",
                                 heading.group(2), re.IGNORECASE):
                        skip_level = level
                        continue
                if skip_level is not None:
                    continue
                if re.match(r"\s*-\s*\[ \]", line):
                    continue  # checklist item, not posted text
                if combined.search(line):
                    hits.append((path.name, i, line.strip()[:160]))
        self.assertEqual(hits[:10], [],
                         f"placeholders remain in content publishable "
                         f"text ({len(hits)} lines), first: {hits[:10]}")


# ---------------------------------------------------------------------------
# Round 5: R5-2 double-rounding regression (review/red_team_round5.md).
# counties.json used to store scores at 2 dp; the app/charts then rounded
# that intermediate half-up to 1 dp for display, so 2,817 of 57,314 scores
# displayed one tenth above direct half-up rounding from the raw CSV
# (Suffolk tornado 74.7455... -> 74.75 stored -> 74.8 shown, vs 74.7
# direct). The 42 pre-existing tests could not catch it because their
# score tolerance was half a 2-dp unit. These tests are coded to the
# corrected end state and fail loudly until the pipeline stores scores
# at sufficient precision and display-rounds once, from source values.
# ---------------------------------------------------------------------------

# Every score field in counties.json -> its raw CSV column. 4 overall +
# 18 hazard scores = 22 fields; 57,314 populated values in NRI v1.20.
OVERALL_SCORE_FIELDS = {
    "riskScore": "RISK_SCORE",
    "ealScore": "EAL_SCORE",
    "soviScore": "SOVI_SCORE",
    "reslScore": "RESL_SCORE",
}
EXPECTED_SCORE_VALUES = 57314
# Suffolk raw CSV values pinned for the R5-2 cross-surface check.
SUFFOLK_TRND_RISKS = "74.745547073791357"   # displays 74.7, never 74.8
SUFFOLK_RESL_SCORE = "94.052162849872772"   # displays 94.1


def _half_up_1dp(value):
    """Decimal ROUND_HALF_UP to 1 dp, as the app's fmtScore / charts'
    score_str must behave. Accepts a raw CSV string (exact source text,
    no float detour) or a stored JSON number (via repr, the shortest
    string that round-trips -- i.e. what was written to the file)."""
    text = value if isinstance(value, str) else repr(value)
    return Decimal(text.strip()).quantize(Decimal("0.1"),
                                           rounding=ROUND_HALF_UP)


class TestRound5NoDoubleRounding(ProcessedBase):
    def _score_cells(self):
        """Yield (fips, label, raw_csv_text_or_None, stored_json_value)
        for every score field of every county."""
        for row in self.rows:
            fips = row["STCOFIPS"]
            rec = self.proc_by_fips[fips][0]
            for field, column in OVERALL_SCORE_FIELDS.items():
                raw = (row.get(column) or "").strip()
                yield fips, field, raw or None, rec["overall"][field]
            for prefix in self.hazard_prefixes:
                raw = (row.get(f"{prefix}_RISKS") or "").strip()
                yield (fips, f"{prefix.lower()}.score", raw or None,
                       rec["hazards"][prefix.lower()]["score"])

    def test_stored_scores_retain_at_least_4dp_precision(self):
        """No score in counties.json may be pre-rounded coarser than
        4 dp: every stored value lies within half a 4-dp unit
        (0.00005) of the raw CSV value. The old 2-dp storage violates
        this for ~all values (Suffolk tornado stored 74.75 vs raw
        74.745547..., off by 0.0045). CSV blank <=> JSON null, as
        everywhere else. Aggregated so one failure shows the scale."""
        violations = []
        checked = nulls = off_2dp_grid = 0
        worst = (0.0, None)
        for fips, label, raw, stored in self._score_cells():
            if raw is None:
                nulls += 1
                if stored is not None:
                    violations.append((fips, label, "csv blank", stored))
                continue
            checked += 1
            if stored is None:
                violations.append((fips, label, raw, None))
                continue
            diff = abs(stored - float(raw))
            if worst[1] is None or diff > worst[0]:
                worst = (diff, (fips, label, raw, stored))
            if round(stored, 2) != stored:
                off_2dp_grid += 1
            if diff > SCORE_TOL:
                violations.append((fips, label, raw, stored))
        self.assertEqual(checked, EXPECTED_SCORE_VALUES,
                         f"populated score values {checked}, pinned "
                         f"{EXPECTED_SCORE_VALUES} (22 fields x counties)")
        self.assertEqual(
            violations[:10], [],
            f"{len(violations)} of {checked} stored scores deviate from "
            f"the raw CSV by more than half a 4-dp unit ({SCORE_TOL}) -- "
            "scores are pre-rounded (R5-2 double rounding). Worst: "
            f"{worst[1]} off by {worst[0]:.6f}. First: {violations[:10]}")
        # Belt and braces: a genuinely >= 4-dp dataset cannot sit
        # entirely on the 2-dp grid (the R5-2 dataset did: 0 of 57,314
        # values off-grid). Legitimate on-grid values (0.0, 100.0, ...)
        # are fine individually; the population must not be all-grid.
        self.assertGreater(off_2dp_grid, 0,
                           "every stored score lies on the 2-dp grid -- "
                           "dataset is still pre-rounded to 2 dp (R5-2)")
        print(f"\n[qa] R5-2 precision: {checked:,} scores within "
              f"{SCORE_TOL} of raw CSV ({nulls:,} null), "
              f"{off_2dp_grid:,} off the 2-dp grid, worst diff "
              f"{worst[0]:.2e} at {worst[1]}")

    def test_display_rounding_stored_scores_matches_direct_from_csv(self):
        """THE R5-2 acceptance test: for every score field and county,
        half-up rounding the STORED value to 1 dp (what the app and
        charts display) must equal half-up rounding the RAW CSV value
        to 1 dp (the source of truth). Round once, from source. Under
        the old 2-dp storage this fails for exactly 2,817 values; it
        also fails for exactly-4-dp storage (7 values sit just below
        an x.x5 boundary and 4-dp rounding pushes them onto it), so
        passing requires >= 5 dp / full precision in this dataset."""
        mismatches = []
        checked = 0
        for fips, label, raw, stored in self._score_cells():
            if raw is None:
                continue
            checked += 1
            if stored is None:
                mismatches.append((fips, label, raw, None,
                                   str(_half_up_1dp(raw)), None))
                continue
            direct = _half_up_1dp(raw)
            displayed = _half_up_1dp(stored)
            if displayed != direct:
                mismatches.append((fips, label, raw, stored,
                                   str(direct), str(displayed)))
        self.assertEqual(checked, EXPECTED_SCORE_VALUES)
        self.assertEqual(
            mismatches[:10], [],
            f"{len(mismatches)} of {checked} displayed scores differ "
            "from direct half-up rounding of the raw CSV (R5-2 double "
            "rounding: stored value was rounded before display). "
            f"First (fips, field, raw, stored, direct, displayed): "
            f"{mismatches[:10]}")
        print(f"\n[qa] R5-2 display: half-up(stored, 1dp) == "
              f"half-up(raw CSV, 1dp) for all {checked:,} scores")

    def test_suffolk_tornado_and_resl_display_pinned(self):
        """The two cross-surface numbers R5-2 was caught on, pinned at
        every step: raw CSV text, stored precision, and 1-dp display
        via both routes. Tornado must read 74.7 (not the double-rounded
        74.8); RESL must read 94.1."""
        row = self.by_fips[SUFFOLK_FIPS]
        rec = self.proc_by_fips[SUFFOLK_FIPS][0]
        self.assertEqual(row["TRND_RISKS"], SUFFOLK_TRND_RISKS)
        self.assertEqual(row["RESL_SCORE"], SUFFOLK_RESL_SCORE)

        tornado = rec["hazards"]["trnd"]["score"]
        self.assertAlmostEqual(tornado, float(SUFFOLK_TRND_RISKS),
                               delta=SCORE_TOL)
        self.assertNotEqual(tornado, 74.75,
                            "Suffolk tornado still stored at 2 dp (74.75)")
        self.assertEqual(_half_up_1dp(SUFFOLK_TRND_RISKS), Decimal("74.7"))
        self.assertEqual(_half_up_1dp(tornado), Decimal("74.7"),
                         f"Suffolk tornado displays "
                         f"{_half_up_1dp(tornado)} from stored {tornado}, "
                         "must be 74.7 (74.8 = R5-2 double rounding)")

        resl = rec["overall"]["reslScore"]
        self.assertAlmostEqual(resl, float(SUFFOLK_RESL_SCORE),
                               delta=SCORE_TOL)
        self.assertEqual(_half_up_1dp(SUFFOLK_RESL_SCORE), Decimal("94.1"))
        self.assertEqual(_half_up_1dp(resl), Decimal("94.1"),
                         f"Suffolk RESL displays {_half_up_1dp(resl)} "
                         f"from stored {resl}, must be 94.1")
        print(f"\n[qa] R5-2 Suffolk pins: tornado stored={tornado} "
              f"-> 74.7, RESL stored={resl} -> 94.1")


if __name__ == "__main__":
    unittest.main(verbosity=2)
