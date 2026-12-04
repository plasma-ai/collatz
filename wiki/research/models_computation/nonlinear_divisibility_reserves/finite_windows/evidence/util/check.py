"""Exact first tests for the corrected blindness lemma and finite-window repair.

These are author checks, not independent verification or an all-input proof.
The owner main.py runs every retained first test. No solver is used.
"""

from __future__ import annotations

import importlib.util
import json
import random
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)
ROOT = next(
    p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()
)


def require(test, message):
    if not test:
        raise ArithmeticError(message)


def step(x, multiplier=3, offset=1):
    return (multiplier * x + offset) // 2 if x & 1 else x // 2


def phi(x):
    return x.bit_length() ** 2 if x > 1 else 0


def val(x):
    require(x != 0, 'nonzero valuation input')
    x = abs(x)
    return (x & -x).bit_length() - 1


def macro(m, multiplier=3, offset=1):
    require(m > 1 and m & 1, 'odd core above halt')
    x, k, a = m, 0, 0
    while x & 1:
        require(x > 1, 'no intermediate halt in an odd run')
        x = step(x, multiplier, offset)
        k += 1
    peak = x
    while x & 1 == 0:
        x //= 2
        a += 1
    return x, k + a, peak, k, a


def orbit(x, budget, multiplier=3, offset=1):
    values = [x]
    for _ in range(budget):
        if x == 1:
            break
        x = step(x, multiplier, offset)
        require(x >= 1, 'positive literal orbit')
        values.append(x)
    return values


@lru_cache(maxsize=20000)
def window(x, budget, multiplier=3, offset=1):
    values = orbit(x, budget, multiplier, offset)
    scores = [phi(y) + j for j, y in enumerate(values)]
    maximum = max(scores)
    return maximum, scores.index(maximum), values[-1] == 1, len(values) - 1


def horizon(x, scale=Fraction(3)):
    return int(scale * x.bit_length() ** 2)


def rank(x, scale=Fraction(3), multiplier=3, offset=1):
    return window(x, horizon(x, scale), multiplier, offset)[0]


def boundary_row(m, scale=Fraction(3)):
    u, w, peak, k, a = macro(m)
    n, np = horizon(m, scale), horizon(u, scale)
    fm, fu = rank(m, scale), rank(u, scale)
    row = {
        'm': m,
        'u': u,
        'w': w,
        'k': k,
        'a': a,
        'h': m.bit_length(),
        'hu': u.bit_length(),
        'N': n,
        'N_u': np,
        'F': fm,
        'F_u': fu,
        'margin': fm - fu - w,
        'halt_within_source_window': window(m, n)[2],
    }
    if n >= w:
        common = window(u, n - w)[0]
        prefix = phi(peak) + k
        require(fm == max(prefix, w + common), ('exact source decomposition', row))
        require(
            max(phi(x) + j for j, x in enumerate(orbit(m, w - 1))) == prefix,
            ('closed prefix maximum', row),
        )
        values = orbit(u, np)
        tail = [phi(x) + j for j, x in enumerate(values) if j > n - w]
        boundary = max(tail, default=None)
        ceiling = max(prefix - w, common)
        require(
            (fm >= w + fu) == (boundary is None or boundary <= ceiling),
            ('boundary iff', row),
        )
        row.update(
            {
                'common_horizon': n - w,
                'tail_max': boundary,
                'source_ceiling': ceiling,
                'prefix_max': prefix,
            }
        )
    if scale in (2, 3):
        h = m.bit_length()
        bound_n = horizon(m, scale)
        require(w <= 3 * h - 1, ('run cost bound', row))
        require(
            h * h <= fm <= (h + bound_n) ** 2 + bound_n,
            ('unconditional natural bounds', row),
        )
        if u.bit_length() < h:
            require(
                n >= w + np and fm >= fu + w, ('all-height contraction domain', row)
            )
    return row


def parity(x, length, multiplier=3, offset=1):
    bits = []
    for _ in range(length):
        bits.append(x & 1)
        x = step(x, multiplier, offset)
    return bits


def insert(m, c0, C, beta, offsets, multiplier=3, offset=1):
    """Preserve the *original* blind window, even when C is enlarged."""
    h = m.bit_length()
    L = (beta.numerator * h + beta.denominator - 1) // beta.denominator
    J = c0 + L
    g = J - 2 * C - 2
    require(g >= 2 and J < h, 'enough window and top bits')
    low = m % (1 << C)
    require(all(val(m + a) < C for a in offsets), 'restricted valuation fibre')
    p = [1] * g + [0] + parity(low, C, multiplier, offset)
    require(C + len(p) == J - 1, 'one free bit at J-1')
    r = low
    for i, bit in enumerate(p, C):
        if parity(r, i + 1, multiplier, offset)[i] != bit:
            r += 1 << i
        require(
            parity(r, i + 1, multiplier, offset)[i] == bit,
            'literal triangular parity lifting',
        )
    for free in (0, 1):
        mp = (m >> J << J) + (free << (J - 1)) + r
        if mp % multiplier:
            break
    require(mp % multiplier != 0 and mp.bit_length() == h, 'unit same height')
    require(
        (mp ^ m) % (1 << c0) == 0 and (mp ^ m) >> J == 0,
        'original window, not an enlarged window',
    )
    require(all(val(mp + a) == val(m + a) for a in offsets), 'same valuations')
    D = C + g + 1
    values = orbit(mp, D, multiplier, offset)
    require(len(values) == D + 1 and min(values) > 1, 'no halt')
    y = values[-1]
    require(
        values[-2] % 2 == 0 and values[-3] % 2 == 1 and y % 2 == 1,
        'landing starts an odd run',
    )
    require(y % (1 << C) == low and y % multiplier, 'landing in same fibre')
    require(y.bit_length() > h, 'strict height increase')
    require(all(val(y + a) == val(m + a) for a in offsets), 'landing valuations')
    return {
        'h': h,
        'c0': c0,
        'C': C,
        'J': J,
        'climb_length': g,
        'elapsed': D,
        'landing_height': y.bit_length(),
        'source': m,
        'inserted_source': mp,
        'landing': y,
        'multiplier': multiplier,
        'offset': offset,
    }


def run():
    rng = random.Random(48213)
    out = {}
    offsets = (0, 1, 5, 10, -1000, 1987)
    blind_rows = []
    for multiplier, offset in ((3, 1), (3, -1), (5, 1)):
        for h in (128, 256, 512):
            for trial in range(4):
                C = 12
                while True:
                    m = rng.getrandbits(h) | (1 << (h - 1)) | 1
                    if m % multiplier and all(val(m + a) < C for a in offsets):
                        break
                blind_rows.append(
                    insert(m, 1, C, Fraction(1, 2), offsets, multiplier, offset)
                )
    out['blind_replay'] = blind_rows

    small_sources = [m for m in range(5, 4096, 2) if m % 3]
    scales = (Fraction(1, 4), Fraction(1, 2), Fraction(1), Fraction(2), Fraction(3))
    failure_rows = {}
    for scale in scales:
        rows = [boundary_row(m, scale) for m in small_sources]
        bad = [row for row in rows if row['margin'] < 0]
        active = [row for row in rows if not row['halt_within_source_window']]
        failure_rows[str(scale)] = {
            'tested': len(rows),
            'failed': len(bad),
            'unhalted_source_windows': len(active),
            'first_failure': bad[0] if bad else None,
            'first_active_pass': next(
                (row for row in active if row['margin'] >= 0), None
            ),
        }
    out['small_window_scaling'] = failure_rows

    # The named packet and unbounded-family first tests use actual inputs,
    # without fitting coefficients or regarding the finite set as exhaustive.
    model_path = (
        ROOT
        / 'wiki/research/models_computation/nonlinear_divisibility_reserves/joint_energies/odd_core/evidence/util/readout.py'
    )
    spec = importlib.util.spec_from_file_location('retained_readout', model_path)
    reader = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(reader)
    sources, packet = reader.expected_sources()
    cores = {7, 13, 41, 89, 95, 541, 203}
    for n in sources:
        if n & 1:
            if n > 1:
                cores.add(n)
        elif n > 2:
            m = n >> val(n)
            if m > 1:
                cores.add(m)
    for k in (5, 9, 13, 21, 33, 48, 64, 95, 100, 127, 256, 512):
        for u in (1, 3, 5, 7, 9, 11, 13, 19, 65):
            m = (u << k) - 1
            if m % 3:
                cores.add(m)
    for h in (24, 64, 128, 256, 512):
        for _ in range(20):
            m = rng.getrandbits(h) | (1 << (h - 1)) | 1
            if m % 3:
                cores.add(m)
    out['repaired_first_test'] = {}
    for scale in (2, 3):
        rows = [boundary_row(m, Fraction(scale)) for m in sorted(cores)]
        require(all(row['margin'] >= 0 for row in rows), 'finite repaired-rank test')
        out['repaired_first_test'][str(scale)] = {
            'core_count': len(rows),
            'packet_count': len(packet),
            'native_source_count': len(sources),
            'min_margin': min(row['margin'] for row in rows),
            'unhalted_source_windows': sum(
                not row['halt_within_source_window'] for row in rows
            ),
            'rows': rows,
        }
    values31 = orbit(31, 1000)
    require(values31[-1] == 1, 'literal 31 termination')
    out['unhalted_paying_window'] = {
        'source': 31,
        'stopping_time': len(values31) - 1,
        'window': window(31, horizon(31, Fraction(2))),
        'image_window': window(121, horizon(121, Fraction(2))),
    }

    controls = []
    for multiplier, offset, cyc in reader.model.CONTROL_CYCLES:
        core_rows = []
        for m in cyc:
            if m % 2 == 0:
                continue
            u, w, peak, k, a = macro(m, multiplier, offset)
            fm, fu = (
                rank(m, Fraction(2), multiplier, offset),
                rank(u, Fraction(2), multiplier, offset),
            )
            core_rows.append(
                {
                    'm': m,
                    'u': u,
                    'w': w,
                    'F': fm,
                    'F_u': fu,
                    'margin': fm - fu - w,
                    'fixed_native_readout_margin': rank(m, Fraction(2))
                    - rank(u, Fraction(2))
                    - w,
                }
            )
        require(any(row['margin'] < 0 for row in core_rows), 'cycle obstruction')
        require(
            any(row['fixed_native_readout_margin'] < 0 for row in core_rows),
            'cycle obstruction to the fixed 3x+1 readout',
        )
        controls.append({'multiplier': multiplier, 'offset': offset, 'rows': core_rows})
    out['controls'] = controls

    # A positive rational point of the carry Cantor set need not be nonpositive.
    p, q = 9, 8
    M0, M1 = Fraction(1, p + q), Fraction(-1, p + q)
    require(
        q * M1 == p * M0 - 1 and q * M0 == p * M1 + 1,
        'positive rational periodic-carry counterexample',
    )
    out['periodic_rational_correction'] = {
        'p': p,
        'q': q,
        'labels': [1, 0],
        'M': [str(M0), str(M1)],
    }
    (HERE / 'results.json').write_text(json.dumps(out, indent=2) + '\n')
    return out
