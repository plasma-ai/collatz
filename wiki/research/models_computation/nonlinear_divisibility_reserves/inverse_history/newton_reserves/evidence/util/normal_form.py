"""Exact author checks of both directions of the three arc dictionaries.

Finite cylinders and controls only. No infinite-survivor exclusion is checked.
Run from the repository with an explicit output path. Uses no prior checker.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from itertools import product
from pathlib import Path


def require(test, context):
    if not test:
        raise ValueError(context)


def shortcut(n, a=3, c=1):
    require(n > 1, ('halt guard', n))
    return (a * n + c) // 2 if n % 2 else n // 2


def arc_step(p, q, K, e):
    candidates = []
    for ep in (0, 1):
        numerator = p * K + ep - e
        if numerator % q == 0:
            candidates.append((numerator // q, ep))
    require(len(candidates) <= 1, ('not deterministic', p, q, K, e))
    return candidates[0] if candidates else None


def arc_cylinder(p, q, es, coset=None):
    """One actual positive source for all edges, with the requested invariant."""
    P = Q = 1
    C = 0
    for e, ep in zip(es, es[1:]):
        C = p * C + (ep - e) * Q
        P *= p
        Q *= q
    k = -C * pow(P, -1, Q) % Q
    m = p - q
    if coset is not None and m > 1:
        a = (coset + es[0] - q * k) * pow(q * Q, -1, m) % m
        k += Q * a
        Q *= m
    if k == 0:
        k += Q
    Ks = [k]
    for e, ep in zip(es, es[1:]):
        got = arc_step(p, q, Ks[-1], e)
        require(got is not None and got[1] == ep, ('cylinder', p, q, es))
        Ks.append(got[0])
    return Ks


SPECS = {
    'ge': (243, 128, 106),
    'nine': (9, 8, None),
    'eleven': (2187, 2048, 0),
}


def original(kind, K, e):
    p, q, _ = SPECS[kind]
    y = q * K - e
    if kind == 'ge':
        require((y + 9) % 115 == 0, 'ge coset')
        return 36 * ((y + 9) // 115) - 5
    if kind == 'nine':
        return 2 * y - 5
    require(y % 139 == 0, 'eleven coset')
    return 128 * (y // 139) - 17


def block(kind, e):
    if kind == 'ge':
        return '1101110' if e else '1110110'
    if kind == 'nine':
        return '101' if e else '110'
    return '11110110100' if e else '11110111000'


def replay(n, bits):
    for bit in bits:
        require(n > 1 and n % 2 == int(bit), ('literal guard', n, bits))
        n = shortcut(n)
    return n


def run():
    out = {}
    for kind, (p, q, c) in SPECS.items():
        edges = bands = paths = 0
        minima = [None, None]
        for size in range(2, 10):
            for es in product((0, 1), repeat=size):
                Ks = arc_cylinder(p, q, es, c)
                originals = [original(kind, K, e) for K, e in zip(Ks, es)]
                for j, (K, Kp) in enumerate(zip(Ks, Ks[1:])):
                    require(K >= 1 and Kp >= K, ('positivity', kind, K, Kp))
                    require(
                        replay(originals[j], block(kind, es[j])) == originals[j + 1],
                        ('native image', kind, es, j),
                    )
                    y, yp = q * K - es[j], q * Kp - es[j + 1]
                    require(q * yp == p * y + (p - q) * es[j], 'y recurrence')
                    if c is not None:
                        require(y % (p - q) == c, 'coset invariant')
                    edges += 1
                eta = F(Ks[-1]) * F(q, p) ** (len(Ks) - 1)
                for j, (K, e) in enumerate(zip(Ks, es)):
                    z = eta * F(p, q) ** j - K
                    require(
                        (-F(1, p) <= z <= 0) if e else (0 <= z <= F(1, p)),
                        ('finite closed band', kind, es, j, z),
                    )
                    bands += 1
                minima[0] = min(Ks) if minima[0] is None else min(minima[0], *Ks)
                minima[1] = (
                    min(originals) if minima[1] is None else min(minima[1], *originals)
                )
                paths += 1
        out[kind] = {
            'literal_edges': edges,
            'finite_band_checks': bands,
            'paths': paths,
            'min_K_and_original': minima,
        }

    controls = []
    for p in (3, 5, 7, 9):
        for K0 in (1, 2, 7, 17, 1025):
            for e0 in (0, 1):
                K, e = K0, e0
                for _ in range(128):
                    nx = arc_step(p, 2, K, e)
                    require(nx is not None and nx[0] >= 1, 'q=2 control')
                    K, e = nx
                controls.append([p, K0, e0, K.bit_length()])
    out['q2_control_128_steps'] = controls

    fixtures = json.loads(
        (
            Path(__file__).resolve().parents[3] / 'evidence/assets/fixtures.json'
        ).read_text()
    )
    for row in fixtures['controls']:
        cyc = row['cycle']
        for n, np in zip(cyc, cyc[1:] + cyc[:1]):
            require(shortcut(n, row['a'], row['c']) == np, 'control cycle')
        require(
            sum(n - np for n, np in zip(cyc, cyc[1:] + cyc[:1])) == 0,
            'cycle telescoping',
        )
    out['signed_and_quinary_cycles'] = len(fixtures['controls'])

    native = []
    for t in (12888, 24467, 386520, 733784, 1393043):
        d = {88: 8, 19: 9}.get(t % 128)
        require(d is not None, 'native digit')
        tp = (243 * t - d) // 128
        require(replay(36 * t - 5, block('ge', 9 - d)) == 36 * tp - 5, 'supplied chain')
        native.append(
            {
                't': t,
                'next': tp,
                'd': d,
                'K': (115 * t - d) // 128,
                'incoming_digit_if_any': (-128 * t) % 243,
            }
        )
    out['native'] = native

    # A literal halted source must be rejected, even though the affine word is 101.
    try:
        replay(1, '101')
    except ValueError:
        out['halted_one_rejected'] = True
    else:
        raise ValueError('halted one was accepted')
    out['scope'] = (
        'Exact finite dictionary checks and controls, no infinite termination verdict.'
    )
    return out
