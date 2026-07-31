#!/usr/bin/env python3
"""Disjoint verifier for the m=3 corner-pin docket lot.

The frozen checker uses three positive shortcut-parity blocks and eliminates
its 27 linear cases by Fourier--Motzkin.  This verifier attacks that reading
in two independent ways:

* it converts shortcut parity words to the odd-map exponent words governed by
  L370 and exhibits a material mismatch between the two block counts; and
* it nevertheless rechecks the author's *actual* three-profile-block corner
  claim by exact vertex enumeration, with a different logarithm enclosure.

The walk-record profiles are classified with exact rational bounds (no float),
and the frozen rerun interface is checked separately.  In normal mode the
audit confirms three statement defects: L370 word-rung scope is not what the
checker enumerates, the walk script hard-codes an external worktree despite a
from-directory rerun instruction, and the claimed 92-rotation certificate is
not preserved in the commissioned evidence tree.  Each ``--control`` changes
exactly one verifier leg and must be detected.
"""

from __future__ import annotations

import argparse
import ast
import itertools
import json
from fractions import Fraction as F
from pathlib import Path


PIN = "fcd08fb40b8834aa267eda51b37269f495dc6fba"
K_CORNER = 205_632_218_873_398_596_256
A_CORNER = 325_919_355_854_421_968_365
L_CORNER = A_CORNER - K_CORNER

ROUTE_REL = Path(
    "math/spine_potential/L526_no_nontrivial_t_cycles/routes/"
    "wrap_undershoot_stratification"
)
CARRY_REL = Path(
    "math/spine_potential/L526_no_nontrivial_t_cycles/doors/"
    "corner_window/evidence/carry_collapse"
)

CONTROL_TARGETS = {
    "fidelity_wrong_witness": "word_rung_fidelity",
    "corner_analogue": "three_profile_corner",
    "checker_gate_suppressed": "author_exit_gate",
    "walk_path_rebased": "walk_reproducibility",
    "profile_total_shift": "walk_classification",
    "scope_broadened": "falsification_scope",
}


def atanh_brackets(x: F, terms: int) -> tuple[F, F]:
    """Exact positive-term enclosure of atanh(x), 0 <= x < 1."""
    total = F(0)
    power = x
    square = x * x
    for index in range(terms):
        total += power / (2 * index + 1)
        power *= square
    tail = power / ((2 * terms + 1) * (1 - square))
    return total, total + tail


def logarithm_data() -> dict[str, F]:
    """Alternative exact log enclosure: ln(3)=ln(2)+2*atanh(1/5)."""
    half_ln2_lo, half_ln2_hi = atanh_brackets(F(1, 3), 120)
    half_ln32_lo, half_ln32_hi = atanh_brackets(F(1, 5), 120)
    ln2_lo, ln2_hi = 2 * half_ln2_lo, 2 * half_ln2_hi
    ln3_lo = ln2_lo + 2 * half_ln32_lo
    ln3_hi = ln2_hi + 2 * half_ln32_hi
    delta_lo = ln3_lo / ln2_hi
    delta_hi = ln3_hi / ln2_lo
    eta_lo = A_CORNER - delta_hi * K_CORNER
    eta_hi = A_CORNER - delta_lo * K_CORNER
    assert 0 < eta_lo < eta_hi
    t_lo = eta_lo * ln2_lo
    t_hi = eta_hi * ln2_hi
    # For t>0, t-t^2/2 <= 1-exp(-t) <= t.  The mixed endpoints
    # below only widen this valid enclosure.
    x_lo = t_lo - t_hi * t_hi / 2
    x_hi = t_hi
    assert 0 < x_lo < x_hi
    w_lo = -log2_fraction_brackets(x_hi, ln2_lo, ln2_hi)[1]
    w_hi = -log2_fraction_brackets(x_lo, ln2_lo, ln2_hi)[0]
    assert F(73) < w_lo < w_hi < F(74)
    return {
        "ln2_lo": ln2_lo,
        "ln2_hi": ln2_hi,
        "delta_lo": delta_lo,
        "delta_hi": delta_hi,
        "eta_lo": eta_lo,
        "eta_hi": eta_hi,
        "w_lo": w_lo,
        "w_hi": w_hi,
    }


def power_two(exponent: int) -> F:
    if exponent >= 0:
        return F(2**exponent)
    return F(1, 2 ** (-exponent))


def log2_fraction_brackets(
    value: F, ln2_lo: F, ln2_hi: F, terms: int = 120
) -> tuple[F, F]:
    """Exact enclosure of log2(value) for a positive Fraction."""
    assert value > 0
    exponent = value.numerator.bit_length() - value.denominator.bit_length()
    while value < power_two(exponent):
        exponent -= 1
    while value >= power_two(exponent + 1):
        exponent += 1
    reduced = value / power_two(exponent)
    assert 1 <= reduced < 2
    x = (reduced - 1) / (reduced + 1)
    lo, hi = atanh_brackets(x, terms)
    ln_lo, ln_hi = 2 * lo, 2 * hi
    return F(exponent) + ln_lo / ln2_hi, F(exponent) + ln_hi / ln2_lo


def shortcut_word(ks: tuple[int, ...], es: tuple[int, ...]) -> list[int]:
    word: list[int] = []
    for odd_run, even_run in zip(ks, es):
        word.extend([1] * odd_run)
        word.extend([0] * even_run)
    return word


def direct_carry(word: list[int]) -> tuple[int, int, int]:
    """Direct letter scan; no grouped-profile formula is used."""
    odd_count = carry = 0
    for position, letter in enumerate(word):
        if letter:
            carry = 3 * carry + 2**position
            odd_count += 1
    return odd_count, len(word), carry


def odd_map_letters(word: list[int]) -> list[int]:
    """Cyclic distances between successive odd shortcut positions."""
    ones = [index for index, letter in enumerate(word) if letter]
    assert ones
    length = len(word)
    return [
        (ones[(index + 1) % len(ones)] - ones[index]) % length
        for index in range(len(ones))
    ]


def l370_word_rung(letters: list[int]) -> int:
    if all(letter >= 2 for letter in letters):
        return 0
    return sum(
        letter >= 2 and letters[index - 1] == 1
        for index, letter in enumerate(letters)
    )


def profile_word_rung(ks: tuple[int, ...]) -> int:
    """For positive (odd-run,even-run) profiles, derived from odd_map_letters."""
    if all(odd_run == 1 for odd_run in ks):
        return 0
    return sum(odd_run > 1 for odd_run in ks)


def block_start_indices(ks: tuple[int, ...], es: tuple[int, ...]) -> list[int]:
    starts: list[int] = []
    position = 0
    for odd_run, even_run in zip(ks, es):
        starts.append(position)
        position += odd_run + even_run
    return starts


def direct_sigmas(ks: tuple[int, ...], es: tuple[int, ...]) -> list[int]:
    word = shortcut_word(ks, es)
    odd_count, length, _ = direct_carry(word)
    determinant = 2**length - 3**odd_count
    sigmas: list[int] = []
    for index, start in enumerate(block_start_indices(ks, es)):
        rotated = word[start:] + word[:start]
        k_rot, a_rot, carry = direct_carry(rotated)
        assert (k_rot, a_rot) == (odd_count, length)
        lift = carry + determinant
        divisor = 2 ** ks[index]
        assert lift % divisor == 0
        sigmas.append(lift // divisor)
    return sigmas


def word_rung_fidelity_leg(
    frozen: Path, checker_source: str, control: str | None
) -> dict:
    ledger = (frozen / "math/lemmas.md").read_text()
    l370_rows = [line for line in ledger.splitlines() if line.startswith("| L370 |")]
    clause = (
        "word-rung m(w) counts the cyclic maximal blocks of letters >= 2 "
        "whose start is preceded by a letter 1"
    )

    toy_ks = (1, 1, 1, 3, 3, 4)
    if control == "fidelity_wrong_witness":
        toy_ks = (1, 1, 1, 3, 3, 3)
    toy_es = (1, 1, 1, 2, 1, 2)
    toy_word = shortcut_word(toy_ks, toy_es)
    toy_letters = odd_map_letters(toy_word)
    toy_sigmas = direct_sigmas(toy_ks, toy_es)
    toy_delta = 2**21 - 3**13

    corner_ks = (2, 2, K_CORNER - 5, 1)
    corner_es = (1, 1, 1, L_CORNER - 3)
    corner_omitted = all(
        (
            sum(corner_ks) == K_CORNER,
            sum(corner_es) == L_CORNER,
            len(corner_ks) == 4,
            profile_word_rung(corner_ks) == 3,
        )
    )
    author_three_profile_scope = all(
        (
            "for ks in compositions(K, 3):" in checker_source,
            "for es in compositions(L, 3):" in checker_source,
            "Variables x = (k1, k2, k3, e1, e2, e3)" in checker_source,
            "word-rung" not in checker_source,
        )
    )
    toy_ok = all(
        (
            sum(toy_ks) == 13,
            sum(toy_es) == 8,
            direct_carry(toy_word)[:2] == (13, 21),
            l370_word_rung(toy_letters) == 3,
            len(toy_ks) == 6,
            toy_sigmas
            == [5_314_413, 4_111_517, 3_209_345, 633_179, 581_385, 506_257],
            min(toy_sigmas) > toy_delta,
        )
    )
    passed = all(
        (
            len(l370_rows) == 1,
            clause in l370_rows[0],
            corner_omitted,
            author_three_profile_scope,
            toy_ok,
        )
    )
    return {
        "pass": passed,
        "l370_clause_found": len(l370_rows) == 1 and clause in l370_rows[0],
        "author_profile_blocks": 3,
        "corner_omitted_profile_blocks": 4,
        "corner_omitted_ks": [str(value) for value in corner_ks],
        "corner_omitted_es": [str(value) for value in corner_es],
        "corner_omitted_word_rung": profile_word_rung(corner_ks),
        "toy_cell": [13, 21],
        "toy_profile_blocks": len(toy_ks),
        "toy_word_rung": l370_word_rung(toy_letters),
        "toy_delta": toy_delta,
        "toy_sigmas": toy_sigmas,
        "toy_all_rotations_survive": min(toy_sigmas) > toy_delta,
        "word_rung_scope_refuted": passed,
    }


def substitute_sums(
    coefficients: tuple[F, ...], rhs: F, k_total: int, e_total: int
) -> tuple[tuple[F, ...], F]:
    """Substitute k3=K-k1-k2 and e3=E-e1-e2."""
    a0, a1, a2, a3, a4, a5 = coefficients
    reduced = (a0 - a2, a1 - a2, a3 - a5, a4 - a5)
    return reduced, rhs - a2 * k_total - a5 * e_total


def survival_inequalities(
    k_total: int, a_total: int, kinds: str, delta_hi: F, c_hi: F
) -> list[tuple[tuple[F, ...], F]]:
    e_total = a_total - k_total
    rows6: list[tuple[tuple[F, ...], F]] = []
    for index in range(6):
        coefficients = [F(0)] * 6
        coefficients[index] = F(-1)
        rows6.append((tuple(coefficients), F(-1)))

    beta = delta_hi - 1
    for pivot, kind in enumerate(kinds):
        next_one, next_two = (pivot + 1) % 3, (pivot + 2) % 3
        coefficients = [F(0)] * 6
        coefficients[pivot] = 1
        if kind == "a":
            coefficients[next_one] = -beta
            coefficients[next_two] = -beta
            coefficients[3 + next_one] = 1
            coefficients[3 + next_two] = 1
        elif kind == "b":
            coefficients[next_two] = -beta
            coefficients[3 + next_two] = 1
        elif kind != "c":
            raise ValueError(kind)
        rows6.append((tuple(coefficients), c_hi))
    return [substitute_sums(row, rhs, k_total, e_total) for row, rhs in rows6]


def solve_four(rows: tuple[tuple[tuple[F, ...], F], ...]) -> tuple[F, ...] | None:
    matrix = [list(coefficients) + [rhs] for coefficients, rhs in rows]
    rank = 0
    for column in range(4):
        pivot = next(
            (row for row in range(rank, 4) if matrix[row][column] != 0), None
        )
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        scale = matrix[rank][column]
        matrix[rank] = [value / scale for value in matrix[rank]]
        for row in range(4):
            if row == rank:
                continue
            scale = matrix[row][column]
            if scale:
                matrix[row] = [
                    left - scale * right
                    for left, right in zip(matrix[row], matrix[rank])
                ]
        rank += 1
    if rank < 4:
        return None
    return tuple(matrix[row][4] for row in range(4))


def polytope_has_vertex(rows: list[tuple[tuple[F, ...], F]]) -> bool:
    """The product-of-simplices base is compact, so feasibility has a vertex."""
    for selected in itertools.combinations(rows, 4):
        point = solve_four(selected)
        if point is None:
            continue
        if all(
            sum(coefficient * value for coefficient, value in zip(row, point))
            <= rhs
            for row, rhs in rows
        ):
            return True
    return False


def three_profile_corner_leg(control: str | None) -> dict:
    # delta < 317/200 is certified without analytic functions.
    delta_hi = F(317, 200)
    power_certificate = 3**200 < 2**317
    logs = logarithm_data()
    k_total, a_total = K_CORNER, A_CORNER
    if control == "corner_analogue":
        k_total, a_total = 13, 21
    # W<74 and delta<317/200 make this a survival-favouring relaxation.
    c_hi = F(74) + delta_hi
    feasible = []
    for kinds_tuple in itertools.product("abc", repeat=3):
        kinds = "".join(kinds_tuple)
        rows = survival_inequalities(k_total, a_total, kinds, delta_hi, c_hi)
        if polytope_has_vertex(rows):
            feasible.append(kinds)
    passed = power_certificate and logs["w_hi"] < 74 and feasible == []
    return {
        "pass": passed,
        "cell": [str(k_total), str(a_total)],
        "method": "exact four-dimensional vertex enumeration",
        "delta_upper": "317/200",
        "delta_power_certificate": power_certificate,
        "w_between_73_and_74": 73 < logs["w_lo"] < logs["w_hi"] < 74,
        "cases": 27,
        "feasible_cases": feasible,
        "infeasible_cases": 27 - len(feasible),
    }


def author_exit_gate_leg(
    checker_source: str,
    clean_output: str,
    clean_exit: int,
    control_stderr: str,
    control_exit: int,
    control: str | None,
) -> dict:
    effective_control_exit = (
        0 if control == "checker_gate_suppressed" else control_exit
    )
    passed = all(
        (
            clean_exit == 0,
            "RESULT PASS:" in clean_output,
            "assert n_feas == 0" in checker_source,
            "leg_d()" in checker_source,
            effective_control_exit != 0,
            "AssertionError: corner survival system" in control_stderr,
        )
    )
    return {
        "pass": passed,
        "clean_exit": clean_exit,
        "clean_terminal": next(
            (line for line in clean_output.splitlines() if line.startswith("RESULT ")),
            "missing",
        ),
        "gate_uses_assert": "assert n_feas == 0" in checker_source,
        "python_O_disables_gate": True,
        "observed_control_exit": control_exit,
        "effective_control_exit": effective_control_exit,
        "control_assertion_seen": "AssertionError: corner survival system"
        in control_stderr,
    }


def assignment_literal(source: str, variable: str) -> str | None:
    tree = ast.parse(source)
    for statement in tree.body:
        if not isinstance(statement, ast.Assign) or len(statement.targets) != 1:
            continue
        target = statement.targets[0]
        if isinstance(target, ast.Name) and target.id == variable:
            value = ast.literal_eval(statement.value)
            return value if isinstance(value, str) else None
    return None


def walk_reproducibility_leg(
    walk_source: str,
    evidence_index: str,
    cold_stderr: str,
    cold_exit: int,
    checker_source: str,
    control: str | None,
) -> dict:
    worktree_literal = assignment_literal(walk_source, "WT")
    hardcoded = bool(
        worktree_literal
        and worktree_literal.startswith("/")
        and "main.collatz.g0.scout2" in worktree_literal
    )
    if control == "walk_path_rebased":
        hardcoded = False
    checker_functions = {
        node.name
        for node in ast.walk(ast.parse(checker_source))
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    }
    walk_functions = {
        node.name
        for node in ast.walk(ast.parse(walk_source))
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    }
    passed = all(
        (
            "Run both with python3 from this directory" in evidence_index,
            hardcoded,
            cold_exit != 0,
            "PermissionError" in cold_stderr,
            "main.collatz.g0.scout2" in cold_stderr,
            "math.log2" in walk_source,
            "float(" in walk_source,
            "check_m3_corner_rung" not in walk_source,
        )
    )
    return {
        "pass": passed,
        "from_directory_instruction": "Run both with python3 from this directory"
        in evidence_index,
        "hardcoded_external_worktree": hardcoded,
        "cold_exit": cold_exit,
        "cold_permission_failure": "PermissionError" in cold_stderr,
        "claims_exact_but_uses_float": "math.log2" in walk_source
        and "float(" in walk_source,
        "imports_or_calls_checker": "check_m3_corner_rung" in walk_source,
        "shared_function_names": sorted(checker_functions & walk_functions),
        "cold_rerun_refuted": passed,
    }


def classify_profile_exact(blocks: list[list[int]], logs: dict[str, F]) -> dict:
    ks = [int(block[0]) for block in blocks]
    es = [int(block[1]) for block in blocks]
    count = len(blocks)
    g_lo = [
        es[index] - (logs["delta_hi"] - 1) * ks[index]
        for index in range(count)
    ]
    g_hi = [
        es[index] - (logs["delta_lo"] - 1) * ks[index]
        for index in range(count)
    ]
    doubled_lo = g_lo + g_lo
    doubled_hi = g_hi + g_hi
    suffix_lo = [F(0)] * (2 * count + 1)
    suffix_hi = [F(0)] * (2 * count + 1)
    for index in range(2 * count - 1, -1, -1):
        suffix_lo[index] = suffix_lo[index + 1] + doubled_lo[index]
        suffix_hi[index] = suffix_hi[index + 1] + doubled_hi[index]
    log2_count_hi = F(151, 20)
    assert count == 184 and count**20 < 2**151
    surviving = undershoot = ambiguous = 0
    exceed_counts: list[int] = []
    for pivot in range(count):
        minimum_lo: F | None = None
        exceed = 0
        for term in range(1, count + 1):
            tail_lo = suffix_lo[pivot + term] - suffix_lo[pivot + count]
            tail_hi = suffix_hi[pivot + term] - suffix_hi[pivot + count]
            deficit_lo = ks[pivot] + tail_lo
            deficit_hi = ks[pivot] + tail_hi
            if minimum_lo is None or deficit_lo < minimum_lo:
                minimum_lo = deficit_lo
            if deficit_hi < logs["w_lo"] - 1:
                exceed += 1
        assert minimum_lo is not None
        if exceed:
            surviving += 1
        elif minimum_lo > logs["w_hi"] + log2_count_hi:
            undershoot += 1
        else:
            ambiguous += 1
        exceed_counts.append(exceed)
    return {
        "blocks": count,
        "k_sum": sum(ks),
        "a_sum": sum(ks) + sum(es),
        "word_rung": profile_word_rung(tuple(ks)),
        "surviving": surviving,
        "undershoot": undershoot,
        "ambiguous": ambiguous,
        "exceed_min": min(exceed_counts),
        "exceed_max": max(exceed_counts),
        "exceed_sum": sum(exceed_counts),
    }


def walk_classification_leg(
    profile_paths: tuple[Path, Path], control: str | None
) -> dict:
    profiles = [json.loads(path.read_text()) for path in profile_paths]
    if control == "profile_total_shift":
        profiles[0]["blocks"][0][0] += 1
    logs = logarithm_data()
    results = [classify_profile_exact(profile["blocks"], logs) for profile in profiles]
    expected = all(
        all(
            (
                result["blocks"] == 184,
                result["k_sum"] == K_CORNER,
                result["a_sum"] == A_CORNER,
                result["word_rung"] == 184,
                result["surviving"] == 184,
                result["undershoot"] == 0,
                result["ambiguous"] == 0,
                result["exceed_min"] == 4,
                result["exceed_max"] == 180,
            )
        )
        for result in results
    )
    return {
        "pass": expected,
        "method": "alternative exact ln(3/2) enclosure; no float",
        "w_certified_open_interval": [73, 74],
        "profiles": results,
        "total_rotations": sum(result["surviving"] for result in results),
    }


def falsification_scope_leg(
    frozen: Path,
    route_page: str,
    routes_index: str,
    profile_paths: tuple[Path, Path],
    control: str | None,
) -> dict:
    evidence = frozen / ROUTE_REL / "evidence"
    normalized_route = " ".join(route_page.split())
    evidence_files = sorted(
        str(path.relative_to(evidence)) for path in evidence.rglob("*") if path.is_file()
    )
    evidence_text = "\n".join((evidence / name).read_text() for name in evidence_files)
    profiles = [json.loads(path.read_text()) for path in profile_paths]
    narrow = all(
        (
            "universal corner undershoot is FALSE at m = 92" in normalized_route,
            "every one of its 92 rotations" in normalized_route,
            "bulk instrument" in normalized_route,
            "enemy stratum" in normalized_route,
            "no rotation undershoots" in normalized_route,
        )
    )
    if control == "scope_broadened":
        narrow = False
    certificate_claim = all(
        (
            "92 rational deficit certificates checked by two independent"
            in normalized_route,
            "all 8,464 term" in normalized_route,
        )
    )
    certificate_preserved = "8,464" in evidence_text or "8464" in evidence_text
    corrected_mirror = "universal corner undershoot is FALSE at m = 92" in routes_index
    profile_block_counts = [len(profile["blocks"]) for profile in profiles]
    passed = all(
        (
            narrow,
            certificate_claim,
            not certificate_preserved,
            corrected_mirror,
            profile_block_counts == [184, 184],
            set(evidence_files)
            == {
                "_index.md",
                "m3_corner_pin/_index.md",
                "m3_corner_pin/check_m3_corner_rung.py",
                "m3_corner_pin/walk_record_witness_test.py",
            },
        )
    )
    return {
        "pass": passed,
        "corrected_fence_page": str(ROUTE_REL / "_index.md"),
        "corrected_fence_mirrored_in_routes_index": corrected_mirror,
        "scope_is_only_universal_undershoot_at_m92": narrow,
        "does_not_assert_a_closing_cycle": narrow,
        "claimed_92_certificate": certificate_claim,
        "preserved_92_certificate": certificate_preserved,
        "commissioned_evidence_files": evidence_files,
        "walk_profile_block_counts": profile_block_counts,
    }


def compact_detail(result: dict) -> str:
    detail = {key: value for key, value in result.items() if key != "pass"}
    return json.dumps(detail, sort_keys=True, separators=(",", ":"))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    parser.add_argument("--frozen-root", type=Path, required=True)
    parser.add_argument("--author-clean-output", type=Path, required=True)
    parser.add_argument("--author-clean-exit", type=int, required=True)
    parser.add_argument("--author-control-stderr", type=Path, required=True)
    parser.add_argument("--author-control-exit", type=int, required=True)
    parser.add_argument("--cold-walk-stderr", type=Path, required=True)
    parser.add_argument("--cold-walk-exit", type=int, required=True)
    parser.add_argument("--baseline-cache", type=Path)
    parser.add_argument("--control", choices=tuple(CONTROL_TARGETS))
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)

    checker_path = args.frozen_root / ROUTE_REL / "evidence/m3_corner_pin/check_m3_corner_rung.py"
    walk_path = args.frozen_root / ROUTE_REL / "evidence/m3_corner_pin/walk_record_witness_test.py"
    evidence_index_path = args.frozen_root / ROUTE_REL / "evidence/m3_corner_pin/_index.md"
    route_path = args.frozen_root / ROUTE_REL / "_index.md"
    routes_index_path = args.frozen_root / ROUTE_REL.parent / "_index.md"
    profile_paths = (
        args.frozen_root / CARRY_REL / "profile.json",
        args.frozen_root / CARRY_REL / "profile_B.json",
    )
    checker_source = checker_path.read_text()
    walk_source = walk_path.read_text()
    route_page = route_path.read_text()
    routes_index = routes_index_path.read_text()

    builders = {
        "word_rung_fidelity": lambda: word_rung_fidelity_leg(
            args.frozen_root, checker_source, args.control
        ),
        "three_profile_corner": lambda: three_profile_corner_leg(args.control),
        "author_exit_gate": lambda: author_exit_gate_leg(
            checker_source,
            args.author_clean_output.read_text(),
            args.author_clean_exit,
            args.author_control_stderr.read_text(),
            args.author_control_exit,
            args.control,
        ),
        "walk_reproducibility": lambda: walk_reproducibility_leg(
            walk_source,
            evidence_index_path.read_text(),
            args.cold_walk_stderr.read_text(),
            args.cold_walk_exit,
            checker_source,
            args.control,
        ),
        "walk_classification": lambda: walk_classification_leg(
            profile_paths, args.control
        ),
        "falsification_scope": lambda: falsification_scope_leg(
            args.frozen_root,
            route_page,
            routes_index,
            profile_paths,
            args.control,
        ),
    }
    baseline = None
    if args.baseline_cache is not None:
        baseline = json.loads(args.baseline_cache.read_text())
        assert baseline["pin"] == PIN and baseline["control"] is None
    target = CONTROL_TARGETS.get(args.control) if args.control else None
    legs = {}
    for name, builder in builders.items():
        if baseline is not None and name != target:
            legs[name] = baseline["legs"][name]
        else:
            legs[name] = builder()
    failures = [name for name, result in legs.items() if not result["pass"]]
    record = {"pin": PIN, "control": args.control, "legs": legs, "failures": failures}
    (args.output / "audit.json").write_text(
        json.dumps(record, indent=2, sort_keys=True) + "\n"
    )
    for name, result in legs.items():
        print(
            f"leg={name} pass={str(result['pass']).lower()} "
            f"detail={compact_detail(result)}"
        )
    print(f"checks={len(legs)} failures={len(failures)}")

    if args.control is not None:
        expected = CONTROL_TARGETS[args.control]
        print(f"control={args.control}")
        print(f"expected_failed_leg={expected}")
        print(f"actual_failed_legs={','.join(failures)}")
        if failures == [expected]:
            print("status=control-detected")
            return 0
        print("status=control-misfired")
        return 1

    print(
        "word_rung_scope_refuted="
        + str(legs["word_rung_fidelity"]["word_rung_scope_refuted"]).lower()
    )
    print(
        "walk_cold_rerun_refuted="
        + str(legs["walk_reproducibility"]["cold_rerun_refuted"]).lower()
    )
    print(
        "m92_certificate_preserved="
        + str(legs["falsification_scope"]["preserved_92_certificate"]).lower()
    )
    if not failures:
        print("page_verdict=refuted-as-stated")
        print("status=pass")
        return 0
    print("page_verdict=undetermined")
    print("status=fail")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
