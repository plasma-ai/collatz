"""Exact first tests of the three-site mountain and cross-segment proposals.

Rational controls are explicitly nonintegral. They test the geometric/pin-size
consumer, not the existence of an ordinary 3x+1 cycle. Native cycles test the
sign/multiplier-uniform run identity. No floats decide an inequality.
"""
from fractions import Fraction as F
from itertools import combinations, product
from checking import need
from isolation import cycle

def val2(x):
    n, d = (x.numerator, x.denominator)
    need(n != 0, 'n != 0')
    a = (abs(n) & -abs(n)).bit_length() - 1
    b = (d & -d).bit_length() - 1
    return a - b

def run_rows(word, values, q=3, forcing=1):
    starts = [(i + 1) % len(word) for i, e in enumerate(word) if e >= 2]
    rows = []
    for start in starts:
        j, k = (start, 0)
        while word[j] == 1:
            k += 1
            j = (j + 1) % len(word)
        end, E = ((j + 1) % len(word), word[j])
        x, y = (values[start], values[end])
        if q == 3 and forcing == 1:
            s, sp = (x + 1, y + 1)
            G = F(3 ** (k + 1), 2 ** (k + E))
            delta = 1 - F(1, 2 ** (E - 1))
            need(sp == G * s + delta, 'sp == G * s + delta')
            need(val2(s) == k + 1, 'val2(s) == k + 1')
            u = s / 2 ** (k + 1)
            need(2 ** (E - 1) * y + 1 == 3 ** (k + 1) * u, '2 ** (E - 1) * y + 1 == 3 ** (k + 1) * u')
            rows.append(dict(start=start, k=k, E=E, u=str(u), u_at_least_one=u >= 1, integer=u.denominator == 1))
        else:
            c = F(forcing, q - 2)
            G = F(q ** (k + 1), 2 ** (k + E))
            delta = c * (1 - F(1, 2 ** (E - 1)))
            need(y + c == G * (x + c) + delta, 'y + c == G * (x + c) + delta')
            rows.append(dict(start=start, k=k, E=E))
    return rows

def mountain_profiles():
    rows = []
    for K in (60, 94, 147, 200):
        A = (3 ** K).bit_length()
        w = [1] * K
        cursor = 0
        for length in [6, 7, 11, 15] + [18] * 20:
            cursor += length
            if cursor >= K:
                break
            w[cursor - 1] = 2
        w[-1] += A - sum(w)
        need(w[-1] >= 2, 'w[-1] >= 2')
        xs = cycle(w)
        need(all((val2(3 * x + 1) == e for x, e in zip(xs, w))), 'all((val2(3 * x + 1) == e for x, e in zip(xs, w)))')
        rr = run_rows(w, xs)
        L = (K - 3 + 2) // 3
        tall = max(xs) >= 2 * 3 ** L + 1
        rows.append(dict(K=K, A=A, exponents=w, minimum=str(min(xs)), maximum=str(max(xs)), min_at_start=min(xs) == xs[0], all_run_pins_at_least_one=all((r['u_at_least_one'] for r in rr)), minimum_above_33=min(xs) > 33, three_site_height=tall, ordinary=all((x.denominator == 1 for x in xs)), runs=rr))
    survivors = [r for r in rows if r['three_site_height'] and r['minimum_above_33'] and r['all_run_pins_at_least_one']]
    need(survivors, 'survivors')
    need(all((not r['ordinary'] for r in survivors)), "all((not r['ordinary'] for r in survivors))")
    return rows

def pair_maximum_countermodel():
    source = ([1] * 19 + [13]) * 3
    target = list(source)
    target[19] = 1
    target[39] = 1
    target[59] = 37
    xs, ys = (cycle(source), cycle(target))
    H = 2 * 3 ** 19 + 1
    need(max(xs) < H < max(ys), 'max(xs) < H < max(ys)')
    need(sum((e != f for e, f in zip(source, target))) == 3, 'sum((e != f for e, f in zip(source, target))) == 3')
    return dict(K=60, A=96, source_max=str(max(xs)), target_max=str(max(ys)), pair_height=H, source_ordinary=all((x.denominator == 1 for x in xs)), target_ordinary=all((y.denominator == 1 for y in ys)))

def compose_pair(p, q):
    M = 3 ** (2 * p + 3 * q)
    D = 2 ** (3 * p + 5 * q)
    c = F(11, 5) * 8 ** p * (32 ** q - 27 ** q)
    need(c.denominator == 1, 'c.denominator == 1')
    return (M, D, int(c))

def cross_segment_identities():
    records = []
    for pars in ((1, 1, 2, 1, 3, 2), (1, 2, 2, 3, 4, 1), (2, 1, 3, 2, 5, 3)):
        p1, q1, p2, q2, p3, q3 = pars
        blocks = [(1, 1, 0) * p + (1, 1, 1, 0, 0) * q for p, q in ((p1, q1), (p2, q2), (p3, q3))]
        word = sum(blocks, ())
        M, D, c = (1, 1, 0)
        for p, q in ((p1, q1), (p2, q2), (p3, q3)):
            m, d, a = compose_pair(p, q)
            M, D, c = (m * M, d * D, m * c + a * D)
        if D <= M:
            records.append(dict(parameters=pars, positive=False))
            continue
        U = F(c, D - M)
        x = 4 * U - 5
        states = []
        for bit in word:
            states.append(x)
            need(x.numerator % 2 == bit and x.denominator % 2, 'x.numerator % 2 == bit and x.denominator % 2')
            x = (3 ** bit * x + bit) / 2
        need(x == states[0], 'x == states[0]')
        matches = 0
        longest = 0
        for i, j in combinations(range(len(word)), 2):
            length = 0
            while length < len(word) and word[(i + length) % len(word)] == word[(j + length) % len(word)]:
                length += 1
            if not length:
                continue
            k = sum((word[(i + t) % len(word)] for t in range(length)))
            delta_start = states[j] - states[i]
            delta_end = states[(j + length) % len(word)] - states[(i + length) % len(word)]
            need(2 ** length * delta_end == 3 ** k * delta_start, '2 ** length * delta_end == 3 ** k * delta_start')
            matches += 1
            longest = max(longest, length)
        records.append(dict(parameters=pars, positive=True, minimum_U=str(min(((s + 5) / 4 for s in states))), common_windows=matches, longest=longest, ordinary=all((s.denominator == 1 for s in states))))
    return records
