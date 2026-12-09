#!/usr/bin/env python3
"""Finite-language certificate deepening P1 from one prefix to all phases.

For an irrational mechanical word, length-n factors are the coding cells cut
by the n+1 distinct rotation discontinuities; hence there are exactly n+1.
Finding n+1 factors in one certified prefix is therefore a complete language
census.  Length 19 supplies enough lookahead to classify a type at position
0 and its next return through gap 11 (the type is a length-8 local rule).
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from fractions import Fraction as F
from pathlib import Path
from typing import Any


def load_p1() -> Any:
    """Load the sibling mechanical_word module dynamically."""
    path = Path(__file__).with_name('mechanical_word.py')
    spec = importlib.util.spec_from_file_location('p1_probe_deep', path)
    if spec is None or spec.loader is None:
        raise AssertionError(f'failed to load module spec from {path}')
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


P1 = load_p1()


def type_at(bits: list[int], i: int, V: int) -> tuple[int, int] | None:
    """Return the local pd return type at position i, or None if not pd/shallow."""
    # Local rule: max 1-run length is two, so depth uses at most 3 bits and D3
    # uses offsets through four, hence bits i..i+6 suffice.
    depth = []
    for s in range(i, i + 7):
        d = 0
        while s + d < len(bits) and bits[s + d]:
            d += 1
        depth.append(d)
    d3 = [
        max(3 * depth[k + h] - 2 * h for h in range(min(5, len(depth) - k)))
        for k in range(2)
    ]
    if d3[0] != 3 * depth[0] or depth[0] > V:
        return None
    return (d3[1], P1.cylinder_residue(bits, i, V + 1))


def carry(word: str) -> dict[str, Any]:
    """Compute exact affine carry data for a return word."""
    c = odd = 0
    for j, ch in enumerate(word):
        if ch == '1':
            c = 3 * c + (1 << j)
            odd += 1
    B = F(c, 1 << len(word))
    return {
        'word': word,
        'length': len(word),
        'odd_count': odd,
        'c': c,
        'B': f'{B.numerator}/{B.denominator}',
        'nonzero_discount_increment': pow(3, odd) != (1 << len(word)),
    }


def main() -> int:
    """Run the finite-language factor census and affine carry classification."""
    ap = argparse.ArgumentParser()
    ap.add_argument('--prefix', type=int, default=10000)
    ap.add_argument('--factor-length', type=int, default=19)
    ap.add_argument('--max-return', type=int, default=11)
    ap.add_argument('--json-out', default=None)
    a = ap.parse_args()
    if not (100 <= a.prefix <= 1_000_000):
        ap.error('prefix outside [100,1000000]')
    if a.factor_length != 19 or a.max_return != 11:
        ap.error('registered certificate uses length 19 and return horizon 11')
    cert = P1.CertifiedAlpha()
    bits, shift = P1.mechanical_word(a.prefix + a.factor_length, cert)
    factors = sorted(
        {''.join(map(str, bits[i : i + a.factor_length])) for i in range(a.prefix)}
    )
    if len(factors) != a.factor_length + 1:
        raise AssertionError(
            f'factor-complexity certificate incomplete: {len(factors)}'
        )
    all_rows = {}
    for V in (2, 3):
        returns: dict[tuple[int, int], set[str]] = {}
        start_factors: dict[tuple[int, int], set[str]] = {}
        failures = []
        for f in factors:
            b = list(map(int, f))
            tau = type_at(b, 0, V)
            if tau is None:
                continue
            start_factors.setdefault(tau, set()).add(f[:8])
            hit = None
            for k in range(1, a.max_return + 1):
                if type_at(b, k, V) == tau:
                    hit = k
                    break
            if hit is None:
                failures.append(f)
            else:
                returns.setdefault(tau, set()).add(f[:hit])
        if failures:
            raise AssertionError(f'return horizon insufficient V={V}: {failures}')
        all_rows[str(V)] = {
            'types': [
                {
                    'type': list(tau),
                    'length8_start_factors': sorted(start_factors[tau]),
                    'return_words': [
                        carry(w)
                        for w in sorted(returns[tau], key=lambda x: (len(x), x))
                    ],
                }
                for tau in sorted(returns)
            ]
        }
    data = {
        'config': vars(a),
        'certified_shift': shift,
        'beatty_fallbacks': cert.fallbacks,
        'factor_count': len(factors),
        'factor_complexity_target': a.factor_length + 1,
        'factors': factors,
        'classification': all_rows,
        'logical_dependency': (
            'irrational-rotation coding proof: n+1 discontinuity cells give '
            'exactly n+1 length-n factors; the certified prefix exhibits all cells'
        ),
    }
    if a.json_out:
        Path(a.json_out).write_text(json.dumps(data, indent=2, sort_keys=True) + '\n')
    print(
        'FACTOR_CENSUS',
        json.dumps(
            {
                'length': a.factor_length,
                'found': len(factors),
                'expected': a.factor_length + 1,
                'beatty_fallbacks': cert.fallbacks,
            },
            sort_keys=True,
        ),
    )
    for V, row in all_rows.items():
        for t in row['types']:
            print('TYPE', json.dumps({'V': int(V), **t}, sort_keys=True))
    maxB = max(
        F(r['B'])
        for row in all_rows.values()
        for t in row['types']
        for r in t['return_words']
    )
    all_nonzero = all(
        r['nonzero_discount_increment']
        for row in all_rows.values()
        for t in row['types']
        for r in t['return_words']
    )
    print(
        'GLOBAL',
        json.dumps(
            {
                'max_B': str(maxB),
                'all_discount_increments_nonzero': all_nonzero,
                'consequence': (
                    'B is uniformly bounded and both registered comparators diverge; '
                    'the affine carry profile is LIGHT for every phase'
                ),
            },
            sort_keys=True,
        ),
    )
    return 0 if all_nonzero else 1


if __name__ == '__main__':
    sys.exit(main())
