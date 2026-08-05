#!/usr/bin/env python3
"""Exact checks for the N25 excursion-bridge/saturation draft.

All decision arithmetic is integer arithmetic.  The quantified proof is the
N25 package in ``../../derivation.md``; this driver checks the finite
identities, exhausts a declared schedule box, replays exact boundary bridges,
and runs three subprocess-isolated mutations.  Outputs default beside this
file and can be redirected by a verifier.

Re-run (standard library only):

  python3 bridge_residue_saturation.py --out-dir <scratch-dir>
"""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import math
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path


def shortcut(n: int, mutation: str | None = None) -> int:
    if n <= 0:
        raise ValueError("shortcut expects a positive integer")
    if n % 2 == 0:
        return n // 2
    return (3 * n + 1) // 2


def cylinder(word: tuple[int, ...], mutation: str | None = None) -> tuple[int, int]:
    """Return (odd count, L601 carry) for a finite parity word."""
    odd = 0
    carry = 0
    for q, bit in enumerate(word):
        if bit not in (0, 1):
            raise ValueError("word is not binary")
        if bit:
            odd += 1
            carry = 3 * carry
            if mutation != "drop_carry_plus_one":
                carry += 1 << q
    return odd, carry


def parity_prefix(seed: int, length: int, mutation: str | None = None) -> tuple[int, ...]:
    z = seed
    bits: list[int] = []
    for _ in range(length):
        bits.append(z & 1)
        z = shortcut(z, mutation)
    return tuple(bits)


def iterate_word(seed: int, word: tuple[int, ...], mutation: str | None = None) -> int:
    z = seed
    for bit in word:
        if (z & 1) != bit:
            raise AssertionError("seed does not realize requested word")
        z = shortcut(z, mutation)
    return z


def weak_compositions(total: int, parts: int):
    """Yield all weak compositions in lexicographic cut-position order."""
    if parts == 1:
        yield (total,)
        return
    # Stars-and-bars: choose the bar positions among total+parts-1 slots.
    for bars in itertools.combinations(range(total + parts - 1), parts - 1):
        prev = -1
        values = []
        for bar in bars + (total + parts - 1,):
            values.append(bar - prev - 1)
            prev = bar
        yield tuple(values)


def schedule_word(hs: tuple[int, ...]) -> tuple[int, ...]:
    bits: list[int] = []
    for h in hs:
        bits.append(0)
        bits.extend([1] * h)
    return tuple(bits)


def schedule_residue(hs: tuple[int, ...], mutation: str | None = None) -> tuple[int, int]:
    word = schedule_word(hs)
    odd, carry = cylinder(word, mutation)
    exponent = len(word) + 1
    if mutation == "forget_endpoint_bit":
        exponent -= 1
    modulus = 1 << exponent
    if mutation == "erase_carry_state":
        residue = 0
    else:
        residue = (-carry * pow(pow(3, odd), -1, modulus)) % modulus
    return residue, modulus


def boundaries(count: int) -> list[int]:
    vals = [1]
    while len(vals) < count:
        vals.append((3 * vals[-1] + 1) // 2)
    return vals


def check_cylinder(mutation: str | None) -> tuple[dict[str, bool], dict]:
    telescope = True
    prefix_match = True
    residue_bijection = True
    cases = 0
    for seed in range(1, 2001):
        z = seed
        bits: list[int] = []
        for q in range(1, 19):
            bits.append(z & 1)
            z = shortcut(z, mutation)
            odd, carry = cylinder(tuple(bits), mutation)
            telescope &= (1 << q) * z == pow(3, odd) * seed + carry
            prefix_match &= tuple(bits) == parity_prefix(seed, q, mutation)
            cases += 1
    bijection_words = 0
    for length in range(1, 13):
        modulus = 1 << length
        seen: set[int] = set()
        for mask in range(modulus):
            word = tuple((mask >> q) & 1 for q in range(length))
            odd, carry = cylinder(word, mutation)
            residue = (-carry * pow(pow(3, odd), -1, modulus)) % modulus
            seed = residue if residue else modulus
            residue_bijection &= parity_prefix(seed, length, mutation) == word
            residue_bijection &= residue not in seen
            seen.add(residue)
            bijection_words += 1
        residue_bijection &= len(seen) == modulus
    return (
        {
            "CYLINDER_TELESCOPE": telescope,
            "CYLINDER_PREFIX_REPLAY": prefix_match,
            "CYLINDER_RESIDUE_BIJECTION": residue_bijection,
        },
        {"seed_prefix_cases": cases, "bijection_words": bijection_words},
    )


def check_block_residue(mutation: str | None) -> tuple[dict[str, bool], dict]:
    law = True
    local_even_pass_law = True
    cases = 0
    local_cases = 0
    for d in range(1, 6):
        for g in range(1, 6):
            for dp in range(1, 6):
                modulus = 1 << (g + dp)
                rhs = ((1 - (1 << g)) * pow(pow(3, d), -1, modulus)) % modulus
                target = (1,) * d + (0,) * g + (1,) * dp
                for h_value in range(1, modulus, 2):
                    start = (1 << d) * h_value - 1
                    realizes = parity_prefix(start, len(target), mutation) == target
                    congruent = h_value % modulus == rhs
                    law &= realizes == congruent
                    cases += 1
    for x in range(2, 10002, 2):
        y = x // 2
        h = 0
        z = y
        while z & 1:
            z = shortcut(z, mutation)
            h += 1
        modulus = 1 << (h + 2)
        local_even_pass_law &= x % modulus == ((1 << (h + 1)) - 2) % modulus
        local_cases += 1
    return (
        {
            "BLOCK_RESIDUE_EQUIVALENCE": law,
            "EVEN_PASS_LOCAL_RESIDUE": local_even_pass_law,
        },
        {"block_residue_cases": cases, "local_even_sources": local_cases},
    )


def check_schedule_tree(
    mutation: str | None, m_max: int, o_max: int
) -> tuple[dict[str, bool], dict]:
    counts_correct = True
    residues_injective = True
    word_replay = True
    endpoint_even = True
    cylinder_endpoint = True
    affine_lift = True
    pair_nonempty = True
    total_leaves = 0
    layer_rows = []
    for m in range(1, m_max + 1):
        for o in range(o_max + 1):
            seen: dict[int, tuple[int, ...]] = {}
            leaves = 0
            for hs in weak_compositions(o, m):
                word = schedule_word(hs)
                residue, modulus = schedule_residue(hs, mutation)
                # Select a positive representative; for residue zero use one modulus.
                seed = residue if residue > 0 else modulus
                replay = parity_prefix(seed, len(word) + 1, mutation)
                word_replay &= replay[: len(word)] == word
                endpoint_even &= replay[-1] == 0
                if residue in seen and seen[residue] != hs:
                    residues_injective = False
                seen[residue] = hs
                try:
                    end = iterate_word(seed, word, mutation)
                except AssertionError:
                    word_replay = False
                    end = -1
                odd, carry = cylinder(word, mutation)
                cylinder_endpoint &= (
                    end >= 0
                    and (1 << len(word)) * end == pow(3, odd) * seed + carry
                    and end % 2 == 0
                )
                # The next representative of the same cylinder realizes the
                # same word.  Subtraction of the two prefix identities gives
                # this exact positive affine separation.
                z_lo = seed
                z_hi = seed + modulus
                ones_so_far = 0
                for prefix_length, bit in enumerate(word, start=1):
                    if (z_lo & 1) != bit or (z_hi & 1) != bit:
                        affine_lift = False
                        break
                    z_lo = shortcut(z_lo, mutation)
                    z_hi = shortcut(z_hi, mutation)
                    ones_so_far += bit
                    expected_numer = modulus * pow(3, ones_so_far)
                    affine_lift &= expected_numer % (1 << prefix_length) == 0
                    affine_lift &= z_hi - z_lo == expected_numer // (1 << prefix_length)
                leaves += 1
            expected = math.comb(m + o - 1, m - 1)
            counts_correct &= leaves == expected and len(seen) == expected
            pair_nonempty &= leaves > 0
            total_leaves += leaves
            layer_rows.append({"m": m, "o": o, "leaves": leaves, "expected": expected})
    return (
        {
            "SCHEDULE_LAYER_COUNTS": counts_correct,
            "SCHEDULE_RESIDUE_INJECTIVE": residues_injective,
            "SCHEDULE_WORD_REPLAY": word_replay,
            "SCHEDULE_ENDS_EVEN": endpoint_even,
            "SCHEDULE_CYLINDER_ENDPOINT": cylinder_endpoint,
            "SCHEDULE_AFFINE_LIFT": affine_lift,
            "ALL_M_O_PAIRS_NONEMPTY": pair_nonempty,
        },
        {"m_max": m_max, "o_max": o_max, "total_leaves": total_leaves, "layers": layer_rows},
    )


def write_schedule_witnesses(
    out_dir: Path, mutation: str | None, m_max: int, o_max: int
) -> int:
    """Serialize every exhausted leaf so the witness object is inspectable."""
    path = out_dir / "schedule_residues.tsv"
    rows = 0
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t")
        writer.writerow(["m", "o", "h_vector", "word", "residue", "modulus"])
        for m in range(1, m_max + 1):
            for o in range(o_max + 1):
                for hs in weak_compositions(o, m):
                    word = schedule_word(hs)
                    residue, modulus = schedule_residue(hs, mutation)
                    writer.writerow(
                        [m, o, ",".join(map(str, hs)), "".join(map(str, word)), residue, modulus]
                    )
                    rows += 1
    return rows


def next_even_source(x: int) -> tuple[int, int, tuple[int, ...]]:
    if x % 2:
        raise ValueError("expected an even source")
    bits = [0]
    z = x // 2
    h = 0
    while z & 1:
        bits.append(1)
        z = (3 * z + 1) // 2
        h += 1
    return z, h, tuple(bits)


def check_two_pass_certificate() -> tuple[dict[str, bool], dict]:
    vals = [1]
    while vals[-1] < 128:
        vals.append((3 * vals[-1] + 1) // 2)
    even_below = [n for n in vals if n < 128 and n % 2 == 0]
    expected_even_below = [2, 8, 12, 18, 62]
    replay: dict[int, tuple[int, int]] = {}
    for start in even_below:
        first, _h1, _w1 = next_even_source(start)
        second, _h2, _w2 = next_even_source(first)
        replay[start] = (first, second)
    expected_replay = {
        2: (2, 2),
        8: (4, 2),
        12: (6, 8),
        18: (14, 26),
        62: (242, 182),
    }
    return (
        {
            "TWO_PASS_CONSTANT_CERTIFICATE": 2145 * 243 < 256 * 2048,
            "TWO_PASS_RESIDUAL_COMPLETE": even_below == expected_even_below
            and replay == expected_replay,
        },
        {
            "even_boundaries_below_128": even_below,
            "two_pass_replay": {str(k): list(v) for k, v in replay.items()},
            "cross_products": [2145 * 243, 256 * 2048],
        },
    )


def check_boundary_grid(a_max: int, m_max: int) -> tuple[dict[str, bool], dict]:
    vals = boundaries(a_max)
    thin_to_b = {2 * n: b for b, n in enumerate(vals, start=1)}
    bridge_identity = True
    bridge_residue = True
    ascent_free = True
    one_pass_ascent_free = True
    two_pass_ascent_free = True
    examined_exits = 0
    pass_transitions = 0
    hits: list[dict[str, int]] = []
    ascent_witnesses: list[dict[str, int]] = []

    for a, start in enumerate(vals, start=1):
        if start % 2 or start == 2:
            continue
        examined_exits += 1
        z = start
        word: tuple[int, ...] = ()
        for m in range(1, m_max + 1):
            z, _h, block = next_even_source(z)
            word += block
            pass_transitions += 1
            odd, carry = cylinder(word)
            bridge_identity &= (1 << len(word)) * z == pow(3, odd) * start + carry
            if z in thin_to_b:
                b = thin_to_b[z]
                bridge_residue &= (
                    pow(3, odd) * start + carry
                ) % (1 << (len(word) + 1)) == 0
                row = {"a": a, "b": b, "m": m, "s": len(word), "o": odd}
                hits.append(row)
                if b > a:
                    ascent_free = False
                    ascent_witnesses.append(row)
                    if m == 1:
                        one_pass_ascent_free = False
                    if m == 2:
                        two_pass_ascent_free = False
            if z == 2:
                break
    return (
        {
            "BOUNDARY_BRIDGE_IDENTITY": bridge_identity,
            "BOUNDARY_HIT_EXTRA_BIT": bridge_residue,
            "GRID_NO_ASCENDING_HIT": ascent_free,
            "GRID_NO_ONE_PASS_ASCENT": one_pass_ascent_free,
            "GRID_NO_TWO_PASS_ASCENT": two_pass_ascent_free,
        },
        {
            "a_max": a_max,
            "target_b_max": a_max,
            "m_max": m_max,
            "even_boundary_exits": examined_exits,
            "pass_transitions": pass_transitions,
            "thin_hits": len(hits),
            "hit_direction_counts": dict(Counter("ascending" if r["b"] > r["a"] else "equal" if r["b"] == r["a"] else "descending" for r in hits)),
            "max_hit_b": max((r["b"] for r in hits), default=0),
            "first_hits": hits[:40],
            "ascent_witnesses": ascent_witnesses[:10],
            "scope": "Exact only for a,b <= a_max and first m_max later even passes; not an asymptotic theorem.",
        },
    )


MUTATIONS = {
    "drop_carry_plus_one": "CYLINDER_TELESCOPE",
    "forget_endpoint_bit": "SCHEDULE_ENDS_EVEN",
    "erase_carry_state": "SCHEDULE_RESIDUE_INJECTIVE",
}


def run_mutations(script: Path, out_dir: Path) -> tuple[dict[str, bool], list[dict]]:
    receipts = []
    predicates: dict[str, bool] = {}
    for mutation, named_predicate in MUTATIONS.items():
        mut_out = out_dir / "mutations" / mutation
        cmd = [
            sys.executable,
            str(script),
            "--out-dir",
            str(mut_out),
            "--internal-mutation",
            mutation,
            "--no-mutations",
            "--m-max",
            "5",
            "--o-max",
            "7",
            "--grid-a-max",
            "200",
            "--grid-m-max",
            "20",
        ]
        proc = subprocess.run(cmd, text=True, capture_output=True, check=False)
        result_path = mut_out / "result.json"
        result = json.loads(result_path.read_text()) if result_path.exists() else {}
        observed = result.get("predicates", {}).get(named_predicate)
        fired = proc.returncode != 0 and observed is False
        key = f"MUTATION_{mutation.upper()}_FIRES_{named_predicate}"
        predicates[key] = fired
        receipts.append(
            {
                "mutation": mutation,
                "named_predicate": named_predicate,
                "returncode": proc.returncode,
                "observed": observed,
                "fired": fired,
                "stdout_tail": proc.stdout[-1000:],
                "stderr_tail": proc.stderr[-1000:],
            }
        )
    return predicates, receipts


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-dir", type=Path, default=Path(__file__).resolve().parent / "output")
    parser.add_argument("--m-max", type=int, default=7)
    parser.add_argument("--o-max", type=int, default=10)
    parser.add_argument("--grid-a-max", type=int, default=25000)
    parser.add_argument("--grid-m-max", type=int, default=64)
    parser.add_argument("--internal-mutation", choices=sorted(MUTATIONS))
    parser.add_argument("--no-mutations", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)
    mutation = args.internal_mutation

    predicates: dict[str, bool] = {}
    details: dict[str, object] = {}
    for name, checker in (
        ("cylinder", lambda: check_cylinder(mutation)),
        ("block", lambda: check_block_residue(mutation)),
        ("schedule", lambda: check_schedule_tree(mutation, args.m_max, args.o_max)),
    ):
        local_predicates, local_details = checker()
        predicates.update(local_predicates)
        details[name] = local_details

    # The grid checks the actual plus map.  It is a finite calibration and is
    # not the object altered by the schedule-tree mutations.
    grid_predicates, grid_details = check_boundary_grid(args.grid_a_max, args.grid_m_max)
    predicates.update(grid_predicates)
    details["boundary_grid"] = grid_details
    two_pass_predicates, two_pass_details = check_two_pass_certificate()
    predicates.update(two_pass_predicates)
    details["two_pass_certificate"] = two_pass_details

    serialized_rows = write_schedule_witnesses(
        args.out_dir, mutation, args.m_max, args.o_max
    )
    expected_rows = details["schedule"]["total_leaves"]
    predicates["WITNESS_TABLE_COMPLETE"] = serialized_rows == expected_rows
    details["witness_table"] = {
        "path": "schedule_residues.tsv",
        "rows": serialized_rows,
    }

    mutation_receipts: list[dict] = []
    if not args.no_mutations and mutation is None:
        mutation_predicates, mutation_receipts = run_mutations(Path(__file__).resolve(), args.out_dir)
        predicates.update(mutation_predicates)

    result = {
        "mutation": mutation,
        "parameters": {
            "m_max": args.m_max,
            "o_max": args.o_max,
            "grid_a_max": args.grid_a_max,
            "grid_m_max": args.grid_m_max,
        },
        "predicates": predicates,
        "details": details,
        "mutation_receipts": mutation_receipts,
    }
    (args.out_dir / "result.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    failed = sorted(name for name, value in predicates.items() if not value)
    print(json.dumps({"failed": failed, "predicate_count": len(predicates)}, sort_keys=True))
    return 0 if not failed else 1


if __name__ == "__main__":
    raise SystemExit(main())
