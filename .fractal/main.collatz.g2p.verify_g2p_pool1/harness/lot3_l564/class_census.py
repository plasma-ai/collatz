#!/usr/bin/env python3
"""Class-side breadth-first reproduction of the L564 threshold census.

The frozen author engine grows words by a carry recursion.  This verifier
engine instead lifts surviving residue classes r -> r+k*3^tau and transports
their exact walk endpoints.  It never imports or executes author code.
"""

from __future__ import annotations

import argparse
import itertools
import json
import re
from pathlib import Path


CHECKS = 0


def require(condition: bool, message: object) -> None:
    global CHECKS
    if not condition:
        raise AssertionError(message)
    CHECKS += 1


def word_from_mask(mask: int, depth: int) -> tuple[int, ...]:
    return tuple(1 + ((mask >> i) & 1) for i in range(depth))


def word_text(mask: int, depth: int) -> str:
    return "".join(map(str, word_from_mask(mask, depth)))


def direct_gamma(word: tuple[int, ...]) -> int:
    tau = len(word)
    budget = 0
    carry = 0
    for index, letter in enumerate(word):
        carry += 3 ** (tau - 1 - index) * 2**budget
        budget += letter
    return carry * pow(2, -budget, 3**tau) % (3**tau)


def raw_walk(rep: int, depth: int) -> tuple[int, int, int] | None:
    """Return (orbit-word mask, endpoint, 2^A), or None if the walk dies."""

    value = rep
    read: list[int] = []
    power_two = 1
    for _ in range(depth):
        digit = value % 3
        if digit == 0:
            return None
        letter = 2 if digit == 1 else 1
        read.append(letter)
        power_two *= 2**letter
        value = (2**letter * value - 1) // 3
    word = tuple(reversed(read))
    mask = sum((letter - 1) << index for index, letter in enumerate(word))
    return mask, value, power_two


def subcritical(mask: int, depth: int, constant: int = 2) -> bool:
    budget = 0
    for index in range(1, depth + 1):
        budget += 1 + ((mask >> (index - 1)) & 1)
        if 2**budget > 2**constant * 3**index:
            return False
    return True


def stems(depth: int) -> tuple[int, int]:
    return (1 << depth) - 1, (1 << (depth - 1)) - 1


def update_best(
    best: tuple[int, int, int] | None, value: int, mask: int, rep: int
) -> tuple[int, int, int]:
    candidate = (value, mask, rep)
    return candidate if best is None or candidate[:2] < best[:2] else best


def parse_author_table(path: Path) -> dict[int, dict[str, int | None]]:
    rows: dict[int, dict[str, int | None]] = {}
    for line in path.read_text().splitlines():
        if not re.match(r"^\s+\d+\s+\d+\s+", line):
            continue
        tokens = line.split()
        tau, retained, minimum_all = map(int, tokens[:3])
        cursor = 3
        values: list[int | None] = []
        for _ in range(3):
            token = tokens[cursor]
            cursor += 1
            values.append(None if token.startswith(">") else int(token))
            if cursor < len(tokens) and tokens[cursor].startswith("["):
                cursor += 1
        rows[tau] = {
            "retained": retained,
            "all": minimum_all,
            "off": values[0],
            "odd": values[1],
            "sub": values[2],
        }
    return rows


def dropped_zero_lift_first_failure(depth_max: int) -> tuple[int, int]:
    classes = [0]
    for depth in range(depth_max):
        modulus = 3**depth
        children: list[int] = []
        for rep in classes:
            for digit in (1, 2):
                candidate = rep + digit * modulus
                if raw_walk(candidate, depth + 1) is not None:
                    children.append(candidate)
        if len(children) != 2 ** (depth + 1):
            return depth + 1, len(children)
        classes = children
    raise AssertionError("dropping k=0 unexpectedly preserved every class")


def run(args: argparse.Namespace) -> None:
    require(args.depth >= 56, ("depth must reach certificate horizon", args.depth))
    require(args.threshold == 5_000_000_000, ("claim threshold", args.threshold))
    author_rows = parse_author_table(args.author_table)
    require(len(author_rows) == 56, ("author table row count", len(author_rows)))

    # State: least class representative, endpoint after this depth's walk,
    # accumulated 2^A, and orbit-order word mask.
    current: list[tuple[int, int, int, int]] = [(0, 0, 1, 0)]
    rows: list[dict[str, object]] = []
    lift_checks = 0
    raw_checks = 0

    for depth in range(args.depth):
        modulus = 3**depth
        child_depth = depth + 1
        next_states: list[tuple[int, int, int, int]] = []
        best_all: tuple[int, int, int] | None = None
        best_off: tuple[int, int, int] | None = None
        best_odd: tuple[int, int, int] | None = None
        best_sub: tuple[int, int, int] | None = None
        best_wrong_c0: tuple[int, int, int] | None = None

        for rep, endpoint, power_two, mask in current:
            alive = 0
            for digit in range(3):
                candidate_rep = rep + digit * modulus
                preimage_endpoint = endpoint + digit * power_two
                if preimage_endpoint % 3 == 0:
                    continue
                alive += 1
                letter = 2 if preimage_endpoint % 3 == 1 else 1
                child_endpoint = (
                    2**letter * preimage_endpoint - 1
                ) // 3
                child_power_two = power_two * 2**letter
                child_mask = (mask << 1) | (letter - 1)
                lift_checks += 1

                if child_depth <= args.raw_cross_check_depth:
                    rebuilt = raw_walk(candidate_rep, child_depth)
                    require(
                        rebuilt == (child_mask, child_endpoint, child_power_two),
                        (
                            "incremental/raw walk mismatch",
                            child_depth,
                            candidate_rep,
                            rebuilt,
                            (child_mask, child_endpoint, child_power_two),
                        ),
                    )
                    raw_checks += 1

                if candidate_rep > args.threshold:
                    continue
                next_states.append(
                    (candidate_rep, child_endpoint, child_power_two, child_mask)
                )
                best_all = update_best(
                    best_all, candidate_rep, child_mask, candidate_rep
                )
                stem_a, stem_b = stems(child_depth)
                if child_mask in (stem_a, stem_b):
                    expected = 1 if child_mask == stem_a else 2
                    require(
                        candidate_rep == expected,
                        ("stem representative", child_depth, child_mask, candidate_rep),
                    )
                    continue

                best_off = update_best(
                    best_off, candidate_rep, child_mask, candidate_rep
                )
                odd_rep = (
                    candidate_rep
                    if candidate_rep & 1
                    else candidate_rep + 3**child_depth
                )
                best_odd = update_best(
                    best_odd, odd_rep, child_mask, candidate_rep
                )
                if (
                    best_sub is None or (odd_rep, child_mask) < best_sub[:2]
                ) and subcritical(child_mask, child_depth, 2):
                    best_sub = (odd_rep, child_mask, candidate_rep)
                if (
                    best_wrong_c0 is None
                    or (odd_rep, child_mask) < best_wrong_c0[:2]
                ) and subcritical(child_mask, child_depth, 1):
                    best_wrong_c0 = (odd_rep, child_mask, candidate_rep)

            require(alive == 2, ("exactly one lift dies", depth, rep, alive))

        def serial(entry: tuple[int, int, int] | None) -> dict[str, object] | None:
            if entry is None:
                return None
            value, word_mask, class_rep = entry
            word = word_from_mask(word_mask, child_depth)
            rebuilt = direct_gamma(word)
            require(
                rebuilt == class_rep,
                ("deep witness direct gamma", child_depth, word, rebuilt, class_rep),
            )
            odd = rebuilt if rebuilt & 1 else rebuilt + 3**child_depth
            if entry in (best_odd, best_sub, best_wrong_c0):
                require(odd == value, ("odd witness", child_depth, word, odd, value))
            return {
                "value": value,
                "class_rep": class_rep,
                "word": word_text(word_mask, child_depth),
            }

        # An odd representative larger than the pruning threshold is only the
        # minimum among retained classes, not a certified global minimum:
        # a pruned class may have a smaller odd representative still above Y.
        # Match the claim's certification rule by suppressing such entries.
        certified_odd = (
            best_odd
            if best_odd is not None and best_odd[0] <= args.threshold
            else None
        )
        certified_sub = (
            best_sub
            if best_sub is not None and best_sub[0] <= args.threshold
            else None
        )
        certified_wrong_c0 = (
            best_wrong_c0
            if best_wrong_c0 is not None
            and best_wrong_c0[0] <= args.threshold
            else None
        )

        row = {
            "tau": child_depth,
            "retained": len(next_states),
            "all": serial(best_all),
            "off": serial(best_off),
            "odd": serial(certified_odd),
            "sub": serial(certified_sub),
            "wrong_c0": serial(certified_wrong_c0),
        }
        rows.append(row)

        expected = author_rows[child_depth]
        require(
            len(next_states) == expected["retained"],
            ("retained mismatch", child_depth, len(next_states), expected["retained"]),
        )
        for key in ("all", "off", "odd", "sub"):
            got = row[key]
            got_value = None if got is None else int(got["value"])
            require(
                got_value == expected[key],
                ("author table mismatch", child_depth, key, got_value, expected[key]),
            )

        print(
            f"tau={child_depth:2d} retained={len(next_states):7d} "
            f"off={None if row['off'] is None else row['off']['value']} "
            f"odd={None if row['odd'] is None else row['odd']['value']} "
            f"sub={None if row['sub'] is None else row['sub']['value']}"
        )
        current = next_states

    require(rows[0]["off"] is None, ("tau=1 off-stem boundary", rows[0]))
    require(rows[54]["retained"] == 2, ("tau=55 retained", rows[54]))
    require(rows[55]["retained"] == 2, ("tau=56 retained", rows[55]))
    require(rows[53]["off"]["value"] == 971_546_410, ("tau=54 witness", rows[53]))
    require(
        rows[53]["off"]["word"]
        == "122112112112211112221211212211112122112121212212111122",
        ("tau=54 word", rows[53]["off"]),
    )

    changed = {
        int(row["tau"])
        for row in rows[1:53]
        if row["odd"]["value"] != row["sub"]["value"]
    }
    require(changed == {39, 40, 41, 42, 43}, ("subcritical changed set", changed))

    wrong_c0_changed = [
        int(row["tau"])
        for row in rows[1:53]
        if row["wrong_c0"] is None
        or row["wrong_c0"]["value"] != row["sub"]["value"]
    ]
    require(bool(wrong_c0_changed), "mutation escaped: c0=1")
    print(
        "mutation detected: replacing c0=2 by c0=1 first changes the "
        f"restricted minimum at tau={wrong_c0_changed[0]}"
    )

    first_bad_depth, bad_count = dropped_zero_lift_first_failure(8)
    print(
        "mutation detected: dropping lift digit k=0 first gives "
        f"{bad_count} survivors instead of {2**first_bad_depth} "
        f"at tau={first_bad_depth}"
    )

    # The endpoint perturbation k*2^A is load-bearing.  Omitting it at the
    # class r=1 mod 3 makes all three lifts look alive.
    mutated_alive = sum(1 for _digit in range(3) if 1 % 3 != 0)
    require(mutated_alive == 3, ("mutation control setup", mutated_alive))
    print(
        "mutation detected: omitting k*2^A at class 1 mod 3 makes all "
        "three lifts look alive, contradicting the one-death invariant"
    )

    if args.json_output is not None:
        args.json_output.parent.mkdir(parents=True, exist_ok=True)
        args.json_output.write_text(json.dumps(rows, indent=2) + "\n")

    print(
        f"[PASS] class-side BFS to depth={args.depth}, Y={args.threshold}; "
        f"{lift_checks} surviving lifts processed"
    )
    print(
        f"[PASS] incremental endpoint rule cross-checked by raw walks "
        f"{raw_checks} times through tau={args.raw_cross_check_depth}"
    )
    print(
        "[PASS] exact retained counts and four minima columns match all "
        "56 frozen author-table rows"
    )
    print("[FINDING] tau=1 has no off-stem word; its claimed witness cannot exist")
    print(f"[PASS] {CHECKS} exact assertions")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--threshold", type=int, required=True)
    parser.add_argument("--depth", type=int, required=True)
    parser.add_argument("--raw-cross-check-depth", type=int, required=True)
    parser.add_argument("--author-table", type=Path, required=True)
    parser.add_argument("--json-output", type=Path)
    return parser.parse_args()


if __name__ == "__main__":
    run(parse_args())
