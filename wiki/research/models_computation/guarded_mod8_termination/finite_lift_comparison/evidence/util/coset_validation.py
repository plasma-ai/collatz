"""Adversarial checks of the fixed-denominator classification and its counts.

Regenerate numerator_cosets_out.json and coset_bracket_counts.json first.
This checks cyclic-shift invariance with new tails, independently enumerates
one full short joint period, and completes the (k,m)=(16,25) parity class.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations
from math import gcd
from pathlib import Path
import json
import numpy as np
from numerator_cosets import constants, rotations
from coset_brackets import make_actual_tail, single_margins
from joint_bracket import run, F1, F2, RIX, PIJ, PICOL, RHO
from additional_walls import pool, primes, order2, decode
HERE = Path(__file__).resolve().parents[1] / 'output'

def invariant_signature(record):
    """Sort only over group and phase coordinates, never over base data."""
    result = []
    for name in ('1to2', '2to1'):
        counts = np.array(record[name + '_counts']).reshape(6, 3, 3, 6, 2, 3)
        buckets = []
        for s in range(6):
            for bit in range(2):
                for column in range(3):
                    buckets.append(sorted((int(x) for x in counts[:, :, :, s, bit, column].flat)))
        result.append(buckets)
    return result

def scalar_counts(word, joint_period):
    """No prefix scan, array histogram, or imported group multiplication."""
    period = len(word)
    perms = list(permutations(range(3)))
    identity = (0, 1, 2)
    letters = ((1, 0, 2), (1, 2, 0))

    def mul(x, y):
        return tuple((x[y[i]] for i in range(3)))
    l1 = l2 = 0
    for bit in word:
        l1, l2 = (F1[bit][l1], F2[bit][l2])
    start = (l1, l2)
    g, q1, q2 = (identity, 0, 0)
    counts12, counts21 = (Counter(), Counter())
    for i in range(joint_period):
        bit = word[i % period]
        future = [word[(i + j) % period] for j in range(1, period + 1)]
        c = 0
        for b in reversed(future):
            c = F2[b][c]
        zeros = 0
        while future[zeros] == 0:
            zeros += 1
        base = (g, q1, q2, RIX[l1, l2], bit)
        counts12[base + (c,)] += 1
        counts21[base + (zeros % 3,)] += 1
        g = mul(g, letters[bit])
        if bit == 0:
            q1 = (q1 + (l1 == 2)) % 3
            q2 = (q2 + (l2 == 2)) % 3
        l1, l2 = (F1[bit][l1], F2[bit][l2])
    if not ((l1, l2) == start and g == identity and (q1 == q2 == 0)):
        raise ValueError('Failed mathematical obligation: (l1, l2) == start and g == identity and (q1 == q2 == 0)')
    answer = []
    for counts in (counts12, counts21):
        buckets = []
        for s in range(6):
            for bit in range(2):
                for column in range(3):
                    buckets.append(sorted((counts[g, q1, q2, s, bit, column] for g in perms for q1 in range(3) for q2 in range(3))))
        answer.append(buckets)
    return answer

def check():
    families = json.loads((HERE / 'numerator_cosets_out.json').read_text())
    records = json.loads((HERE / 'coset_bracket_counts.json').read_text())
    by_family = {(x['A'], x['B']): x for x in families}
    by_record = {(x['A'], x['B'], x['coset']): x for x in records}
    checked_rotations = 0
    for family in families:
        D, k = (family['denominator'], family['ones'])
        for coset in family['cosets']:
            if not coset['period'] == order2(coset['reduced_denominator']):
                raise ValueError("Failed mathematical obligation: coset['period'] == order2(coset['reduced_denominator'])")
        for w in family['necklace_cosets']:
            v = w
            for _ in range(len(w)):
                _, b, _ = constants(v)
                v2 = v[1:] + v[:1]
                _, b2, _ = constants(v2)
                if not 2 * b2 == 3 ** int(v[0]) * b - int(v[0]) * D:
                    raise ValueError('Failed mathematical obligation: 2 * b2 == 3 ** int(v[0]) * b - int(v[0]) * D')
                if not b2 % D == pow(3, int(v[0]), D) * pow(2, -1, D) * b % D:
                    raise ValueError('Failed mathematical obligation: b2 % D == pow(3, int(v[0]), D) * pow(2, -1, D) * b % D')
                v = v2
                checked_rotations += 1
        if not pow(3, k, D) == pow(2, family['parity_length'], D):
            raise ValueError("Failed mathematical obligation: pow(3, k, D) == pow(2, family['parity_length'], D)")
    rotation_tests = []
    for A, B, ci in ((5, 2, 0), (6, 2, 1), (7, 2, 0)):
        fam = by_family[A, B]
        coset = fam['cosets'][ci]
        r = by_record[A, B, ci]
        b, D, p = (r['offset'], r['denominator'], r['period'])
        bits, pre = make_actual_tail(b, D, p)
        rotated = np.roll(bits, 17 % p)
        r2 = run(None, p, tail_data=(rotated, pre), parameters=(r['ones'], r['parity_length']))
        if not invariant_signature(r) == invariant_signature(r2):
            raise ValueError('Failed mathematical obligation: invariant_signature(r) == invariant_signature(r2)')
        for name in ('1to2', '2to1'):
            x, y = (pool(r, name), pool(r2, name))
            for key in ('cells', 'proved_positive', 'proved_negative', 'worst_lower_margin', 'worst_upper_margin', 'max_frequency_over_rate'):
                if not x[key] == y[key]:
                    raise ValueError('Failed mathematical obligation: x[key] == y[key]')
        if not single_margins(r) == single_margins(r2):
            raise ValueError('Failed mathematical obligation: single_margins(r) == single_margins(r2)')
        next_bits, _ = make_actual_tail(2 * b, D, p)
        if not (bits.tobytes() * 2).find(next_bits.tobytes()) >= 0:
            raise ValueError('Failed mathematical obligation: (bits.tobytes() * 2).find(next_bits.tobytes()) >= 0')
        rotation_tests.append((A, B, ci, p))
    short = next((r for r in records if r['A'] == 6 and r['B'] == 2 and (r['period'] == 138)))
    word, _ = make_actual_tail(short['offset'], short['denominator'], short['period'])
    if not scalar_counts(word.tolist(), short['joint_period']) == invariant_signature(short):
        raise ValueError("Failed mathematical obligation: scalar_counts(word.tolist(), short['joint_period']) == invariant_signature(short)")
    controls = {r['K']: r for r, _ in json.loads((HERE / 'additional_walls_out.json').read_text())}
    if not invariant_signature(short) == invariant_signature(controls[3]):
        raise ValueError('Failed mathematical obligation: invariant_signature(short) == invariant_signature(controls[3])')
    if not invariant_signature(by_record[7, 1, 0]) == invariant_signature(controls[7]):
        raise ValueError('Failed mathematical obligation: invariant_signature(by_record[7, 1, 0]) == invariant_signature(controls[7])')
    fam = by_family[7, 2]
    D = fam['denominator']
    if not (primes(D) == [D] and order2(D) == 296634):
        raise ValueError('Failed mathematical obligation: primes(D) == [D] and order2(D) == 296634')
    if not len(fam['cosets']) == 32:
        raise ValueError("Failed mathematical obligation: len(fam['cosets']) == 32")
    least = set()
    for coset in fam['cosets']:
        if not (coset['gcd'] == 1 and coset['period'] == 296634):
            raise ValueError("Failed mathematical obligation: coset['gcd'] == 1 and coset['period'] == 296634")
        if not coset['least_orbit_residue'] not in least:
            raise ValueError("Failed mathematical obligation: coset['least_orbit_residue'] not in least")
        least.add(coset['least_orbit_residue'])
    if not sum((c['period'] for c in fam['cosets'])) == D - 1:
        raise ValueError("Failed mathematical obligation: sum((c['period'] for c in fam['cosets'])) == D - 1")
    order3class = next((t for t in range(1, 17) if pow(pow(3, t, D), 296634, D) == 1))
    if not order3class == 16:
        raise ValueError('Failed mathematical obligation: order3class == 16')
    extra = rotations('110' * 8 + '0')
    if not len(extra) == 25:
        raise ValueError('Failed mathematical obligation: len(extra) == 25')
    for w in extra:
        a, b, d = constants(w)
        if not (a == 3 ** 16 and d == D and ('111' not in w + w) and (gcd(b, D) == 1)):
            raise ValueError("Failed mathematical obligation: a == 3 ** 16 and d == D and ('111' not in w + w) and (gcd(b, D) == 1)")
        N = 2 * len(w) + 8
        x = -b * pow(D, -1, 2 ** N) % 2 ** N + 2 ** N
        while x % 3 == 0:
            x += 2 ** N
        for j in range(2 * len(w) + 4):
            if not (x > 1 and x % 3 and (x % 8 != 7) and (x % 2 == int(w[j % len(w)]))):
                raise ValueError('Failed mathematical obligation: x > 1 and x % 3 and (x % 8 != 7) and (x % 2 == int(w[j % len(w)]))')
            x = (3 * x + 1) // 2 if x % 2 else x // 2
    minimum_ratios = {}
    for name in ('1to2', '2to1'):
        maxima = []
        for r in records:
            if (r['A'], r['B']) != (7, 2):
                continue
            check = pool(r, name)
            if not check['proved_negative'] > 0:
                raise ValueError("Failed mathematical obligation: check['proved_negative'] > 0")
            maxima.append(F(check['max_frequency_over_rate']))
        minimum_ratios[name] = str(min(maxima))
        if not min(maxima) > F(50719, 50000):
            raise ValueError('Failed mathematical obligation: min(maxima) > F(50719, 50000)')
    result = {'rotation_formula_checks': checked_rotations, 'cut_invariance_tests': rotation_tests, 'independent_scalar_count_period': short['joint_period'], 'previous_wall_controls_matched': [3, 7], 'complete_denominator': D, 'all_nonzero_cosets': 32, 'binary_period': 296634, 'order_of_3_modulo_2_subgroup': 16, 'complete_111_free_parity_words': fam['phase_words'] + len(extra), 'minimum_of_maximum_frequency_over_rate': minimum_ratios}
    (HERE / 'coset_validation_out.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))
if __name__ == '__main__':
    check()
