#!/usr/bin/env python3
"""PR-2 filing-readiness driver for R-7/R-8/R-9 (Tier-0 evidence).

Exact Python integers, standard library only.  This reruns six budget rows,
the two licensed rows at t* +/- 3, the stated defect/non-defect checks, a
synthetic planted harness control, and a predeclared 12/1206-cell slice of
the R-7 search at the full lambda <= 2^17 cap.  It deliberately does not
claim to rerun the archived 1206-cell exhaustion.
"""

import argparse
import json
import sys
from itertools import combinations_with_replacement
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "util"))
from probe_budget_rows import ROWS, conductor


def is_power_of_two(n: int) -> bool:
    return n > 0 and n & (n - 1) == 0


def is_prime_trial(n: int) -> bool:
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def odd_part(n: int) -> int:
    n = abs(n)
    if n == 0:
        return 0
    return n // (n & -n)


def make_alphabet() -> tuple[set[int], list[int]]:
    q = [
        1,
        5,
        13,
        139,
        7153,
        5077565,
        conductor(46, 29),
        conductor(65, 41),
        conductor(84, 53),
    ]
    alphabet: set[int] = set()
    for length in (1, 2, 3):
        for letters in combinations_with_replacement(q, length):
            word = 1
            for value in letters:
                word *= value
            for gamma in range(94 * length):
                alphabet.add(word * 3**gamma)
    assert len(alphabet) == 46530
    return alphabet, q


def search_cell(base: int, D: int, alphabet: set[int], cap: int) -> list[dict]:
    hits = []
    for lam in range(1, cap + 1):
        ld = lam * D
        for sign in (-1, 1):
            op = odd_part(base + sign * ld)
            if op in alphabet:
                hits.append({"lambda": lam, "sign": sign, "odd_part": str(op)})
    return hits


def budget_rows() -> tuple[list[dict], list[dict]]:
    rows = []
    mutations = []
    for current, previous, expected_floor, expected_ceil, role in ROWS:
        A, K = current
        Ap, Kp = previous
        D, Dp = conductor(A, K), conductor(Ap, Kp)
        t = A + Ap - 2
        denominator = D * Dp
        q, rem = divmod(1 << t, denominator)
        ceil = q + (rem != 0)
        assert (q, ceil) == (expected_floor, expected_ceil)
        assert 0 < rem < denominator
        row = {
            "current": [A, K], "previous": [Ap, Kp], "t_star": t,
            "floor": q, "ceil": ceil, "remainder": str(rem), "role": role,
        }
        rows.append(row)
        if role.startswith("licensed"):
            controls = []
            for dt in (-3, 0, 3):
                fq, fr = divmod(1 << (t + dt), denominator)
                controls.append({
                    "delta_t": dt,
                    "floor": fq,
                    "ceil": fq + (fr != 0),
                    "remainder": str(fr),
                })
            assert controls[0]["ceil"] < ceil < controls[2]["ceil"]
            mutations.append({"current": [A, K], "controls": controls})
    return rows, mutations


def species_checks() -> dict:
    witnesses = {
        7: {"a": 3, "b": 0, "decorator": 1},
        11: {"a": 4, "b": 3, "decorator": 1},
        25: {"a": 1, "b": 3, "decorator": 1},
        47: {"a": 7, "b": 4, "decorator": 1},
        73: {"a": 3, "b": 4, "decorator": 1},
        75: {"a": 1, "b": 3, "decorator": 3},
    }
    for n, w in witnesses.items():
        assert n == w["decorator"] * abs(2 ** w["a"] - 3 ** w["b"])

    # 463, side 2^a-3^b: b=0 gives 2^a=464, impossible.  For b>=1,
    # mod 3 makes a even; the small case a=2 fails directly, and mod 8
    # makes b even for a>=4.  Difference-of-squares primality would force
    # 2^(a/2+1)=464, also impossible.
    assert is_prime_trial(463)
    assert not is_power_of_two(464)
    assert 2**2 - 463 not in {3**b for b in range(20)}
    assert 463 % 3 == 1 and 463 % 8 == 7
    assert 464 != 1 << ((464).bit_length() - 1)
    # Side 3^b-2^a: mod 3 makes a odd; for a>=3, mod 8 would require a
    # power of 3 congruent to 7.  The only small odd a is a=1, requiring
    # 3^b=465.
    assert {pow(3, b, 8) for b in range(1, 5)} == {1, 3}
    assert 3**5 < 465 < 3**6

    # 3 | 17787 forces b=0 in either signed defect equation, since 2^a
    # is nonzero mod 3.  The only positive remaining candidate is 17788.
    assert 17787 % 3 == 0 and not is_power_of_two(17788)

    # Only the stated side of 4571 is closed: for a>=3,
    # 2^a-3^b=4571 would require 3^b == 5 mod 8.  Check a<3 directly.
    assert 4571 % 8 == 3
    assert 5 not in {pow(3, b, 8) for b in range(1, 5)}
    assert all((1 << a) - 4571 not in {3**b for b in range(20)} for a in range(3))

    return {
        "base_members": {str(n): w for n, w in witnesses.items()},
        "463_nondefect_both_sides": True,
        "17787_nondefect_both_sides": True,
        "4571_2power_minus_3power_side_excluded_mod8": True,
        "4571_3power_minus_2power_side": "OPEN -- deliberately not claimed",
    }


def no_go_slice() -> dict:
    alphabet, q = make_alphabet()
    D8 = conductor(149, 94)
    D7, D6, D5, D4, D3 = (
        conductor(84, 53), conductor(65, 41), conductor(46, 29),
        conductor(27, 17), conductor(19, 12),
    )
    legs = [1, D7, D6, D5, D4, D3, 139, 13, 5]
    cells = [
        (0, legs[0]), (1, legs[1]), (2, legs[2]), (3, legs[3]),
        (10, legs[4]), (20, legs[5]), (40, legs[6]), (60, legs[7]),
        (80, legs[8]), (100, legs[0]), (120, legs[1]), (133, legs[2]),
    ]
    cap = 1 << 17
    rows = []
    for s, leg in cells:
        hits = search_cell(463 * (1 << s) * leg, D8, alphabet, cap)
        assert hits == []
        rows.append({"offset": s, "leg": str(leg), "lambda_cap": cap, "hits": hits})

    # Harness plant: same membership/search code, with a known alphabet
    # odd part at lambda=2 on the minus leg.
    planted_u = 5 * 3**2
    planted_base = 2 * D8 + planted_u
    planted_hits = search_cell(planted_base, D8, alphabet, 8)
    expected = {"lambda": 2, "sign": -1, "odd_part": str(planted_u)}
    assert expected in planted_hits
    return {
        "D8": str(D8),
        "Q8": [str(x) for x in q],
        "alphabet_size": len(alphabet),
        "full_grid_cells_recorded_elsewhere": 134 * 9,
        "slice_cells_checked": len(rows),
        "slice": rows,
        "all_slice_hits_zero": True,
        "planted_control": {"expected": expected, "all_hits": planted_hits, "recovered": True},
        "scope_warning": "12-cell slice only; not a rerun of the recorded 1206-cell exhaustion",
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", default=None)
    args = ap.parse_args()
    rows, mutations = budget_rows()
    payload = {
        "probe": "PR-2 filing-readiness evidence",
        "budget_rows": rows,
        "licensed_t_star_mutations": mutations,
        "extension_rung_N5_licensing": "NOT ESTABLISHED",
        "species": species_checks(),
        "r7_slice": no_go_slice(),
        "all_executed_checks_pass": True,
    }
    if args.output:
        with open(args.output, "w", encoding="utf-8") as fh:
            json.dump(payload, fh, indent=2, sort_keys=True)
            fh.write("\n")
    print("PASS: budget pair/mutations, species riders, planted control, and 12/1206 full-cap spot cells")


if __name__ == "__main__":
    main()
