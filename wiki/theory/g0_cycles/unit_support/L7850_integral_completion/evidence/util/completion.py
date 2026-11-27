"""Support-contained integral determinant completion and its exact controls."""
from fractions import Fraction as Q
from sympy import Matrix, Poly, expand, factorint, rem, symbols
from . import fixtures as ft

def valuations(n, primes):
    if not (n > 0 and n.denominator == 1):
        raise ValueError('Failed exact obligation: n > 0 and n.denominator == 1')
    n = n.numerator
    row = []
    for p in primes:
        e = 0
        while n % p == 0:
            e += 1
            n //= p
        row.append(e)
    if not n == 1:
        raise ValueError('Failed exact obligation: n == 1')
    return row

def closure(initial, primes, bound=10 ** 18, max_count=1000):
    values = sorted(set((int(n) for n in initial)))
    have = set(values)
    witnesses = {str(n): None for n in values}
    too_high = []
    count_limited = False
    i = 0
    while i < len(values):
        a = values[i]
        for b in values[:i]:
            p, q = sorted([a, b])
            numerator, denominator = (p * (q + 1), q - p)
            if numerator % denominator:
                continue
            t = numerator // denominator
            if t in have:
                continue
            if t > bound:
                too_high.append([p, q, t])
                continue
            valuations(Q(t), primes)
            valuations(Q(t + 1), primes)
            have.add(t)
            values.append(t)
            witnesses[str(t)] = [p, q]
            if len(values) >= max_count:
                count_limited = True
                break
        if count_limited:
            break
        i += 1
    vectors = [valuations(Q(n), primes) for t in values for n in [t, t + 1]]
    rank = int(Matrix(vectors).rank())
    return {'values': sorted(values), 'count': len(values), 'witnesses': witnesses, 'height_bound': bound, 'count_bound': max_count, 'too_high': too_high, 'count_limited': count_limited, 'fixed_point_proved': not too_high and (not count_limited), 'coordinate_rank': rank, 'symmetry_pair_rank': 2 * rank, 'symmetry_solution_count': 6 * len(values) - (3 if 1 in have else 0), 'count_bound_exponent': 16 * rank + 8}

def run():
    out = {'integer_closures': {}, 'rational_first_pass': {}, 'identity': {}}
    U, V, W, X, z = symbols('U V W X z')
    u = [U - z ** t * V for t in range(3)]
    v = [W - z ** t * X for t in range(3)]
    w = [U * X - z ** t * V * W for t in range(3)]
    polynomial = u[1] * v[1] * w[0] + z * u[0] * v[2] * w[1] + z * z * u[2] * v[0] * w[2]
    remainder = rem(Poly(expand(polynomial), z), Poly(z * z + z + 1, z)).as_expr()
    if not remainder == 0:
        raise ValueError('Failed exact obligation: remainder == 0')
    out['identity']['polynomial_remainder'] = str(remainder)
    fixtures = dict(ft.FIX)
    fixtures['ordinary_path_7'] = {'rows': [(7, 1, 11), (11, 1, 17), (17, 2, 13), (13, 3, 5), (5, 4, 1), (1, 2, 1)], 'mult': 3, 'c': 1, 'denom': 1}
    balanced_rows = [(65, 2, 49)] + 2 * [(7, 1, 11), (11, 1, 17), (17, 2, 13)] + [(13, 3, 5)]
    if not (len(balanced_rows) == 8 and sum((a for _, a, _ in balanced_rows)) == 13):
        raise ValueError('Failed exact obligation: len(balanced_rows) == 8 and sum((a for _, a, _ in balanced_rows)) == 13')
    source_product, target_product = (1, 1)
    for n, a, y in balanced_rows:
        if not (3 * n + 1 == 2 ** a * y and n % 2 and n % 3):
            raise ValueError('Failed exact obligation: 3 * n + 1 == 2 ** a * y and n % 2 and n % 3')
        source_product *= n
        target_product *= y
    if not source_product == target_product:
        raise ValueError('Failed exact obligation: source_product == target_product')
    if not sorted((n for n, _, _ in balanced_rows)) != sorted((y for _, _, y in balanced_rows)):
        raise ValueError('Failed exact obligation: sorted((n for n, _, _ in balanced_rows)) != sorted((y for _, _, y in balanced_rows))')
    fixtures['balanced_multiset_65'] = {'rows': balanced_rows, 'mult': 3, 'c': 1, 'denom': 1}
    for name, f in fixtures.items():
        pairs = [(small, big) for big, small in ft.pairs_of(f['rows'], f['mult'], f['c'], f['denom'])]
        if any((B - A != 1 or A.denominator != 1 for A, B in pairs)):
            offset = abs(Q(f['c'], f['denom']))
            starts = sorted((A / offset for A, _ in pairs))
            candidates = []
            for i, A in enumerate(starts):
                for C in starts[i + 1:]:
                    t = A * (C + 1) / (C - A)
                    candidates.append({'inputs': [str(A), str(C)], 'result': str(t), 'support': ft.support([t, t + 1]), 'integral': t.denominator == 1})
            out['rational_first_pass'][name] = candidates
            continue
        primes = ft.support([v for pair in pairs for v in pair])
        initial = [A for A, _ in pairs]
        if 2 in primes and 3 in primes:
            initial += [Q(1), Q(2), Q(3), Q(8)]
        result = closure(initial, primes)
        ordinary = []
        for t in result['values']:
            A, B = (t, t + 1) if f['c'] > 0 else (t + 1, t)
            if A % f['mult'] == 0:
                n = A // f['mult']
                if n % 2 and n % f['mult']:
                    y, a = ft.odd_part(B)
                    if not f['mult'] * n + f['c'] == 2 ** a * y:
                        raise ValueError("Failed exact obligation: f['mult'] * n + f['c'] == 2 ** a * y")
                    ordinary.append([n, a, y])
        result['ordinary_rows'] = ordinary
        original_inputs = {n for n, _, _ in f['rows']}
        result['new_ordinary_rows'] = [r for r in ordinary if r[0] not in original_inputs]
        result['support'] = primes
        out['integer_closures'][name] = result
    if not out['rational_first_pass']['R47'] == out['rational_first_pass']['Q47']:
        raise ValueError("Failed exact obligation: out['rational_first_pass']['R47'] == out['rational_first_pass']['Q47']")
    orbit65 = [65]
    while orbit65[-1] != 1:
        orbit65.append(ft.odd_part(3 * orbit65[-1] + 1)[0])
    if not all((n in orbit65[:-1] for n, _, _ in balanced_rows)):
        raise ValueError('Failed exact obligation: all((n in orbit65[:-1] for n, _, _ in balanced_rows))')
    out['balanced_multiset'] = {'rows': balanced_rows, 'source_product': source_product, 'target_product': target_product, 'orbit65': orbit65, 'is_successor_multiset_match': False}
    source_support = set(out['integer_closures']['ordinary_path_7']['support'])
    followups = []
    for n, a, y in out['integer_closures']['ordinary_path_7']['new_ordinary_rows']:
        z, b = ft.odd_part(3 * y + 1)
        new_primes = sorted(set(ft.support([Q(z)])) - source_support)
        followups.append({'row': [n, a, y], 'next_row': [y, b, z], 'new_primes': new_primes})
    out['ordinary_path_7_followups'] = followups
    adjacent_completions = []
    for n in range(3, 10000, 2):
        if n % 3 == 0:
            continue
        y, a = ft.odd_part(3 * n + 1)
        if y == n:
            continue
        lo, hi = sorted([3 * n, 3 * y])
        numerator, denominator = (lo * (hi + 1), hi - lo)
        if numerator % denominator == 0:
            adjacent_completions.append([n, a, y, numerator // denominator])
    if not adjacent_completions == [[5, 4, 1, 4], [13, 3, 5, 25], [17, 2, 13, 169]]:
        raise ValueError('Failed exact obligation: adjacent_completions == [[5, 4, 1, 4], [13, 3, 5, 25], [17, 2, 13, 169]]')
    out['adjacent_completion_check'] = adjacent_completions
    s = Q(94, 57) + Q(178, 141) + Q(304, 267)
    norm_real, norm_nonreal = (s - 4, s * s + 4 * s + 16)
    out['hesse_norms'] = {label: {'value': str(t), 'numerator_factors': factorint(t.numerator), 'denominator_factors': factorint(t.denominator)} for label, t in [('real_phase', norm_real), ('nonreal_phase', norm_nonreal)]}
    return out
