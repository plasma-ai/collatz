"""Exact first test: preserve finitely many actual core-local observations.

The accompanying mathematical proof is needed for an all-height theorem.
All real-phase selection below is replaced by exact rational intervals.
"""

from __future__ import annotations

import importlib.util
import json
from fractions import Fraction
from pathlib import Path

from .check import ROOT, macro, orbit, parity, rank, require, val
from .reset_blind import state

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)
M = 3**8
RESET_BITS = M.bit_length()
LAMBDA = Fraction(3**9, 2**10)
OFFSETS = (0, 1, 5, 10, -1000, 1987)


def power2(e):
    return Fraction(2**e) if e >= 0 else Fraction(1, 2 ** (-e))


def floor_log2(x):
    require(x > 0, 'positive rational logarithm')
    e = x.numerator.bit_length() - x.denominator.bit_length()
    if x < power2(e):
        e -= 1
    require(power2(e) <= x < power2(e + 1), 'exact dyadic bin')
    return e


def cell(depth):
    cuts = {Fraction(1), Fraction(2)}
    for j in range(1, depth + 1):
        factor = LAMBDA**j
        for e in range(floor_log2(factor), floor_log2(2 * factor) + 2):
            t = power2(e) / factor
            if 1 < t < 2:
                cuts.add(t)
    cuts = sorted(cuts)
    left, right = max(zip(cuts, cuts[1:]), key=lambda lr: lr[1] - lr[0])
    width = right - left
    outer = (left + width / 8, right - width / 8)
    inner = (left + 3 * width / 8, right - 3 * width / 8)
    target = (left + 7 * width / 16, right - 7 * width / 16)
    midpoint = (left + right) / 2
    shifts = [floor_log2(LAMBDA**j * midpoint) for j in range(depth + 1)]
    return {
        'cell': (left, right),
        'outer': outer,
        'inner': inner,
        'target': target,
        'shifts': shifts,
    }


def merged(intervals):
    result = []
    for left, right in sorted(intervals):
        if not result or left > result[-1][1]:
            result.append([left, right])
        else:
            result[-1][1] = max(result[-1][1], right)
    return result


def phase_cover(target):
    """Return a certified finite cover by preimages of the target phase arc."""
    intervals = []
    pieces = []
    for s in range(1000):
        left, right = (x * Fraction(3, 2) ** s for x in target)
        shift = power2(floor_log2(left))
        left, right = left / shift, right / shift
        row = [(left, min(right, Fraction(2)))]
        if right > 2:
            row.append((Fraction(1), right / 2))
        intervals.extend(row)
        pieces.append(row)
        union = merged(intervals)
        if union == [[Fraction(1), Fraction(2)]]:
            return s, pieces
    raise ArithmeticError('phase-cover search bound is not a theorem')


def encode(bits):
    r = 0
    for j, bit in enumerate(bits):
        if parity(r, j + 1)[j] != bit:
            r += 1 << j
    require(parity(r, len(bits)) == bits, 'literal parity cylinder')
    return r


def cores(m, depth):
    values = [m]
    for _ in range(depth):
        z, w, _, k, a = macro(values[-1])
        require((k, a, w) == (9, 1, 10), 'fixed actual initial macro block')
        values.append(z)
    return values


def fibre(depth):
    bits = ([1] * 9 + [0]) * depth + [1]
    length = len(bits)
    C = length + 12
    low = encode(bits)
    for t in range(2**12):
        r = low + (t << length)
        values = cores(r, depth)
        if all(
            x + a != 0 and val(x + a) < C - 10 * j
            for j, x in enumerate(values)
            for a in OFFSETS
        ):
            return C, r
    raise ArithmeticError('a finite residue test is not a nonemptiness proof')


def norm(x):
    return Fraction(x, 1 << (x.bit_length() - 1))


def observation(m, depth):
    values = cores(m, depth)
    return [
        (x.bit_length(), state(2 * x), tuple(val(x + a) for a in OFFSETS))
        for x in values
    ]


def source(height, C, r, interval, which):
    modulus = (1 << C) * M
    residue = r + (1 << C) * (((M - 1) // 2 - r) * pow(1 << C, -1, M) % M)
    left, right = (x * (1 << (height - 1)) for x in interval)
    lo = -((-left.numerator) // left.denominator)
    hi = right.numerator // right.denominator
    first = residue + ((lo - residue + modulus - 1) // modulus) * modulus
    last = residue + ((hi - residue) // modulus) * modulus
    require(first <= last, 'nonempty literal positive fibre')
    if which == 0:
        return first
    if which == 1:
        return last
    return first + ((last - first) // (2 * modulus)) * modulus


def insert(m, C, r, depth, domain, K):
    h = m.bit_length()
    J = 1 + (h + 1) // 2
    g_max = J - 2 * C - RESET_BITS - 1
    require(g_max - K >= 8, 'room for all phase choices and reset')
    require(m % (1 << C) == r, 'source binary fibre')
    for s in range(K + 1):
        g = g_max - s
        pattern = [1] * g + [0] + parity(r, C)
        low = r
        for pos, bit in enumerate(pattern, C):
            if parity(low, pos + 1)[pos] != bit:
                low += 1 << pos
        W = C + len(pattern)
        used = W + RESET_BITS
        require(used <= J, 'fixed original binary window')
        base = (m >> used << used) + low
        lift = (((M - 1) // 2 - base) * pow(1 << W, -1, M)) % M
        mp = base + (lift << W)
        D = C + g + 1
        values = orbit(mp, D)
        require(len(values) == D + 1 and min(values) > 1, 'unhalted literal path')
        y = values[-1]
        if domain['inner'][0] <= norm(y) <= domain['inner'][1]:
            break
    else:
        raise ArithmeticError('the tested height does not attain the phase fibre')
    require(
        (mp ^ m) >> J == 0 and (mp ^ m) % (1 << C) == 0, 'same high and low source bits'
    )
    require(y % (1 << C) == r and (2 * y + 1) % M == 0, 'landing binary/ternary fibre')
    require(y.bit_length() > h and y % 2 and y % 3, 'larger odd unit')
    require(values[-2] % 2 == 0, 'landing at a core boundary')
    require(
        observation(m, depth) == observation(mp, depth),
        'all actual adjacent local observations agree',
    )
    obs = observation(y, depth)
    require(
        [row[0] - y.bit_length() for row in obs] == domain['shifts'],
        'same adjacent height offsets at landing',
    )
    require(
        all(row[1] == 41 for row in obs + observation(m, depth)),
        'all actual terminal states reset',
    )
    require(
        [row[2] for row in obs] == [row[2] for row in observation(m, depth)],
        'all adjacent valuations agree at landing',
    )
    core_positions = [
        j for j, x in enumerate(values) if x & 1 and (j == 0 or values[j - 1] % 2 == 0)
    ]
    margins = []
    for i, j in zip(core_positions, core_positions[1:]):
        require(macro(values[i])[:2] == (values[j], j - i), 'literal climb core edge')
        margins.append(
            rank(values[i], Fraction(2)) - rank(values[j], Fraction(2)) - (j - i)
        )
    require(
        margins and min(margins) >= 0, 'finite F2 challenge on every inserted core edge'
    )
    return {
        'depth': depth,
        'height': h,
        'C': C,
        'J': J,
        'phase_choices': K + 1,
        'chosen_s': s,
        'g': g,
        'D': D,
        'source': m,
        'inserted': mp,
        'landing': y,
        'landing_height': y.bit_length(),
        'source_observation': observation(m, depth),
        'landing_observation': obs,
        'F2_core_edges': len(margins),
        'F2_min_core_margin': min(margins),
    }


def run():
    rows, domains = [], []
    for depth in (1, 2, 3):
        C, r = fibre(depth)
        domain = cell(depth)
        K, pieces = phase_cover(domain['target'])
        domains.append(
            {'depth': depth, 'C': C, 'r': r, 'K': K, **domain, 'phase_cover': pieces}
        )
        for height in (512, 768, 1024):
            for which in (0, 1, 2):
                m = source(height, C, r, domain['inner'], which)
                rows.append(insert(m, C, r, depth, domain, K))

    # Demonstrate the exact scope. Q2 and the live window reserve are not
    # preserved by the local-fibre construction.
    path = (
        ROOT
        / 'wiki/research/models_computation/nonlinear_divisibility_reserves/joint_energies/odd_core/evidence/util/readout.py'
    )
    spec = importlib.util.spec_from_file_location('paired_reader', path)
    reader = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(reader)
    sample = rows[0]
    m, mp, y = (sample[key] for key in ('source', 'inserted', 'landing'))
    profile = []
    for x in (m, mp, y):
        u = macro(x)[0]
        profile.append(
            {
                'm': x,
                'Q2': reader.observation(x)[2][2],
                'image_Q2': reader.observation(u)[2][2],
                'F2': rank(x, Fraction(2)),
            }
        )
    require(profile[0]['Q2'] != profile[1]['Q2'], 'Q2 is outside the preserved class')
    result = {'domains': domains, 'paths': rows, 'out_of_scope_readouts': profile}
    (HERE / 'adjacent_results.json').write_text(
        json.dumps(result, default=str, indent=2) + '\n'
    )
    return {
        'literal_paths': len(rows),
        'depths': [row['depth'] for row in domains],
        'phase_cover_sizes': [row['K'] + 1 for row in domains],
        'height_pairs': sorted(
            {(row['height'], row['landing_height']) for row in rows}
        ),
        'Q2_pairs': [(row['Q2'], row['image_Q2']) for row in profile],
        'F2_values': [row['F2'] for row in profile],
        'climb_cost': sample['D'],
        'F2_tested_climb_edges': sum(row['F2_core_edges'] for row in rows),
        'F2_min_climb_margin': min(row['F2_min_core_margin'] for row in rows),
    }
