"""Reconstruct retained parameters on freshly regenerated original rows."""

from fractions import Fraction
import json
import math
from pathlib import Path

import common_phase
import coupled as p
import residue_prices


ASSETS = Path(__file__).resolve().parent.parent / 'assets'


def witnesses():
    summaries = []
    count = 0
    expected = {
        'fixtures': (18, 12),
        'early': (10, 8),
        'completed': (6, 6),
        'completed_early': (10, 8),
    }
    floors = {
        'fixtures': (-8723, -147),
        'early': (10, -147),
        'completed': (-9241, -613),
        'completed_early': (10, -601),
    }
    for mode in expected:
        records = json.loads((ASSETS / f'{mode}.json').read_text())
        p.require(
            set(r['fixture'] for r in records) == {'deep', 'crt'}, 'fixture coverage'
        )
        for ni, name in enumerate(('deep', 'crt')):
            xs, z, N = p.fixture(name, mode.startswith('completed'))
            old, _, _, oldphi = p.norm(xs)
            choices = []
            selected = [r for r in records if r['fixture'] == name]
            p.require(len(selected) == expected[mode][ni], 'declared witness count')
            for rec in selected:
                i = rec['direction_index'] % len(xs)
                p.require(0 < i < len(xs) - 1, 'original middle direction')
                G, w = int(rec['G_hex'], 16), int(rec['w_hex'], 16)
                h, r, sign = rec['h'], rec['r'], rec['sign']
                nu, b = p.vp(z, 3), p.vp(xs[-1], 2)
                E = p.out(z) // G
                D = p.out(xs[-1]) // math.gcd(G, p.out(xs[-1]))
                p.require(G > 0 and p.out(z) % G == 0, 'exact endpoint divisor')
                p.require(
                    h >= max(1, p.vp(xs[i], 3) - nu) and r >= 1,
                    'nonnegative original phase lift',
                )
                p.require(
                    sign in (-1, 1) and w % 2 and w % 3,
                    'signed prime-to-six coefficient',
                )
                p.require(math.gcd(w, E, D) == 1, 'entire outside gcd')
                A = 3**h * w
                C = sign * (1 << b) * 3**r * D
                T = (1 << p.vp(z, 2)) * E
                B = T - A - C
                ys = [G * 3**nu * v for v in (A, B, C)]
                p.require(
                    (ys[0] - xs[0]) % xs[i] == 0, 'source coefficient lift is integral'
                )
                p.require(
                    (xs[-1] - ys[2]) % xs[-1] == 0,
                    'terminal coefficient lift is integral',
                )
                a = (ys[0] - xs[0]) // xs[i]
                beta = (xs[-1] - ys[2]) // xs[-1]
                p.require(
                    ys[1] == sum(xs[1:-1]) - a * xs[i] + beta * xs[-1],
                    'every original middle column retained',
                )
                p.require(
                    sum(ys) == z and p.nondegenerate(ys), 'same endpoint, nondegenerate'
                )
                p.require(math.gcd(*ys) == G * 3**nu, 'primitive gcd reconstructed')
                value, H, W, phi = p.norm(ys)
                p.require(
                    value
                    == Fraction(
                        max(T, abs(A), abs(B), abs(C)), E * D * abs(w) * abs(B)
                    ),
                    'full original-row functional',
                )
                p.require(
                    p.gluing_formula(ys[:2], ys[2], 3), 'terminal gluing hypotheses'
                )
                branch = common_phase.general_joint(
                    3, p.vp(T, 2), E, b, h, r, w, sign * D
                )
                s = min(h, r)
                _, Hc, _, phic = p.norm([A // 3**s, C // 3**s])
                choices.append((value, H, phi, branch, Hc, phic))
                count += 1
            value, H, phi, branch, Hc, phic = max(choices, key=lambda x: x[0])
            floor = floors[mode][ni]
            p.require(
                Fraction(2) ** floor < value < Fraction(2) ** (floor + 1),
                'exact bracket of best retained witness',
            )
            if mode.endswith('early') and name == 'deep':
                p.require(
                    branch == 'dominant', 'positive winner has a dominant subtotal'
                )
                clock = 9771 if mode.startswith('completed') else 9255
                p.require(
                    (1 << clock) < Hc < (1 << (clock + 1)),
                    'positive winner intrinsic height bracket',
                )
                if mode.startswith('completed'):
                    p.require(
                        16 < old < 32 and 1024 < value < 2048,
                        'positive completed-block margin improves',
                    )
            summaries.append(
                dict(
                    mode=mode,
                    fixture=name,
                    N=N,
                    Phi=phi,
                    original_Phi=oldphi,
                    logH=p.lg(H),
                    branch=branch,
                    intrinsic_logH=p.lg(Hc),
                    intrinsic_Phi=phic,
                )
            )
    p.require(count == 78, 'all seventy-eight exact witnesses replayed')
    return dict(count=count, summaries=summaries)


def staircases():
    records = json.loads((ASSETS / 'ordered_staircases.json').read_text())
    p.require(
        {(r['signed'], r['m']) for r in records}
        == {(s, m) for s in (False, True) for m in (8, 16, 24, 32)},
        'ordered staircase witness coverage',
    )
    results = []
    for record in records:
        path = record['path']
        p.require(len(path) == record['m'], 'staircase support')
        p.require(
            all(
                1 <= r <= 60 and 1 <= abs(c) <= 31 and math.gcd(c, 6) == 1
                for r, c in path
            ),
            'declared coefficient and phase domain',
        )
        p.require(sum(r for r, _ in path) <= 960, 'total phase budget')
        answer = residue_prices.verify_path(path, record['signed'])
        results.append(
            dict(
                signed=record['signed'],
                m=record['m'],
                N=answer['N'],
                Phi=answer['Phi'],
                logH=answer['logH'],
                per_term=answer['per_term'],
            )
        )
    return results


def scope_counters():
    # The q-unit endpoint condition cannot be omitted from terminal gluing.
    full = p.norm([27, 7, 2])[0]
    subtotal = p.norm([27, 7])[0]
    p.require(
        full / subtotal == 18 and 18 > 4, 'terminal endpoint-phase counterexample'
    )
    # Calibration of any support-dependent preservation theorem.
    rows = []
    for j in (2, 4, 6, 8, 10, 20):
        xs, z = common_phase.actual_row(3, 1, 2, 2 * j)
        value = p.norm(xs)[0]
        p.require(
            len(xs) - 1 == j and value == 1 << (2 * j), 'fixed-source cycle clock'
        )
        rows.append(dict(j=j, clock=2 * j))
    return rows
