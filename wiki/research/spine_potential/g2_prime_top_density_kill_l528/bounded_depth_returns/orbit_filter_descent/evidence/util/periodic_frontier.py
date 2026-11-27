"""Complete finite frontier for periodic negative-offset repayment.

This classifies periodic-offset continuations of the fixed zero ternary
guard. Aperiodic signed inverse branches are outside that classification.
"""
from fractions import Fraction as Q

def signed(x):
    return (3 * x - 1) // 2 if x % 2 else x // 2

def cycle_from(x):
    seen = {}
    path = []
    y = x
    while y not in seen:
        if len(path) >= 100000:
            raise RuntimeError('unclassified signed root')
        seen[y] = len(path)
        path.append(y)
        y = signed(y)
    cyc = path[seen[y]:]
    return (path, cyc, seen[y] == 0)

def frontier():
    front = [(Q(-677, 16384), 0, '')]
    short_min = Q(37179, 16384)
    for length in range(14):
        nxt = []
        for b, o, w in front:
            nxt.append((2 * b, o, w + '0'))
            c = (2 * b - 1) / 3
            if c.denominator & c.denominator - 1 == 0:
                nxt.append((c, o + 1, w + '1'))
        front = nxt
        for _, o, _ in front:
            p = Q(37179, 16384) * Q(2 ** (length + 1), 3 ** o)
            short_min = min(short_min, p)
    if not short_min == Q(153, 128) > 1:
        raise RuntimeError('Exact obligation failed: short_min == Q(153, 128) > 1')
    if not len(front) == 97:
        raise RuntimeError('Exact obligation failed: len(front) == 97')
    rows = []
    for b, o, w in front:
        if not (b.denominator == 1 and b < 0):
            raise RuntimeError('Exact obligation failed: b.denominator == 1 and b < 0')
        root = int(-b)
        price = 17 * Q(3) ** (7 - o)
        path, cyc, on_cycle = cycle_from(root)
        rec = {'root': root, 'odd_count': o, 'price': str(price), 'word': w[::-1], 'signed_preperiod': len(path) - len(cyc), 'signed_cycle': cyc, 'root_on_cycle': on_cycle}
        if on_cycle:
            pattern = ''.join((str(v % 2) for v in cyc))
            z, p = (root, price)
            rev = ''
            extra_odds = 0
            while p >= 1:
                bit = pattern[::-1][len(rev) % len(pattern)]
                if bit == '0':
                    z, p = (2 * z, 2 * p)
                else:
                    if not z % 3 == 1:
                        raise RuntimeError('Exact obligation failed: z % 3 == 1')
                    z, p = ((2 * z + 1) // 3, 2 * p / 3)
                    extra_odds += 1
                rev += bit
                if len(rev) > 10000:
                    raise RuntimeError('cycle did not repay')
            rec['first_paid'] = {'zero_digits': o + extra_odds - 7, 'source_offset': -z, 'price': str(p), 'word': rev[::-1] + w[::-1], 'word_length': len(rev) + 14}
        rows.append(rec)
    rows.sort(key=lambda d: (Q(d['price']), d['root']))
    paid = [r for r in rows if r['root_on_cycle']]
    best = min(paid, key=lambda r: (r['first_paid']['zero_digits'], r['first_paid']['word_length']))
    if not (best['root'] == 10 and best['price'] == '17'):
        raise RuntimeError("Exact obligation failed: best['root'] == 10 and best['price'] == '17'")
    if not best['first_paid']['zero_digits'] == 38:
        raise RuntimeError("Exact obligation failed: best['first_paid']['zero_digits'] == 38")
    if not best['first_paid']['source_offset'] == -5:
        raise RuntimeError("Exact obligation failed: best['first_paid']['source_offset'] == -5")
    if not best['first_paid']['word_length'] == 70:
        raise RuntimeError("Exact obligation failed: best['first_paid']['word_length'] == 70")
    return {'frontier_count': len(front), 'short_min_price': str(short_min), 'cycle_rows': len(paid), 'optimal_periodic_offset': best, 'frontier': rows}

def alternative_a():
    front = [Q(21167, 8192)]
    for _ in range(13):
        nxt = []
        for b in front:
            nxt.append(2 * b)
            c = (2 * b - 1) / 3
            if c.denominator & c.denominator - 1 == 0:
                nxt.append(c)
        front = nxt
    if not (len(front) == 72 and all((b.denominator == 1 and b > 0 for b in front))):
        raise RuntimeError('Exact obligation failed: len(front) == 72 and all((b.denominator == 1 and b > 0 for b in front))')
    return {'initial_offset': '21167/8192', 'steps_to_integers': 13, 'frontier_count': len(front), 'minimum_integer': int(min(front)), 'negative_cycle_reachable': False}
