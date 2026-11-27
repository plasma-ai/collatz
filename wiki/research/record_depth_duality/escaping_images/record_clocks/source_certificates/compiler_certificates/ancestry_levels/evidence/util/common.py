"""Exact finite algorithms; failures remain active under Python -O."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product


def affine(word):
    B = H = 0
    for n, bit in enumerate(word):
        if bit == '1':
            B = 3 * B + 2**n
            H += 1
    return (len(word), H, B)


def native(code):
    return ''.join(('110' if b == '0' else '101' for b in code))


def suffix_injection(max_t=11):
    reports = []
    for t in range(1, max_t + 1):
        codes = [''.join(w) for w in product('01', repeat=t)]
        rows = [(w, affine(native(w))[2]) for w in codes]
        for j in range(1, 2 * t + 1):
            M = 3**j
            inverse = pow(8, -t, M)
            suffix_len = (j + 1) // 2
            fibres = defaultdict(set)
            for w, B in rows:
                fibres[B * inverse % M].add(w[-suffix_len:])
            if not all((len(v) == 1 for v in fibres.values())):
                raise ArithmeticError('all((len(v) == 1 for v in fibres.values()))')
        reports.append({'t': t, 'words': len(rows), 'all_odd_budgets_checked': 2 * t})
    return reports


def trim_test(max_n=14):
    count = 0
    for n in range(1, max_n + 1):
        for bits in product('01', repeat=n):
            w = ''.join(bits)
            y = F(1)
            values = [y]
            for b in w:
                y = (3 * y + 1) / 2 if b == '1' else y / 2
                values.append(y)
            if y <= 1:
                continue
            cut = max((i for i in range(n) if values[i] <= 1))
            v = w[cut:]
            z = F(1)
            for b in v:
                z = (3 * z + 1) / 2 if b == '1' else z / 2
                if not z > 1:
                    raise ArithmeticError('z > 1')
            if not z >= y:
                raise ArithmeticError('z >= y')
            if not v.count('0') < v.count('1'):
                raise ArithmeticError("v.count('0') < v.count('1')")
            _, j, B = affine(v)
            if not F(3**j + B, 2 ** len(v)) <= 2 * F(3, 2) ** j - 1:
                raise ArithmeticError(
                    'F(3 ** j + B, 2 ** len(v)) <= 2 * F(3, 2) ** j - 1'
                )
            count += 1
    return {'max_native_length': max_n, 'trimmed_histories': count}


def sound_coordinates():
    g = 8
    Y = 2 * g - 5
    gp = 9 * g // 8
    Yp = (9 * Y + 5) // 8
    if not (g, gp, Y, Yp) == (8, 9, 11, 13):
        raise ArithmeticError('(g, gp, Y, Yp) == (8, 9, 11, 13)')
    if not (gp % 9 == 0 and Yp % 9 == 4):
        raise ArithmeticError('gp % 9 == 0 and Yp % 9 == 4')
    if not (8 * 4 - 5) // 9 == 3:
        raise ArithmeticError('(8 * 4 - 5) // 9 == 3')
    return {
        'source_g': g,
        'endpoint_g': gp,
        'source_Y': Y,
        'endpoint_Y': Yp,
        'native_endpoint_cylinder': [13, 18],
        'ternary_only_least_endpoint': 4,
    }


def controls():
    fixtures = [
        (3, -1, [5, 7, 10]),
        (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]),
        (5, 1, [13, 33, 83, 208, 104, 52, 26]),
        (5, 1, [17, 43, 108, 54, 27, 68, 34]),
    ]
    for a, c, values in fixtures:
        for x, y in zip(values, values[1:] + values[:1]):
            if not ((a * x + c) // 2 if x & 1 else x // 2) == y:
                raise ArithmeticError('((a * x + c) // 2 if x & 1 else x // 2) == y')
    return [dict(a=a, c=c, cycle=v) for a, c, v in fixtures]


def carry_envelope(bound=10, depthcap=150):
    """First test of a MINIMUM-CARRY interval relaxation, not an exact search.

    For each (s,last2), store a lower bound on c and allow every integer c
    above it satisfying the next divisibility. Thus a failure is a failure
    of this relaxation; it is not a native counterexample. Logs retain the
    first relaxed transition using a nonexistent predecessor carry.
    """
    words = [(''.join(w),) + affine(''.join(w))[1:] for w in product('01', repeat=3)]
    current = {(0, ''): 0}
    trace = {(0, ''): []}
    report = None
    for depth in range(1, depthcap + 1):
        nxt = dict(current)
        nt = dict(trace)
        for (s, tail), cmin in current.items():
            for bit in (0, 1):
                if tail == str(bit) * 2:
                    continue
                for word, H, B in words:
                    K, J = (max(s, 0) + 2, max(-s, 0) + H)
                    ss = K - J
                    if not -bound <= ss <= bound:
                        continue
                    div = 3 ** min(K, J)
                    const = 3 ** max(s, 0) * (5 + 2 * bit) - 3 ** max(-s, 0) * B
                    cres = -const * pow(8, -1, div) % div if div > 1 else 0
                    c = cmin + (cres - cmin) % div
                    cc = (8 * c + const) // div
                    key = (ss, (tail + str(bit))[-2:])
                    if key in nxt and cc >= nxt[key]:
                        continue
                    nxt[key] = cc
                    nt[key] = trace[s, tail] + [
                        dict(s=s, cmin=cmin, used_c=c, bit=bit, word=word, ss=ss, cc=cc)
                    ]
                    if ss >= 0 and 3**ss + cc < 1:
                        report = dict(
                            depth=depth,
                            target=[ss, cc, key[1]],
                            path=nt[key],
                            note='Relaxed carry, not an exact native witness',
                        )
                        return report
        if nxt == current:
            return dict(stable=True, depth=depth, states=len(nxt), bound=bound)
        current, trace = (nxt, nt)
    return dict(stable=False, depth=depthcap, states=len(current), bound=bound)


def two_sided(max_n=3, max_m=3):
    checked = 0
    for n in range(1, max_n + 1):
        for m in range(1, max_m + 1):
            for bits in product((0, 1), repeat=n + m):
                P = 0
                for i, e in enumerate(bits):
                    P = 9 * P + e * 8**i
                mod = 8 ** (n + m)
                r = -P * pow(9 ** (n + m), -1, mod) % mod
                r = r or mod
                g = r
                for e in bits[:n]:
                    if not (9 * g + e) % 8 == 0:
                        raise ArithmeticError('(9 * g + e) % 8 == 0')
                    g = (9 * g + e) // 8
                middle = g
                for e in reversed(bits[:n]):
                    if not (8 * g - e) % 9 == 0:
                        raise ArithmeticError('(8 * g - e) % 9 == 0')
                    g = (8 * g - e) // 9
                if not g == r:
                    raise ArithmeticError('g == r')
                checked += 1
                if not middle > 0:
                    raise ArithmeticError('middle > 0')
    return {'words': checked, 'n_max': max_n, 'm_max': max_m}
