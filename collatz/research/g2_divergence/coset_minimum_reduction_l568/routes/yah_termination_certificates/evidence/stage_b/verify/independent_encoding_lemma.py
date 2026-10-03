#!/usr/bin/env python3
# evidence: entry historical 2026-07-31
"""Independent, exact hostile audit of the frozen 223-rule encoding surface."""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
from pathlib import Path
import re
import subprocess


# Not rerun; the text of that date is not retained.
PIN = "2026-07-31T13:04:34Z"
BASE = (
    "math/g2_divergence/L568_coset_minimum_reduction/routes/"
    "yah_termination_certificates/evidence/stage_b"
)
CTRL = re.compile(
    r"(?:S[12]|B[12][12]|K[48]|H[48]_\d+_[01]|A[12][01]|"
    r"[AS]\d+_[01]|BACK[12])\Z"
)


def git_text(repo: Path, relative: str) -> str:
    return subprocess.check_output(
        ["git", "-C", str(repo), "show", f"{PIN}:{relative}"], text=True
    )


def rule_hash(rules: list[dict[str, object]]) -> str:
    raw = json.dumps(rules, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(raw).hexdigest()


def digits3(value: int, length: int) -> list[str]:
    out = ["0"] * length
    for index in range(length - 1, -1, -1):
        value, digit = divmod(value, 3)
        out[index] = str(digit)
    if value:
        raise AssertionError("ternary length too short")
    return out


def value3(tokens: list[str]) -> int:
    value = 0
    for token in tokens:
        value = 3 * value + int(token)
    return value


def counter_bits(value: int) -> list[str]:
    width = max(11, value.bit_length())
    return [f"c{(value >> index) & 1}" for index in range(width)]


def counter_value(tokens: list[str]) -> int:
    return sum((token == "c1") << index for index, token in enumerate(tokens))


def index_rules(
    rules: list[dict[str, object]],
) -> dict[tuple[str, ...], list[dict[str, object]]]:
    index: dict[tuple[str, ...], list[dict[str, object]]] = {}
    for rule in rules:
        index.setdefault(tuple(rule["lhs"]), []).append(rule)
    return index


def applicable(
    tokens: list[str], index: dict[tuple[str, ...], list[dict[str, object]]]
) -> list[tuple[int, dict[str, object]]]:
    found: list[tuple[int, dict[str, object]]] = []
    for position in range(len(tokens)):
        for width in (2, 1):
            found.extend(
                (position, rule)
                for rule in index.get(tuple(tokens[position : position + width]), [])
            )
    return found


def choose_step(
    tokens: list[str],
    index: dict[tuple[str, ...], list[dict[str, object]]],
    delta: int,
    carry: int,
) -> list[str] | None:
    choices = applicable(tokens, index)
    if not choices:
        return None
    positions = {position for position, _ in choices}
    if len(positions) != 1:
        raise AssertionError(f"two live rewrite sites in well-formed word: {positions}")
    if choices[0][1]["family"] == "depth_choice":
        choices = [item for item in choices if item[1].get("choice") == delta]
    elif choices[0][1]["family"] == "initial_carry":
        choices = [item for item in choices if item[1].get("choice") == carry]
    if len(choices) != 1:
        raise AssertionError(f"unresolved rewrite choice: {choices}")
    position, rule = choices[0]
    width = len(rule["lhs"])
    return tokens[:position] + list(rule["rhs"]) + tokens[position + width :]


def run_macro(
    rules: list[dict[str, object]], D: int, b: int, d: int, delta: int, capital: int
) -> dict[str, object]:
    D_next = D + d
    q = 1 << (1 + delta)
    A = 3**d * b + 1
    carry = (-A * pow(3**D_next, -1, q)) % q
    expected = (A + carry * 3**D_next) // q
    tokens = ["L", f"S{d}", *digits3(b, D), "R", "C", *counter_bits(capital), "E"]
    index = index_rules(rules)
    for steps in range(12 * D_next + 200):
        if steps and tokens[:2] == ["L", f"S{delta}"]:
            if expected % 2 == 0:
                raise AssertionError("even output illegally reached a boundary")
            rpos = tokens.index("R")
            cpos = tokens.index("C")
            actual = value3(tokens[2:rpos])
            next_capital = counter_value(tokens[cpos + 1 : -1])
            wanted_capital = capital + 581 if delta == 2 else capital - 1419
            if (actual, rpos - 2, next_capital) != (
                expected,
                D_next,
                wanted_capital,
            ):
                raise AssertionError("wrong boundary semantics")
            return {
                "kind": "boundary",
                "steps": steps,
                "carry": carry,
                "output": expected,
            }
        nxt = choose_step(tokens, index, delta, carry)
        if nxt is None:
            if expected % 2 == 0 and f"A{delta}0" in tokens:
                return {
                    "kind": "parity_fire",
                    "steps": steps,
                    "carry": carry,
                    "output": expected,
                }
            raise AssertionError(f"unexpected stuck macro: {tokens[-8:]}")
        tokens = nxt
    raise AssertionError("macro step cap exhausted")


def run_wrong_carry(
    rules: list[dict[str, object]], D: int, b: int, d: int, delta: int, wrong: int
) -> bool:
    tokens = ["L", f"S{d}", *digits3(b, D), "R", "C", *counter_bits(2000), "E"]
    index = index_rules(rules)
    for steps in range(12 * (D + d) + 100):
        if steps and tokens[0] == "L" and tokens[1] in ("S1", "S2"):
            return False
        nxt = choose_step(tokens, index, delta, wrong)
        if nxt is None:
            # A rejected carry is specifically a nonzero-remainder H head at R.
            for i, token in enumerate(tokens[:-1]):
                match = re.fullmatch(r"H[48]_(\d+)_[01]", token)
                if match and tokens[i + 1] == "R" and int(match.group(1)) != 0:
                    return True
            return False
        tokens = nxt
    return False


def run_counter(
    rules: list[dict[str, object]], value: int, operation: str
) -> tuple[bool, int | None]:
    head = "A0_0" if operation == "add" else "S0_0"
    tokens = [head, *counter_bits(value), "E"]
    index = index_rules(rules)
    for _ in range(400):
        if "BACK1" in tokens or "BACK2" in tokens:
            bits = [token for token in tokens if token in ("c0", "c1")]
            return True, counter_value(bits)
        choices = applicable(tokens, index)
        if not choices:
            return False, None
        if len(choices) != 1:
            raise AssertionError("counter transducer is nondeterministic")
        position, rule = choices[0]
        width = len(rule["lhs"])
        tokens = tokens[:position] + list(rule["rhs"]) + tokens[position + width :]
    raise AssertionError("counter step cap exhausted")


def static_errors(rules: list[dict[str, object]]) -> list[str]:
    errors: list[str] = []
    for number, rule in enumerate(rules):
        lhs = list(rule["lhs"])
        rhs = list(rule["rhs"])
        if not 1 <= len(lhs) <= 2:
            errors.append(f"rule {number}: lhs locality")
        left_ctrl = sum(bool(CTRL.fullmatch(token)) for token in lhs)
        right_ctrl = sum(bool(CTRL.fullmatch(token)) for token in rhs)
        if (left_ctrl, right_ctrl) != (1, 1):
            errors.append(f"rule {number}: controller count")
        for marker in ("L", "R", "C", "E"):
            if lhs.count(marker) != rhs.count(marker):
                errors.append(f"rule {number}: marker {marker}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--max-exhaustive-d", type=int, required=True)
    parser.add_argument("--max-orbit-d", type=int, required=True)
    parser.add_argument("--counter-max", type=int, required=True)
    args = parser.parse_args()
    if not (1 <= args.max_exhaustive_d <= 9):
        raise SystemExit("max-exhaustive-d must be in 1..9")
    if not (args.max_exhaustive_d <= args.max_orbit_d <= 512):
        raise SystemExit("max-orbit-d must be between exhaustive bound and 512")
    if not (1419 <= args.counter_max <= 1_000_000):
        raise SystemExit("counter-max out of supported range")

    repo = Path(
        subprocess.check_output(
            ["git", "rev-parse", "--show-toplevel"], text=True
        ).strip()
    )
    compact_doc = json.loads(git_text(repo, f"{BASE}/compact_typed_rules.json"))
    counter_doc = json.loads(git_text(repo, f"{BASE}/binary_counter_rules.json"))
    compact = compact_doc["rules"]
    counter = counter_doc["rules"]

    static = {
        "compact_count_field": compact_doc["count"],
        "compact_actual_count": len(compact),
        "compact_hash_matches": compact_doc["sha256"] == rule_hash(compact),
        "counter_count_field": counter_doc["count"],
        "counter_actual_count": len(counter),
        "counter_hash_matches": counter_doc["sha256"] == rule_hash(counter),
        "counter_rules_each_occur_once_in_compact": all(compact.count(rule) == 1 for rule in counter),
        "static_errors": static_errors(compact),
    }
    lhs_groups: dict[tuple[str, ...], list[str]] = {}
    for rule in compact:
        lhs_groups.setdefault(tuple(rule["lhs"]), []).append(str(rule["family"]))
    unexpected_nondeterminism = {
        " ".join(lhs): families
        for lhs, families in lhs_groups.items()
        if len(families) > 1
        and set(families) not in ({"depth_choice"}, {"initial_carry"})
    }
    static["unexpected_nondeterministic_lhs"] = unexpected_nondeterminism
    alphabet = sorted(
        {
            token
            for rule in compact
            for side in (rule["lhs"], rule["rhs"])
            for token in side
        }
    )
    static["derived_finite_alphabet_size"] = len(alphabet)
    overlap_count = 0
    for first in compact:
        rhs = list(first["rhs"])
        for second in compact:
            lhs = list(second["lhs"])
            overlap_count += sum(
                rhs[i : i + len(lhs)] == lhs for i in range(len(rhs) - len(lhs) + 1)
            )
    static["ordered_rule_pair_internal_rhs_lhs_overlaps"] = overlap_count

    exhaustive_cases = 0
    wrong_carries = 0
    for D in range(1, args.max_exhaustive_d + 1):
        for b in range(1, 3**D):
            for d in (1, 2):
                for delta in (1, 2):
                    capital = 1419 if delta == 1 else 0
                    run_macro(compact, D, b, d, delta, capital)
                    exhaustive_cases += 1
                    if D <= min(4, args.max_exhaustive_d):
                        q = 1 << (1 + delta)
                        A = 3**d * b + 1
                        good = (-A * pow(3 ** (D + d), -1, q)) % q
                        for candidate in range(q):
                            if candidate != good:
                                if not run_wrong_carry(compact, D, b, d, delta, candidate):
                                    raise AssertionError("wrong carry did not block correctly")
                                wrong_carries += 1

    adversarial_cases = 0
    for D in range(args.max_exhaustive_d + 1, args.max_orbit_d + 1):
        modulus = 3**D
        candidates = {
            1,
            2,
            modulus - 1,
            modulus - 2,
            modulus // 2,
            (1 << (D % 127 + 1)) % modulus or 1,
            ((D * 0x9E3779B97F4A7C15) % (modulus - 1)) + 1,
        }
        for b in candidates:
            for d in (1, 2):
                for delta in (1, 2):
                    capital = 1419 if delta == 1 else 0
                    run_macro(compact, D, b, d, delta, capital)
                    adversarial_cases += 1

    counter_cases = 0
    for value in range(args.counter_max, -1, -1):
        add_ok, add_value = run_counter(counter, value, "add")
        sub_ok, sub_value = run_counter(counter, value, "sub")
        if not add_ok or add_value != value + 581:
            raise AssertionError(f"addition mismatch at {value}")
        if sub_ok != (value >= 1419):
            raise AssertionError(f"subtraction acceptance mismatch at {value}")
        if sub_ok and sub_value != value - 1419:
            raise AssertionError(f"subtraction value mismatch at {value}")
        counter_cases += 1
    edge_values: set[int] = set()
    for bit in range(11, 257):
        power = 1 << bit
        for offset in (-1420, -1419, -1418, -582, -581, -1, 0, 1, 580, 581, 1418, 1419):
            if power + offset >= 0:
                edge_values.add(power + offset)
    for value in sorted(edge_values, reverse=True):
        add_ok, add_value = run_counter(counter, value, "add")
        sub_ok, sub_value = run_counter(counter, value, "sub")
        if not (add_ok and add_value == value + 581):
            raise AssertionError(f"wide addition mismatch at {value}")
        if sub_ok != (value >= 1419):
            raise AssertionError(f"wide subtraction acceptance mismatch at {value}")
        if sub_ok and sub_value != value - 1419:
            raise AssertionError(f"wide subtraction mismatch at {value}")

    # Three non-tautological teeth: each mutation must be caught by the same
    # independent predicates used above.
    deposit_mutation = copy.deepcopy(compact)
    target = next(
        rule
        for rule in deposit_mutation
        if rule["family"] == "affine_append"
        and rule["lhs"] == ["B11", "R"]
    )
    target["rhs"] = ["K4", "0", "R"]
    try:
        run_macro(deposit_mutation, 1, 1, 1, 1, 1419)
        deposit_rejected = False
    except AssertionError:
        deposit_rejected = True

    counter_mutation = copy.deepcopy(counter)
    next(rule for rule in counter_mutation if rule["family"] == "sub_finish")[
        "lhs"
    ] = ["S10_0"]
    try:
        ok, value = run_counter(counter_mutation, 1419, "sub")
        counter_rejected = not (ok and value == 0)
    except AssertionError:
        counter_rejected = True

    marker_mutation = copy.deepcopy(compact)
    next(rule for rule in marker_mutation if rule["family"] == "add_extend")[
        "rhs"
    ] = ["c1", "BACK2"]
    marker_rejected = bool(static_errors(marker_mutation))

    source_line = git_text(repo, f"{BASE}/source_sha256.txt").strip()
    _, claimed_path = source_line.split(maxsplit=1)
    source_tracked_at_pin = (
        subprocess.run(
            ["git", "-C", str(repo), "cat-file", "-e", f"{PIN}:{claimed_path}"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=False,
        ).returncode
        == 0
    )
    source_currently_present = (repo / claimed_path).is_file()
    cited_files = {}
    for name in ("generated_rules.json", "typed_rules.json"):
        cited_files[name] = (
            subprocess.run(
                ["git", "-C", str(repo), "cat-file", "-e", f"{PIN}:{BASE}/{name}"],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                check=False,
            ).returncode
            == 0
        )

    result = {
        "subject_date": PIN,
        "exact_arithmetic": "Python arbitrary-precision integers only; no floats",
        "static_inventory": static,
        "opposite_direction_macro_leg": {
            "exhaustive_D_range": [1, args.max_exhaustive_d],
            "exhaustive_generalized_states_checked": exhaustive_cases,
            "wrong_carry_branches_checked": wrong_carries,
            "adversarial_D_range": [args.max_exhaustive_d + 1, args.max_orbit_d],
            "adversarial_generalized_states_checked": adversarial_cases,
            "result": "all expected canonical transitions licensed exactly",
        },
        "counter_bisimulation_leg": {
            "reverse_exhaustive_range": [args.counter_max, 0],
            "values_checked": counter_cases,
            "power_of_two_edge_values_through_256_bits": len(edge_values),
            "result": "+581 and conditional -1419 exact on tested domain",
        },
        "mutation_teeth_rejected": {
            "deposit_digit_flip": deposit_rejected,
            "subtraction_finish_index": counter_rejected,
            "delimiter_deletion": marker_rejected,
        },
        "reproducibility_findings": {
            "source_sha256_claim": {
                "claimed_path": claimed_path,
                "source_tracked_at_pin": source_tracked_at_pin,
                "source_present_in_sanctioned_worktree": source_currently_present,
                "digest_recomputable_from_frozen_bytes": source_tracked_at_pin,
            },
            "cited_generated_rule_files_present_at_pin": cited_files,
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, indent=2, sort_keys=True))

    hard_checks = [
        len(compact) == compact_doc["count"] == 223,
        len(counter) == counter_doc["count"] == 91,
        static["compact_hash_matches"],
        static["counter_hash_matches"],
        static["counter_rules_each_occur_once_in_compact"],
        not static["static_errors"],
        not unexpected_nondeterminism,
        deposit_rejected,
        counter_rejected,
        marker_rejected,
    ]
    return 0 if all(hard_checks) else 2


if __name__ == "__main__":
    raise SystemExit(main())
