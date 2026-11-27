"""Recompute the bounded native word census with explicit arithmetic bounds."""

from __future__ import annotations

import json
import shutil
import subprocess
from fractions import Fraction
from math import comb, gcd
from pathlib import Path

import sympy

from .arithmetic import carry, compositions
from .common import need


def run(expected, output):
    compiler = shutil.which('c++')
    need(compiler is not None, 'C++17 compiler available')
    output.mkdir(parents=True, exist_ok=True)
    executable = output / 'census'
    subprocess.run(
        [
            compiler,
            '-O3',
            '-std=c++17',
            str(Path(__file__).with_name('census.cpp')),
            '-o',
            str(executable),
        ],
        check=True,
    )
    domain = []
    for p, limit in [(2, 8), (3, 6)]:
        for t in range(1, limit + 1):
            for a in range(t, 2 * t + 1):
                if (1 << a) <= 3**t:
                    continue
                size = comb(p * a - 1, p * t - 1)
                if p == 3 and size > 60000000:
                    continue
                domain.append((p, t, a))
    need(
        [(r['p'], r['t'], r['a']) for r in expected] == domain,
        'complete census cell domain',
    )
    obtained = []
    for row in expected:
        p, t, a, q = row['p'], row['t'], row['a'], row['q']
        D = (1 << a) - 3**t
        source_D = (1 << (p * a)) - 3 ** (p * t)
        Phi = source_D // D
        need(
            sympy.isprime(q) and Phi % q == 0 and D % q != 0,
            'conditional prime in complementary factor',
        )
        need(pow((1 << a) * pow(3**t, -1, q), p, q) == 1, 'primitive relative order')
        carry_bound = (1 << (p * a - p * t)) * 3 ** (p * t)
        need(
            p * a < 64
            and carry_bound < 1 << 64
            and 3 * carry_bound + source_D < 1 << 64,
            'native carry bounds',
        )
        if p == 2:
            need(
                3**t * carry_bound + source_D * ((1 << (p * a - 2 * t)) * 3**t)
                < 1 << 64,
                'native scaled endpoint bound',
            )
        target_den = sorted({D // gcd(D, carry(v)) for v in compositions(t, a)})
        raw = subprocess.check_output(
            [
                str(executable),
                str(p),
                str(t),
                str(a),
                str(q),
                ','.join(map(str, target_den)),
            ],
            text=True,
        )
        got = json.loads(raw)
        got['target_denominators'] = target_den
        need(
            got['words'] == comb(p * a - 1, p * t - 1),
            'complete positive-word enumeration',
        )
        n, c = got['words'], got['q_divisible']
        got['TV'] = (
            str(
                Fraction(
                    sum(
                        abs(y * n - x * c)
                        for x, y in zip(got['hist'], got['conditional_hist'])
                    ),
                    2 * n * c,
                )
            )
            if c
            else None
        )
        got['zero_probability'] = str(Fraction(got['Delta_divisible'], n))
        got['conditional_zero_probability'] = (
            str(Fraction(got['q_and_Delta'], c)) if c else None
        )
        need(got == row, f'exact census cell {(p, t, a)}')
        obtained.append(got)
    need(sum(r['words'] for r in obtained) == 490983735, 'full census word total')
    need(
        sum(r['words'] for r in obtained if r['a'] < 2 * r['t']) == 167556989,
        'strict-strip census word total',
    )
    need(
        sum(r['primitive_Phi'] for r in obtained) == 5870,
        'primitive full-complement count',
    )
    need(
        sum(r['primitive_Phi'] for r in obtained if r['a'] < 2 * r['t']) == 2520,
        'strict-strip primitive full-complement count',
    )
    need(
        all(r['failed_descent'] == 0 for r in obtained), 'finite compatible-target test'
    )
