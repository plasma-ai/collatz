#!/usr/bin/env python3
"""PR-3: exact exhaustive DSL and shallow-ambiguity probe.

This is the survey report's Section 6 predicate, extended only to serialize
all pre-registered sharpness counts.  Standard library and exact integers.
"""

from __future__ import annotations

import argparse
import itertools
import json
from collections import defaultdict
from typing import Any


def rung(A: int, K: int) -> tuple[int, int, int]:
    """Return (D, Q, S) for rung (A, K) where D = |2^A - 3^K| and 2^A = Q*D + S."""
    D = abs(2**A - 3**K)
    Q, S = divmod(2**A, D)
    return D, Q, S


def cyclic_consecutive(xs: list[int], M: int) -> bool:
    """Return whether a nonempty sorted subset is one cyclic interval modulo M."""
    if len(xs) <= 1:
        return True
    breaks = 0
    for a, b in itertools.pairwise(xs):
        if b != a + 1:
            breaks += 1
    if (xs[0] - xs[-1]) % M != 1:
        breaks += 1
    return breaks <= 1


def multiplicity(xs: list[int], v: int) -> int:
    """Return how many elements x in xs satisfy x == -1 (mod 2^v)."""
    modulus = 1 << v
    return sum(1 for x in xs if (x + 1) % modulus == 0)


def check_rung_local(A: int, K: int, deep_v: int) -> dict[str, Any]:
    """Exhaustively check local fiber sizes and multiplicities for rung (A, K)."""
    D, Q, S = rung(A, K)
    M = 1 << A
    fib: dict[int, list[int]] = defaultdict(list)
    observable_ok = True
    for x in range(M):
        xh = (D * x) % M
        r = xh % D
        fib[r].append(x)
        if (A, K) == (19, 12):
            observable_ok &= r == (-pow(3, K, D) * ((D * x) // M)) % D
    if len(fib) != D:
        raise AssertionError(f'expected {D} fibers, got {len(fib)}')
    ellmax = max(map(len, fib.values()))
    if ellmax > Q + 1:
        raise AssertionError(f'ellmax={ellmax} exceeds Q + 1 = {Q + 1}')
    if not all(cyclic_consecutive(xs, M) for xs in fib.values()):
        raise AssertionError(f'non-cyclic-consecutive fiber at rung {(A, K)}')
    vmin = (ellmax - 1).bit_length()
    worst_by_v = {}
    for v in sorted({vmin, deep_v}):
        worst = max(multiplicity(xs, v) for xs in fib.values())
        if worst > 1:
            raise AssertionError(f'multiplicity {worst} > 1 at v={v}')
        worst_by_v[str(v)] = worst
    lowered_v = vmin - 1
    lowered_double_fibers = sum(multiplicity(xs, lowered_v) >= 2 for xs in fib.values())
    shallow_v2_double_fibers = sum(multiplicity(xs, 2) >= 2 for xs in fib.values())
    return {
        'A': A,
        'K': K,
        'states': M,
        'fibers': len(fib),
        'D': D,
        'Q': Q,
        'remainder_2A_mod_D': S,
        'ell_max': ellmax,
        'v_min': vmin,
        'deep_v': deep_v,
        'worst_by_v': worst_by_v,
        'lowered_v': lowered_v,
        'lowered_double_fibers': lowered_double_fibers,
        'shallow_v2_double_fibers': shallow_v2_double_fibers,
        'all_fibers_cyclic_consecutive': True,
        'observable_identity': observable_ok,
    }


def check_joint_prefix() -> dict[str, Any]:
    """Exhaustively check joint fibers across rungs (5,3), (8,5), (19,12)."""
    rungs = [(5, 3), (8, 5), (19, 12)]
    M = 1 << 19
    fib: dict[tuple[int, ...], list[int]] = defaultdict(list)
    for x in range(M):
        key = tuple(
            ((abs(2**A - 3**K) * (x % (1 << A))) % (1 << A)) % abs(2**A - 3**K)
            for A, K in rungs
        )
        fib[key].append(x)
    max_fiber = max(map(len, fib.values()))
    depth3_max = max(multiplicity(xs, 3) for xs in fib.values())
    depth2_double = sum(multiplicity(xs, 2) >= 2 for xs in fib.values())
    if max_fiber != 7:
        raise AssertionError(f'expected max_fiber == 7, got {max_fiber}')
    if depth3_max != 1:
        raise AssertionError(f'expected depth3_max == 1, got {depth3_max}')
    return {
        'rungs': [list(r) for r in rungs],
        'states': M,
        'fibers': len(fib),
        'max_fiber': max_fiber,
        'depth3_max_multiplicity': depth3_max,
        'depth2_double_fibers': depth2_double,
    }


def main() -> None:
    """Run exhaustive DSL and shallow-ambiguity checks."""
    ap = argparse.ArgumentParser()
    ap.add_argument('--output', default=None)
    args = ap.parse_args()
    local = [check_rung_local(8, 5, 5), check_rung_local(19, 12, 11)]
    joint = check_joint_prefix()
    if [r['lowered_double_fibers'] for r in local] != [3, 1039]:
        raise AssertionError(
            f'unexpected lowered_double_fibers: {[r["lowered_double_fibers"] for r in local]}'
        )
    if local[1]['shallow_v2_double_fibers'] != 7153:
        raise AssertionError(
            f'unexpected shallow_v2_double_fibers: {local[1]["shallow_v2_double_fibers"]}'
        )
    if joint['depth2_double_fibers'] != 36788:
        raise AssertionError(
            f'unexpected depth2_double_fibers: {joint["depth2_double_fibers"]}'
        )
    payload = {
        'probe': 'PR-3 DSL exhaustive state spaces',
        'arithmetic': 'exact Python integers',
        'local': local,
        'joint': joint,
        'all_pass': True,
    }
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as fh:
            json.dump(payload, fh, indent=2, sort_keys=True)
            fh.write('\n')
    print(
        'PASS: DSL exhaustive; joint max 7, depth-3 max 1; sharpness 3/1039/36788; '
        'all 7153 local fibers shallow-ambiguous'
    )


if __name__ == '__main__':
    main()
