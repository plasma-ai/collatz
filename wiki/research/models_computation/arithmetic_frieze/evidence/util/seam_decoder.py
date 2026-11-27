from fractions import Fraction as Q
from math import prod
import json

def run():

    def v2(x):
        x = Q(x)
        a = 0
        while x.numerator % 2 == 0:
            x /= 2
            a += 1
        while x.denominator % 2 == 0:
            x *= 2
            a -= 1
        return a

    def orbit_record(xs, m, c=1):
        xs = list(map(Q, xs))
        qs = []
        aa = []
        for i, x in enumerate(xs):
            s = m * x + c
            a = v2(s)
            y = s / 2 ** a
            if not y == xs[(i + 1) % len(xs)]:
                raise ValueError((xs, m, c, i, y))
            if not (a >= 1 and v2(x) == 0):
                raise ValueError('exact identity failed')
            qs.append(2 ** a)
            aa.append(a)
        return (xs, qs, aa, prod(qs) - m ** len(xs))

    def one_seam(xs, m, c=1, t=1):
        xs, qs, aa, d = orbit_record(xs, m, c)
        n = len(xs)
        prefix = prod(qs[:-1])
        target = Q(1) + Q(t * d, c)
        rec = {'source': list(map(str, xs)), 'm': m, 'c': c, 't': t, 'D': d, 'required_power': str(target), 'last_exponent': aa[-1]}
        b = v2(target) if target > 0 else -1
        if target <= 0 or target != 2 ** b or b < 1 or (b >= aa[-1]):
            return {**rec, 'result': 'failed dyadic return or final exponent'}
        result = []
        p = 1
        for j in range(n - 1):
            result.append(xs[j] + Q(t * m ** j * prefix, p))
            p *= qs[j]
        result.append((xs[-1] + t * m ** (n - 1)) / 2 ** b)
        result = list(map(Q, result))
        out, oq, oa, od = orbit_record(result, m, c)
        if not od == d:
            raise ValueError('exact identity failed')
        if not oa == aa[:-2] + [aa[-2] + b, aa[-1] - b]:
            raise ValueError('exact identity failed')
        return {**rec, 'result': 'native closed cycle', 'output': list(map(str, out)), 'exponents': oa, 'integer': all((x.denominator == 1 for x in out)), 'max_before': str(max(xs)), 'max_after': str(max(out)), 'strict_max_drop': max(out) < max(xs), 'shares_source_label': bool(set(xs) & set(out))}
    for name, xs, m, c in [('plus5_13', [13, 33, 83], 5, 1), ('plus5_17', [17, 43, 27], 5, 1), ('minus3_5', [5, 7], 3, -1), ('minus3_17', [17, 25, 37, 55, 41, 61, 91], 3, -1), ('rational_19/5', [Q(19, 5), Q(31, 5), Q(49, 5)], 3, 1), ('rational_5/7', [Q(5, 7), Q(11, 7)], 3, 1), ('terminal', [1, 1, 1], 3, 1)]:
        print(json.dumps({'name': name, **one_seam(xs, m, c)}), flush=True)
    if not [Q(7) + 4, Q(11) + 3 * 2, (Q(17) + 9) / 2] == [11, 17, 13]:
        raise ValueError('exact identity failed')
    print(json.dumps({'open_prefix': [7, 11, 17], 'shifted_native_prefix': [11, 17, 13], 'closed': False, 'shares_source_label': True}), flush=True)
    for m, limit in [(3, 10000), (5, 1000)]:
        power = m
        candidates = []
        eligible = []
        for n in range(2, limit + 1):
            power *= m
            E = power.bit_length()
            d = (1 << E) - power
            bmax = E - n
            if d >= 1 << bmax:
                continue
            candidates.append((n, E, d, bmax))
            for b in range(1, bmax + 1):
                if ((1 << b) - 1) % d == 0:
                    eligible.append((n, E, d, b, ((1 << b) - 1) // d))
        if m == 3:
            if not (not candidates and (not eligible)):
                raise ValueError('exact identity failed')
        elif not (3, 7, 3, 2, 1) in eligible:
            raise ValueError('exact identity failed')
        print(json.dumps({'m': m, 'lengths_checked': [2, limit], 'small_enough_D': candidates, 'eligible_integral_shifts': eligible}), flush=True)
