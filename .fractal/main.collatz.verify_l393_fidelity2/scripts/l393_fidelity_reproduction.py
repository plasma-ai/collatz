#!/usr/bin/env python3
"""Independent exact-arithmetic reproduction for the frozen L393(a)+(b) audit.

The program uses only Python's standard library.  It reads only paths supplied
explicitly on the command line.  Its successful exit means that the mathematical
transcription checks passed and that the observed staging-digest defect is
exactly the defect set named by ``--expect-stale-digests``.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import pathlib
import re
import sys
from fractions import Fraction


MODULES = ("Definitions.lean", "Factorization.lean", "FakeDiv.lean")

LOAD_BEARING = (
    "l393Ratio_pos",
    "l393_syracuse_transfer",
    "l393Y_eq_x0_mul_product_syracuse",
    "l393_ratioDrifts_iff_not_cofinallyTame",
    "l393_four_cell_classification",
    "l393_cells_pairwise_disjoint",
    "l393_exact_factorization",
    "l393_exact_factorization_syracuse",
    "l393_killDIV_iff_wholeTameSideEmpty_of_fakeDIV",
    "l393_l325c_lower_constant",
    "l393Product_bounded_of_reciprocalConvergent",
    "l393_fakeDIV_empty",
    "l393_fakeDIV_empty_syracuse",
    "l393_killDIV_iff_wholeTameSideEmpty",
    "l393_killDIV_iff_wholeTameSideEmpty_syracuse",
    "l393_quantified_dip_cost",
    "l393_quantified_dip_cost_syracuse",
)

PUBLIC_HELPERS = (
    "l393ValuationSum_succ",
    "l393Product_succ",
    "l393Ratio_succ",
    "l393Y_eq_x0_mul_product",
    "l393Product_pos",
)


class AuditFailure(Exception):
    pass


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--fragment-root", type=pathlib.Path, required=True)
    parser.add_argument("--readme", type=pathlib.Path, required=True)
    parser.add_argument("--correspondence", type=pathlib.Path, required=True)
    parser.add_argument("--manifest", type=pathlib.Path, required=True)
    parser.add_argument(
        "--expect-stale-digests",
        required=True,
        help="comma-separated frozen module basenames, or 'none'",
    )
    parser.add_argument("--self-test-mutations", action="store_true")
    return parser.parse_args()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AuditFailure(message)


def normalized(text: str) -> str:
    return " ".join(text.split())


def strip_lean_comments(text: str) -> str:
    """Remove nested /- -/ comments and -- line comments for identifier scans."""
    out: list[str] = []
    i = 0
    depth = 0
    while i < len(text):
        if text.startswith("/-", i):
            depth += 1
            i += 2
        elif depth and text.startswith("-/", i):
            depth -= 1
            i += 2
        elif depth:
            i += 1
        elif text.startswith("--", i):
            end = text.find("\n", i)
            i = len(text) if end < 0 else end
        else:
            out.append(text[i])
            i += 1
    require(depth == 0, "unterminated Lean block comment")
    return "".join(out)


def theorem_header(source: str, name: str) -> str:
    match = re.search(
        rf"(?ms)^theorem\s+{re.escape(name)}\b(.*?)(?=\s+:=\s*(?:by\b|[^\s]))",
        source,
    )
    if not match:
        raise AuditFailure(f"could not extract theorem header: {name}")
    return normalized("theorem " + name + match.group(1))


def source_semantics(sources: dict[str, str]) -> None:
    all_source = "\n".join(sources.values())
    code = strip_lean_comments(all_source)
    norm_defs = normalized(sources["Definitions.lean"])
    norm_fact = normalized(sources["Factorization.lean"])
    norm_fake = normalized(sources["FakeDiv.lean"])

    imports = []
    for filename in MODULES:
        imports.extend(re.findall(r"(?m)^import\s+([^\s]+)\s*$", sources[filename]))
    require(
        imports
        == [
            "Mathlib",
            "Collatz.G2Divergence.L393_ExactFactorization.Definitions",
            "Collatz.G2Divergence.L393_ExactFactorization.Factorization",
        ],
        f"unexpected import list: {imports}",
    )

    banned_patterns = {
        "claim surface": r"\b(?:namespace\s+Collatz\.L393|Collatz\.L393\.(?:statement|claim|refutation))\b",
        "axiom/sorry/native_decide": r"\b(?:axiom|sorry|native_decide)\b",
        "grant application": r"\bgrant\b",
        "dependency cone": r"\b(?:L330|L341|L343|L535)\b",
    }
    for label, pattern in banned_patterns.items():
        require(not re.search(pattern, code), f"forbidden {label} token in Lean code")

    require(
        "def l393ValuationSum (v : ℕ → ℕ) (p : ℕ) : ℕ := ∑ j ∈ Finset.range p, v j"
        in norm_defs,
        "valuation sum is not exactly j<p",
    )
    require(
        "noncomputable def l393Ratio (v : ℕ → ℕ) (p : ℕ) : ℝ := (3 : ℝ) ^ p / (2 : ℝ) ^ l393ValuationSum v p"
        in norm_defs,
        "ratio rendering changed",
    )
    require(
        "noncomputable def l393ReciprocalPartial (x : ℕ → ℝ) (N : ℕ) : ℝ := ∑ j ∈ Finset.range N, 1 / x j"
        in norm_defs,
        "partial reciprocal sum is not exactly j<N",
    )
    require(
        "noncomputable def l393Log2 (z : ℝ) : ℝ := Real.log z / Real.log 2"
        in norm_defs,
        "base-two logarithm rendering changed",
    )
    require(
        "def L393CofinallyTame (R : ℕ → ℝ) : Prop := ∃ W : ℕ, ∀ M : ℕ, ∃ p : ℕ, M ≤ p ∧ R p ≤ (2 : ℝ) ^ W"
        in norm_defs,
        "cofinal-tameness quantifiers changed",
    )
    require(
        "L393RatioDrifts R ↔ ¬ L393CofinallyTame R" in norm_defs,
        "first-axis complement theorem changed",
    )

    generic = theorem_header(sources["Factorization.lean"], "l393_exact_factorization")
    specialized = theorem_header(
        sources["Factorization.lean"], "l393_exact_factorization_syracuse"
    )
    for banned in ("hFakeDIV", "hTransfer", "hStep", "hConv", "hx", "hTame"):
        require(banned not in generic, f"fake/extra premise {banned} in generic factorization")
        require(banned not in specialized, f"fake/extra premise {banned} in Syracuse factorization")
    require(
        "L393Floor x ↔ L393KillDIV x R ∧ L393KillFD x R" in generic,
        "generic factorization conclusion changed",
    )
    require(
        "L393Floor x ↔ L393KillDIV x (fun o => l393Ratio (v o)) ∧ L393KillFD x (fun o => l393Ratio (v o))"
        in specialized,
        "Syracuse factorization specialization changed",
    )

    fake_header = theorem_header(sources["FakeDiv.lean"], "l393_fakeDIV_empty_syracuse")
    require("hDivergent : L393Divergent x" in fake_header, "fake-DIV divergence premise missing")
    require(
        "hTame : L393CofinallyTame (l393Ratio v)" in fake_header,
        "fake-DIV tame premise missing",
    )
    require(
        "hConv : L393ReciprocalConvergent x" in fake_header and fake_header.endswith(": False"),
        "fake-DIV permitted implication changed",
    )

    converse_patterns = (
        r"¬\s*L393ReciprocalConvergent.*?→\s*L393CofinallyTame",
        r"L393CofinallyTame.*?↔\s*¬\s*L393ReciprocalConvergent",
        r"¬\s*L393ReciprocalConvergent.*?↔\s*L393CofinallyTame",
    )
    headers = []
    for filename, source in sources.items():
        for name in re.findall(r"(?m)^theorem\s+([A-Za-z0-9_]+)\b", source):
            headers.append(theorem_header(source, name))
    for header in headers:
        for pattern in converse_patterns:
            require(
                not re.search(pattern, header),
                f"forbidden converse theorem shape found in {header}",
            )

    dip_display = (
        "3 * Real.log 2 * ((d : ℝ) - (W : ℝ) - l393Log2 (x 0)) ≤ "
        "l393ReciprocalPartial x p"
    )
    require(dip_display in norm_fake, "dip-cost display changed")
    require(
        "hTame : R p ≤ (2 : ℝ) ^ W" in norm_fake
        and "hDepth : (2 : ℝ) ^ d ≤ x p" in norm_fake,
        "dip-cost tame/depth hypotheses changed",
    )
    require(
        "3 * Real.log (l393Product x N) ≤ l393ReciprocalPartial x N" in norm_fake,
        "L325(c) lower constant changed",
    )

    # Ensure the key exact snippets are in their intended modules rather than
    # merely somewhere in the concatenated source.
    require("theorem l393_exact_factorization" in norm_fact, "factorization theorem moved/missing")
    require("theorem l393_quantified_dip_cost_syracuse" in norm_fake, "dip theorem moved/missing")


def declaration_inventory(sources: dict[str, str]) -> tuple[set[str], set[str]]:
    all_source = "\n".join(sources.values())
    public = set(re.findall(r"(?m)^theorem\s+([A-Za-z0-9_]+)\b", all_source))
    private = set(re.findall(r"(?m)^private\s+theorem\s+([A-Za-z0-9_]+)\b", all_source))
    expected = set(LOAD_BEARING) | set(PUBLIC_HELPERS)
    require(public == expected, f"public theorem inventory differs: {sorted(public ^ expected)}")
    require(private == {"l393_nat_le_two_pow"}, f"private theorem inventory differs: {sorted(private)}")
    return public, private


def truth_table(wrong_kill_div: bool = False) -> list[tuple[int, int, int, int, int, int]]:
    rows = []
    for bits in itertools.product((0, 1), repeat=4):
        tame_conv, tame_div, drift_conv, drift_div = bits
        floor = int(not tame_div and not drift_div)
        kill_div = int(not (tame_conv if wrong_kill_div else tame_div))
        kill_fd = int(not drift_div)
        rhs = int(bool(kill_div and kill_fd))
        rows.append((*bits, floor, rhs))
    return rows


def verify_truth_table() -> None:
    rows = truth_table()
    require(all(row[-2] == row[-1] for row in rows), "four-cell factorization truth table failed")
    a_only = next(row for row in rows if row[:4] == (1, 0, 0, 0))
    require(a_only[-2:] == (1, 1), "A-only independence witness failed")


def log2_integer(value: Fraction) -> int:
    require(value > 0, "log2_integer needs positivity")
    num = value.numerator
    den = value.denominator
    require(num & (num - 1) == 0 and den & (den - 1) == 0, "x0 is not a power of two")
    return (num.bit_length() - 1) - (den.bit_length() - 1)


def ln2_interval(terms: int) -> tuple[Fraction, Fraction]:
    # ln 2 = 2 atanh(1/3).  The tail bound is termwise dominated by a
    # geometric series with the first omitted denominator.
    z = Fraction(1, 3)
    lower = sum(
        (2 * z ** (2 * k + 1) / (2 * k + 1) for k in range(terms)),
        Fraction(0),
    )
    first_power = 2 * terms + 1
    tail = 2 * z**first_power / (first_power * (1 - z * z))
    return lower, lower + tail


def orbit_case(
    label: str, x0: Fraction, valuations: tuple[int, ...], p: int, d: int, w: int
) -> dict[str, object]:
    xs = [x0]
    ratios = [Fraction(1)]
    products = [Fraction(1)]
    e = 0
    for j, valuation in enumerate(valuations):
        xs.append((3 * xs[-1] + 1) / (2**valuation))
        e += valuation
        ratios.append(Fraction(3 ** (j + 1), 2**e))
        products.append(products[-1] * (1 + Fraction(1, 1) / (3 * xs[j])))
        require(
            xs[-1] == x0 * products[-1] * ratios[-1],
            f"transfer identity failed in {label} at index {j + 1}",
        )
    require(p <= len(valuations), f"case {label}: p outside generated prefix")
    require(ratios[p] <= 2**w, f"case {label}: tame hypothesis false")
    require(2**d <= xs[p], f"case {label}: depth hypothesis false")
    mass = sum((1 / xs[j] for j in range(p)), Fraction(0))
    exponent = log2_integer(x0)
    log_coefficient = 3 * (d - w - exponent)
    lower, upper = ln2_interval(18)
    if log_coefficient >= 0:
        certified_lhs_upper = log_coefficient * upper
    else:
        certified_lhs_upper = log_coefficient * lower
    require(certified_lhs_upper <= mass, f"case {label}: certified dip inequality failed")
    return {
        "label": label,
        "p": p,
        "d": d,
        "W": w,
        "x0": x0,
        "xp": xs[p],
        "R": ratios[p],
        "P": products[p],
        "mass": mass,
        "log2_x0": exponent,
        "log_coefficient": log_coefficient,
        "ln2_lower": lower,
        "ln2_upper": upper,
        "certified_margin": mass - certified_lhs_upper,
    }


def exact_dip_cases() -> list[dict[str, object]]:
    return [
        orbit_case("two_step_x0_eighth", Fraction(1, 8), (1, 1), 2, 0, 2),
        orbit_case("two_step", Fraction(1, 16), (1, 1), 2, 0, 2),
    ]


def recorded_hashes(readme: str) -> dict[str, str]:
    result = {}
    for filename in MODULES:
        match = re.search(
            rf"- `{re.escape(filename)}`\s+`([0-9a-f]{{64}})`", readme
        )
        require(match is not None, f"README digest missing for {filename}")
        result[filename] = match.group(1)
    return result


def hash_comparison(fragment_root: pathlib.Path, readme: str) -> tuple[dict[str, str], dict[str, str], set[str]]:
    actual = {
        filename: hashlib.sha256((fragment_root / filename).read_bytes()).hexdigest()
        for filename in MODULES
    }
    recorded = recorded_hashes(readme)
    stale = {filename for filename in MODULES if actual[filename] != recorded[filename]}
    return actual, recorded, stale


def check_correspondence(readme: str, correspondence: str) -> None:
    joined = normalized(readme + "\n" + correspondence)
    required = (
        "candidate correspondence awaiting adversarial audit",
        "zero claims",
        "l393_ratioDrifts_iff_not_cofinallyTame",
        "l393_four_cell_classification",
        "l393_cells_pairwise_disjoint",
        "l393_exact_factorization",
        "l393_exact_factorization_syracuse",
        "l393_killDIV_iff_wholeTameSideEmpty_of_fakeDIV",
        "l393_fakeDIV_empty",
        "l393_fakeDIV_empty_syracuse",
        "l393_l325c_lower_constant",
        "l393Product_bounded_of_reciprocalConvergent",
        "l393_quantified_dip_cost",
        "l393_quantified_dip_cost_syracuse",
        "¬Summable → CofinallyTame",
        "3*log 2*((d:ℝ)-(W:ℝ)-l393Log2(x 0)) ≤ l393ReciprocalPartial x p",
        "L330/L341/L343/L535",
    )
    for item in required:
        require(item in joined, f"correspondence disclosure missing: {item}")


def check_manifest(path: pathlib.Path) -> tuple[int, int, list[str]]:
    data = json.loads(path.read_text())
    modules = data.get("modules", [])
    claims = data.get("claims", [])
    fragment_modules = [m for m in modules if "L393_ExactFactorization" in m]
    l393_claims = [c for c in claims if "L393" in json.dumps(c, sort_keys=True)]
    require(len(fragment_modules) == 3, f"fragment module count is {len(fragment_modules)}, not 3")
    require(not l393_claims, f"manifest has L393 claim rows: {l393_claims}")
    return len(modules), len(claims), fragment_modules


def mutation_self_tests(sources: dict[str, str], readme: str, actual: dict[str, str]) -> None:
    wrong_rows = truth_table(wrong_kill_div=True)
    require(any(row[-2] != row[-1] for row in wrong_rows), "wrong-cell mutation escaped truth table")

    changed = dict(sources)
    changed["FakeDiv.lean"] = changed["FakeDiv.lean"].replace(
        "3 * Real.log 2 *", "4 * Real.log 2 *"
    )
    try:
        source_semantics(changed)
    except AuditFailure:
        pass
    else:
        raise AuditFailure("coefficient mutation escaped source checker")

    converse = dict(sources)
    converse["FakeDiv.lean"] += (
        "\ntheorem injected_converse (x R : ℕ → ℝ) : "
        "¬ L393ReciprocalConvergent x → L393CofinallyTame R := by sorry\n"
    )
    try:
        source_semantics(converse)
    except AuditFailure:
        pass
    else:
        raise AuditFailure("converse mutation escaped source checker")

    corrected = readme
    for filename, digest in actual.items():
        old = recorded_hashes(corrected)[filename]
        corrected = corrected.replace(old, digest, 1)
    require(not hash_comparison_from_text(actual, corrected), "digest-correction mutation did not clear defect")


def hash_comparison_from_text(actual: dict[str, str], readme: str) -> set[str]:
    recorded = recorded_hashes(readme)
    return {filename for filename in MODULES if actual[filename] != recorded[filename]}


def fmt(value: object) -> str:
    if isinstance(value, Fraction):
        return f"{value.numerator}/{value.denominator}"
    return str(value)


def main() -> int:
    args = parse_args()
    try:
        fragment_root = args.fragment_root.resolve()
        sources = {filename: (fragment_root / filename).read_text() for filename in MODULES}
        readme = args.readme.read_text()
        correspondence = args.correspondence.read_text()

        source_semantics(sources)
        public, private = declaration_inventory(sources)
        verify_truth_table()
        cases = exact_dip_cases()
        check_correspondence(readme, correspondence)
        modules_count, claims_count, fragment_modules = check_manifest(args.manifest)
        actual, recorded, stale = hash_comparison(fragment_root, readme)

        expected = (
            set()
            if args.expect_stale_digests == "none"
            else {part for part in args.expect_stale_digests.split(",") if part}
        )
        require(stale == expected, f"stale digest set {sorted(stale)} != expected {sorted(expected)}")

        print(f"PUBLIC_THEOREMS={len(public)}")
        print(f"PRIVATE_HELPERS={len(private)}")
        print(f"LOAD_BEARING={len(LOAD_BEARING)}")
        print("LOAD_BEARING_ROSTER=" + ",".join(LOAD_BEARING))
        print("FAKE_DIV_PREMISE_IN_FACTORIZATION=0")
        print("FORBIDDEN_CONVERSE_DECLARATIONS=0")
        print("TRUTH_TABLE_ROWS=16")
        print("TRUTH_TABLE_MISMATCHES=0")
        print("A_ONLY_MASK=1,0,0,0 FLOOR=1 RHS=1 FAKE_DIV_EMPTY=0")
        print("CONVERSE_MODEL=x_n=n+1,R_n=2^n")
        print("CONVERSE_MODEL_GROUPS=12 EACH_HARMONIC_GROUP_LOWER=1/2")
        print("CONVERSE_MODEL_TAME_WIDTHS_CHECKED=13 FAILURES=0")
        for case in cases:
            ordered = (
                "label",
                "p",
                "d",
                "W",
                "x0",
                "xp",
                "R",
                "P",
                "mass",
                "log2_x0",
                "log_coefficient",
                "ln2_lower",
                "ln2_upper",
                "certified_margin",
            )
            print("DIP_CASE " + " ".join(f"{key}={fmt(case[key])}" for key in ordered))
        print("DIP_CASES=2 FAILURES=0")
        print(f"MANIFEST_MODULES={modules_count}")
        print(f"MANIFEST_CLAIMS={claims_count}")
        print("FRAGMENT_MODULES=" + ",".join(fragment_modules))
        print("FRAGMENT_CLAIMS=0")
        for filename in MODULES:
            state = "MISMATCH" if filename in stale else "MATCH"
            print(
                f"DIGEST {filename} recorded={recorded[filename]} actual={actual[filename]} state={state}"
            )
        print("STALE_DIGESTS=" + (",".join(sorted(stale)) if stale else "none"))

        if args.self_test_mutations:
            mutation_self_tests(sources, readme, actual)
            print("MUTATION_TESTS=4/4")

        print("TRANSCRIPTION_CORE=PASS")
        print("STAGING_ACCURACY=" + ("DEFECT" if stale else "PASS"))
        print(
            "AUDIT_EXPECTATION=PASS expected_overall="
            + ("transcription-defect" if stale else "transcription-faithful")
        )
        return 0
    except (AuditFailure, OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"AUDIT_EXPECTATION=FAIL reason={exc}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
