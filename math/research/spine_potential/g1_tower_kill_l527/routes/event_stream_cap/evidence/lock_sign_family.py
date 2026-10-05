#!/usr/bin/env python3
"""Exact checks that the pin-parity lock is `k_N` even and that the lock
holds with positive eventual `h` on exactly the `-1` basin.

The output destination is positional and defaults beside this script.  Each
mutation flag reinstates a defeated reading and must exit nonzero.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent

LOCK_LO, LOCK_HI = 65, 85     # past the deepest tested settle time (61)


def orbit(seed: int, steps: int) -> list[int]:
    xs = [seed]
    for _ in range(steps):
        x = xs[-1]
        xs.append((3 * x + 1) // 2 if x % 2 else x // 2)
    return xs


def dictionary(seed: int, clock: int) -> tuple[int, int, int, int, int]:
    xs = orbit(seed, clock)
    ones = sum(1 for x in xs[:-1] if x % 2)
    modulus = 3**ones
    x = xs[clock]
    q = (x + 1) % modulus
    k = (x + 1 - q) // modulus
    h = (1 << clock) * k - seed
    return x, ones, q, k, h


def lock_at(seed: int, clock: int) -> tuple[bool, bool]:
    """(pin-parity lock at this clock, k_N even) — the page says they agree."""
    xs = orbit(seed, clock + 1)
    letter = 1 if xs[clock] % 2 else 0
    _, _, q, k, _ = dictionary(seed, clock)
    lock = (letter == 1 and q % 2 == 0) or (letter == 0 and q % 2 == 1)
    return lock, k % 2 == 0


def eventually_locks(seed: int) -> bool:
    return all(lock_at(seed, clock)[0] for clock in range(LOCK_LO, LOCK_HI))


def cycle_of(seed: int) -> frozenset[int]:
    seen: dict[int, int] = {}
    x = seed
    while x not in seen:
        seen[x] = 1
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    cyc = []
    y = x
    while True:
        cyc.append(y)
        y = (3 * y + 1) // 2 if y % 2 else y // 2
        if y == x:
            break
    return frozenset(cyc)


NEG_ONE = frozenset({-1})


def run(page: Path, lock_positive: bool,
        only_one_inf: bool) -> tuple[dict[str, object], int]:
    text = page.read_text(encoding="utf-8")
    flat = " ".join(text.split())
    face_ok = (
        "the lock at `N` is exactly" in flat
        and "on exactly the words of the `−1` basin" in flat
        and "The sign clause is sharp: `w=1^∞`" in flat
    )

    dict_rows = 0
    dict_failures = 0
    for seed in [s for s in range(-60, 61) if s]:
        for clock in range(0, 34):
            dict_rows += 1
            lock, k_even = lock_at(seed, clock)
            if lock != k_even:
                dict_failures += 1

    basin = [n for n in range(-1, -4001, -1) if cycle_of(n) == NEG_ONE]
    deepest = sorted(basin)[:60]
    basin_lock_failures = sum(1 for n in deepest if not eventually_locks(n))
    basin_h_failures = sum(
        1 for n in deepest if dictionary(n, LOCK_HI - 5)[4] != -n or -n <= 0)
    non_basin = [n for n in range(-1, -4001, -1) if cycle_of(n) != NEG_ONE][:60]
    non_basin_lockers = [n for n in non_basin if eventually_locks(n)]
    family = [-(1 << k) for k in range(1, 12)]
    family += [-( (1 << (k + 1)) + 1) // 3 for k in range(2, 18, 2)]
    family_outside = [n for n in family if cycle_of(n) != NEG_ONE]
    positive_failures = sum(
        1 for n in range(1, 40)
        if not eventually_locks(n) or dictionary(n, LOCK_HI - 5)[4] != -n)

    ok = (
        face_ok
        and dict_failures == 0
        and len(basin) == 1316
        and basin_lock_failures == 0
        and basin_h_failures == 0
        and not non_basin_lockers
        and not family_outside
        and positive_failures == 0
    )
    result: dict[str, object] = {
        "result": "PASS" if ok else "FAIL",
        "scope": "finite controls for the lock dictionary and the basin family; proofs on the page",
        "page": str(page),
        "face_literals_ok": face_ok,
        "dictionary_rows": dict_rows,
        "dictionary_failures": dict_failures,
        "basin_count_to_4000": len(basin),
        "deepest_basin_lock_failures": basin_lock_failures,
        "deepest_basin_h_failures": basin_h_failures,
        "non_basin_lockers": non_basin_lockers,
        "explicit_family_outside_basin": family_outside,
        "positive_seed_failures": positive_failures,
    }
    if lock_positive:
        # mutation: read the lock alone as positive realization; every basin
        # member is a counterexample (locks, yet its seed is negative)
        counterexamples = len(deepest) - basin_lock_failures
        caught = counterexamples > 0
        result["result"] = "EXPECTED_MUTATION_CAUGHT" if caught else "MUTATION_MISSED"
        return result, 1 if caught else 0
    if only_one_inf:
        # mutation: claim 1^inf (seed -1) is the only locking negative word
        others = [n for n in deepest if n != -1 and eventually_locks(n)]
        caught = bool(others)
        result["result"] = "EXPECTED_MUTATION_CAUGHT" if caught else "MUTATION_MISSED"
        return result, 1 if caught else 0
    return result, 0 if ok else 1


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("output", nargs="?", type=Path,
                        default=HERE / "lock_sign_family.json")
    parser.add_argument("--page", type=Path, default=HERE.parent / "_index.md")
    parser.add_argument("--treat-lock-as-positive", action="store_true",
                        help="mutation: lock alone as positive realization; "
                             "must exit 1")
    parser.add_argument("--claim-lock-only-at-one-inf", action="store_true",
                        help="mutation: 1^inf as the only locking negative "
                             "word; must exit 1")
    args = parser.parse_args()
    result, status = run(args.page, args.treat_lock_as_positive,
                         args.claim_lock_only_at_one_inf)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"LOCK_SIGN_FAMILY {result['result']} "
          f"dict_rows={result['dictionary_rows']} "
          f"basin={result['basin_count_to_4000']}")
    return status


if __name__ == "__main__":
    raise SystemExit(main())
