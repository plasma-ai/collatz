"""Exact finite lag sums, full ordinary histories and formal controls."""

from collections import Counter
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json
import sys

ROOT = next(
    (p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
)
CORPUS = ROOT / 'wiki/theory/g2_divergence'
sys.path.insert(
    0, str(CORPUS / 'L4887_bounded_lag_formal_carry_controls/evidence/util')
)
from carry import step, T


def q(a):
    return 3 ** max(-a, 0)


def D(a, c):
    return 4 * F(c, q(a)) + 2 * (F(3) ** a - 1)


def replay(word):
    a, c = (1, 0)
    rows = []
    for e in map(int, word):
        aa, cc, f = step(a, c, e)
        if not D(aa, cc) == F(3**f, 2) * D(a, c) - (F(3) ** aa - 1):
            raise AssertionError(
                'Exact check failed: D(aa, cc) == F(3 ** f, 2) * D(a, c) - (F(3) ** aa - 1)'
            )
        rows.append((a, c, f, e))
        a, c = (aa, cc)
    rows.append((a, c, None, None))
    return rows


def mass(rows, start, end):
    weight, total = (F(1), F(0))
    for t in range(start, end):
        weight *= F(2, 3 ** rows[t][2])
        total += weight * (F(3) ** rows[t + 1][0] - 1)
    if not total == D(*rows[start][:2]) - weight * D(*rows[end][:2]):
        raise AssertionError(
            'Exact check failed: total == D(*rows[start][:2]) - weight * D(*rows[end][:2])'
        )
    return (total, weight)


def excursions(rows):
    zeroes = [t for t, row in enumerate(rows) if row[0] == 0]
    counts, first = (Counter(), {})
    for s, u in zip(zeroes, zeroes[1:]):
        if u == s + 1:
            continue
        val, weight = mass(rows, s, u)
        sign = (val > 0) - (val < 0)
        if not sign != 0:
            raise AssertionError('Exact check failed: sign != 0')
        if not all(((row[0] > 0) == (sign > 0) for row in rows[s + 1 : u])):
            raise AssertionError(
                'Exact check failed: all(((row[0] > 0) == (sign > 0) for row in rows[s + 1:u]))'
            )
        counts[str(sign)] += 1
        first.setdefault(
            str(sign),
            {
                'start': s,
                'end': u,
                'c_start': rows[s][1],
                'c_end': rows[u][1],
                'weighted_mass': str(val),
                'endpoint_weight': str(weight),
            },
        )
    return {'counts': dict(counts), 'first': first}


def ordinary(n, cap=20000):
    x, y, a = (T(n), (n - 1) // 2, 1)
    rows = []
    for t in range(cap):
        c = q(a) * (x + 1) - 3 ** max(a, 0) * (y + 1)
        f, e = (x & 1, y & 1)
        rows.append((a, c, f, e))
        if x in (1, 2) and y in (1, 2):
            break
        aa, cc, ff = step(a, c, e)
        if not ff == f:
            raise AssertionError('Exact check failed: ff == f')
        xx, yy = (T(x), T(y))
        if not cc == q(aa) * (xx + 1) - 3 ** max(aa, 0) * (yy + 1):
            raise AssertionError(
                'Exact check failed: cc == q(aa) * (xx + 1) - 3 ** max(aa, 0) * (yy + 1)'
            )
        if not D(aa, cc) == F(3**f, 2) * D(a, c) - (F(3) ** aa - 1):
            raise AssertionError(
                'Exact check failed: D(aa, cc) == F(3 ** f, 2) * D(a, c) - (F(3) ** aa - 1)'
            )
        a, x, y = (aa, xx, yy)
    else:
        raise AssertionError('ordinary future did not finish')
    return rows


def burst_stats(rows, stages, padding):
    cursor, out = (padding, [])
    for stage in stages:
        s = cursor + stage['p']
        u = s + stage['ell']
        if not all((row[3] == 1 for row in rows[s:u])):
            raise AssertionError(
                'Exact check failed: all((row[3] == 1 for row in rows[s:u]))'
            )
        val, weight = mass(rows, s, u)
        a0 = rows[s][0]
        interruptions = [j for j in range(stage['ell']) if rows[s + j][2] == 0]
        if not all((rows[t + 1][0] <= rows[t][0] for t in range(s, u))):
            raise AssertionError(
                'Exact check failed: all((rows[t + 1][0] <= rows[t][0] for t in range(s, u)))'
            )
        K = 3
        if not abs(val) <= 2 * (3**K + 3 ** (2 * K)):
            raise AssertionError(
                'Exact check failed: abs(val) <= 2 * (3 ** K + 3 ** (2 * K))'
            )
        out.append(
            {
                'ell': stage['ell'],
                'start': s,
                'lag_start': a0,
                'lag_end': rows[u][0],
                'interruptions': interruptions,
                'mass_sign': (val > 0) - (val < 0),
                'mass': str(val),
            }
        )
        cursor = u
    return out


def run():
    entry = '001111111111111111111111011110111010110110111011101111010111'
    controller = json.loads(
        (
            CORPUS
            / 'L4887_bounded_lag_formal_carry_controls/evidence/assets/controller.json'
        ).read_text()
    )
    table = {(r[0], r[1], r[2]): r[3] for r in controller}
    feedback = replay(entry)
    a, c = feedback[-1][:2]
    snapshots = []
    for j in range(4096):
        C = -F(c, q(a))
        r = 6 if C < 1000 + isqrt(j) else 5
        word = table[a, c % 512, r]
        feedback.pop()
        for e in map(int, word):
            aa, cc, f = step(a, c, e)
            if not -5 <= aa <= -3:
                raise AssertionError('Exact check failed: -5 <= aa <= -3')
            if not D(aa, cc) == F(3**f, 2) * D(a, c) - (F(3) ** aa - 1):
                raise AssertionError(
                    'Exact check failed: D(aa, cc) == F(3 ** f, 2) * D(a, c) - (F(3) ** aa - 1)'
                )
            feedback.append((a, c, f, e))
            a, c = (aa, cc)
        feedback.append((a, c, None, None))
        if j in (0, 15, 255, 4095):
            snapshots.append(
                {
                    'block': j + 1,
                    'lag': a,
                    'carry': c,
                    'zero_defect_lag_mass': str(D(a, c)),
                }
            )
    if not all((row[0] < 0 for row in feedback[len(entry) :])):
        raise AssertionError(
            'Exact check failed: all((row[0] < 0 for row in feedback[len(entry):]))'
        )
    mass(feedback, len(entry), len(entry) + 90)
    fast = replay('01' + '110' * 50)
    if not fast[2][:2] == (0, 0):
        raise AssertionError('Exact check failed: fast[2][:2] == (0, 0)')
    if not mass(fast, 2, len(fast) - 1)[0] == 0:
        raise AssertionError('Exact check failed: mass(fast, 2, len(fast) - 1)[0] == 0')
    assets = CORPUS / 'L4890_coupled_quiet_burst_blocks/evidence/assets'
    base = json.loads((assets / 'ordinary_control.json').read_text())
    extension = json.loads((assets / 'extension_30.json').read_text())
    stages = json.loads((assets / 'accepted_blocks.json').read_text())['stages']
    ordinary_results = {}
    for name, n in [
        ('27', 27),
        ('23547', 23547),
        ('17023', 17023),
        ('895_bit', base['original_n']),
        ('963_bit', extension['new_ordinary']['n']),
    ]:
        rows = ordinary(n)
        result = {
            'clocks': len(rows) - 1,
            'terminal': list(rows[-1][:2]),
            'excursions': excursions(rows),
        }
        if name in ('895_bit', '963_bit'):
            ss = stages if name == '895_bit' else stages + [extension['stage']]
            result['bursts'] = burst_stats(rows, ss, 14)
        ordinary_results[name] = result
    short_rows = ordinary(27)
    local_witness = None
    for t, row in enumerate(short_rows[:-1]):
        if row[0] > 0 and row[2] == 0 and (row[3] == 1) and (short_rows[t + 1][0] >= 0):
            local_witness = {
                'n': 27,
                'clock': t,
                'before': list(row),
                'after': list(short_rows[t + 1][:2]),
            }
            break
    if not local_witness is not None:
        raise AssertionError('Exact check failed: local_witness is not None')
    truncation_checks = 0
    for n in (7, 11, 27, 31, 103, 23547):
        x, A, B = (n, 1, 0)
        for m in range(1, n.bit_length() + 1):
            e = x & 1
            if e:
                A *= 3
                B = 3 * B + 2 ** (m - 1)
            x = T(x)
            low = n % 2**m
            z = low
            for _ in range(m):
                z = T(z)
            if not x == A * (n // 2**m) + z:
                raise AssertionError('Exact check failed: x == A * (n // 2 ** m) + z')
            truncation_checks += 1
    out = {
        'feedback_snapshots': snapshots,
        'feedback_lag_signs_after_entry': sorted(
            {(r[0] > 0) - (r[0] < 0) for r in feedback[len(entry) :]}
        ),
        'feedback_excursions': excursions(feedback),
        'fast_lag_mass_after_merge': 0,
        'ordinary': ordinary_results,
        'local_nonnegative_interruption': local_witness,
        'truncation_prefix_checks': truncation_checks,
        'scope': 'Finite identities only for convergent ordinary sources; infinite feedback mass uses the proved zero-defect limit.',
    }
    return out
