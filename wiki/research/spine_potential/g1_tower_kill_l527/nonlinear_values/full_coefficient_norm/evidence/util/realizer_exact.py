"""Check the finite-realizer comparator with the original bank and exact minima."""

from __future__ import annotations

import importlib
import json
import math
import random
import sys
import types
from fractions import Fraction as Q
from pathlib import Path

from .validation import ensure

ROOT = next(
    path
    for path in Path(__file__).resolve().parents
    if (path / 'pyproject.toml').is_file()
)
OWNER = ROOT / 'wiki/research/spine_potential/g1_tower_kill_l527/nonlinear_values'
pkg = types.ModuleType('full_coefficient_signed')
pkg.__path__ = [str(OWNER / 'signed_values/evidence/util')]
sys.modules[pkg.__name__] = pkg
env = importlib.import_module(pkg.__name__ + '.envelope')
c = env.c
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)


def seed_residue(bits, p, e):
    n, s, j = len(bits), 0, 0
    for t, bit in enumerate(bits):
        if bit:
            s = p * s + e * 2**t
            j += 1
    return -s * pow(p**j, -1, 2**n) % 2**n


def orbit(seed, n, p=3, e=1):
    bits = []
    for _ in range(n):
        bits.append(seed % 2)
        seed = (p * seed + e) // 2 if seed % 2 else seed // 2
    return bits


def ramp(n):
    bits = []
    s = 1
    while len(bits) < n:
        ceil = math.isqrt(s) + (math.isqrt(s) ** 2 < s)
        bits += [1] * (4 * s) + [0] * (1 + 6 * s - 2 * ceil)
        s += 1
    return bits[:n]


def main():
    nu_max = 160
    levels = list(range(1, 25)) + [32, 48, 64, 80, 96, 128, 160]
    cases = {}
    for p, e, x in [
        (3, 1, 6),
        (3, 1, 26),
        (3, 1, 702),
        (3, 1, 77670),
        (3, -1, 17),
        (5, 1, 7),
        (3, 1, 1),
        (3, -1, 5),
        (5, 1, 1),
        (5, -1, 1),
    ]:
        cases[f'orbit_{p}_{e}_{x}'] = (orbit(x, nu_max, p, e), p, e, x)
    tm_bits = [0]
    d = 2
    j = 0
    while len(tm_bits) < nu_max:
        tm_bits += [1] * d + [0]
        d += 1 + j.bit_count() % 2
        j += 1
    cases['strict_tm_ramp'] = (tm_bits[:nu_max], 3, 1, None)
    cases['L3495_ramp'] = (ramp(nu_max), 3, 1, None)
    rng = random.Random(65)
    for i in range(3):
        cases[f'random_{i}'] = ([rng.randrange(2) for _ in range(nu_max)], 3, 1, None)
    result = {}
    for name, (bits, p, e, seed) in cases.items():
        rows = []
        prev = Q(0)
        for nu in levels:
            m = 2**nu
            x = seed_residue(bits[:nu], p, e)
            bank = ((p - 2) * x + e) % m
            r = bank or m
            h, pair = env.rootfree_min(bank, nu)
            value = Q(m, h)
            ensure(
                value <= r and value >= prev,
                'Exact obligation: value <= r and value >= prev',
            )
            ensure(env.permitted(*pair), 'Exact obligation: env.permitted(*pair)')
            ensure(
                (pair[0] * bank + pair[1]) % m == 0,
                'Exact obligation: (pair[0] * bank + pair[1]) % m == 0',
            )
            ensure(
                h == abs(pair[0]) + abs(pair[1]),
                'Exact obligation: h == abs(pair[0]) + abs(pair[1])',
            )
            ensure(
                h == m or env.count(bank, nu, h - 1) == 0,
                'Exact obligation: h == m or env.count(bank, nu, h - 1) == 0',
            )
            if seed is not None:
                N = (p - 2) * seed + e
                ensure(
                    bank == N % m and value <= N,
                    'Exact obligation: bank == N % m and value <= N',
                )
            # The word series gives the same bank once the prefix includes
            # every coefficient that contributes modulo 2**nu.
            f, _ = c.series_from_parities(bits[:nu])
            series = (
                -e * sum(v * pow(2 * pow(p, -1, m), k, m) for k, v in f.items()) % m
            )
            ensure(series == bank, 'Exact obligation: series == bank')
            rows.append(
                {
                    'nu': nu,
                    'bank_residue': bank,
                    'r': r,
                    'eta': h,
                    'C': str(value),
                    'witness': pair,
                }
            )
            prev = value
        result[name] = {
            'seed': seed,
            'bank': None if seed is None else (p - 2) * seed + e,
            'rows': rows,
            'C_bits_at_160': math.log2(prev),
            'r_bits_at_160': math.log2(rows[-1]['r']),
        }
        print(name, result[name]['bank'], round(math.log2(prev), 6), flush=True)
    # Exact degree-D finite-realizer/content inequality. This tests both
    # odd and even full content, independently of any coefficient kernel.
    polynomial_tests = 0
    for nu in range(1, 13):
        m = 2**nu
        for _ in range(50):
            r = rng.randrange(1, m + 1)
            coeff = [rng.randrange(-12, 13) for _ in range(5)]
            raw = sum(a * r**k for k, a in enumerate(coeff))
            coeff[0] -= raw % m
            raw = sum(a * r**k for k, a in enumerate(coeff))
            if raw == 0 or not any(coeff):
                continue
            content = math.gcd(*coeff)
            primitive = [a // content for a in coeff]
            kp = max(0, nu - c.v2(content))
            ensure(raw % m == 0, 'Exact obligation: raw % m == 0')
            ensure(
                sum((a * r**k for k, a in enumerate(primitive))) % 2**kp == 0,
                'Exact obligation: sum((a * r ** k for k, a in enumerate(primitive))) % 2 ** kp == 0',
            )
            ensure(
                2**kp <= sum((abs(a) for a in primitive)) * r**4,
                'Exact obligation: 2 ** kp <= sum((abs(a) for a in primitive)) * r ** 4',
            )
            polynomial_tests += 1
    result['polynomial_content_checks'] = polynomial_tests
    result['exhaustive_minimum_check'] = env.brute(7)
    (OUT / 'realizer_exact.json').write_text(json.dumps(result, indent=2) + '\n')
    print('PASS', len(cases) * len(levels), polynomial_tests, flush=True)


if __name__ == '__main__':
    main()
