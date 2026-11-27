"""Exact scope counterexamples and bounded window consistency tests."""

from fractions import Fraction as F
from itertools import product
from math import gcd

from util.core import chart, edge, inputs, need, physical, source, trace, valuation


def coalescence():
    rows = []
    for name, padding in inputs().items():
        if name not in (
            'coprime_contents_61',
            'square_free_179',
            'known_grouped_61',
            'late_defect',
        ):
            continue
        row = source(padding)
        xs, e = row['anchors'], row['E']
        for i, a in enumerate(padding):
            if a != 4 or padding[i - 1] not in (0, 1):
                continue
            phase = (i + 1) % len(padding)
            tail = padding[phase:] + padding[:phase]
            values, bits = trace(chart('J', xs[phase]), e)
            shadows, _ = trace(chart('G', xs[phase]), e)
            meet = next((t for t in range(e + 1) if values[t] == shadows[t]), None)
            resets = []
            time = odds = 0
            for length, aa in enumerate(tail, 1):
                time += aa + 8
                odds += aa + 4
                x = xs[(phase + length) % len(padding)]
                for label in ('G', 'A', 'B'):
                    clock = time - (label in ('A', 'B'))
                    if (
                        values[clock] == chart(label, x)
                        and sum(bits[:clock]) == odds + 2
                    ):
                        need(
                            edge('J', label, tail[:length]) == bits[:clock],
                            'reset identity',
                        )
                        resets.append((length, label, clock))
            rows.append((name, i, meet, resets))
    return rows


def swap():
    padding = [0, 1, 2, 2, 1, 0, 0, 1, 4]
    row = physical(padding)
    x = row['anchors'][0]
    need(x == F(27077111706531232015837153, 9644817742558075894361621), 'swap source')
    u, v = edge('G', 'J', padding), edge('J', 'G', padding)
    need(u is not None and v is not None, 'both exact swap identities')
    need((sum(u), len(u), sum(v), len(v)) == (45, 83, 49, 83), 'swap clocks')
    g, j = chart('G', x), chart('J', x)
    gv, gb = trace(g, 166)
    jv, jb = trace(j, 166)
    need(gv[83] == j and jv[83] == g and g != j, 'distinct exchanged values')
    need(gv[-1] == g and jv[-1] == j, 'two periodic paths')
    need(gb[:83] == u and jb[:83] == v, 'literal swap branches')
    need(all(a != b for a, b in zip(gv, jv, strict=True)), 'no equal-time coalescence')
    need(min(row['values']) < 5 * row['q'], 'swap outside minimum-five domain')
    need(
        row['valuations43'][2] != row['valuations43'][0] - 1, 'swap outside missing-43'
    )
    return max(a / b for a, b in zip(jv, gv, strict=True))


def constant_padding():
    rows = []
    for a in (0, 1, 2):
        row = source([a])
        x, e = row['anchors'][0], row['E']
        y = chart('J', x)
        n, d = y.numerator, y.denominator
        seen, hits = {}, []
        while n not in seen:
            t = len(seen)
            seen[n] = t
            for label in ('G', 'A', 'B'):
                if F(n, d) == chart(label, x):
                    hits.append((t, label))
            n = (3 * n + d) // 2 if n & 1 else n // 2
            need(len(seen) < 20000, 'bounded eventual-cycle check')
        begin, period = seen[n], len(seen) - seen[n]
        for t, label in hits:
            offset = 0 if label == 'G' else 1
            need(
                t >= begin and (t + offset) % gcd(period, e) != 0, 'no synchronized hit'
            )
        rows.append((a, begin, period, hits))
    return rows


def crt_window(word, depth):
    """Least positive two-sided CRT lift for the central rho."""
    b = [a + 4 for a in word]

    def section(left, right):
        k = e = c = 0
        for i in range(left, right):
            c = 3 ** b[i] * c + 2**e
            k += b[i]
            e += b[i + 1] + 4
        return k, e, c

    k, e, c = section(0, depth)
    m3 = 3**k
    r3 = 43 * c * pow(2, -e, m3) % m3
    k, e, c = section(depth, 2 * depth)
    m2 = 2**e
    r2 = -43 * c * pow(3, -k, m2) % m2
    r = r3 + m3 * ((r2 - r3) * pow(m3, -1, m2) % m2)
    need(0 < r < m3 * m2 and gcd(r, 6) == 1, 'positive CRT representative')
    return r, m3 * m2


def window_count(depth, maximum):
    alphabet = range(maximum + 1)
    states = {w: crt_window(w, depth) for w in product(alphabet, repeat=2 * depth + 1)}
    count = 0
    for w, (r, _) in states.items():
        for a in alphabet:
            s, _ = states[w[1:] + (a,)]
            if 2 ** (w[depth + 1] + 8) * s == 3 ** (w[depth] + 4) * r + 43:
                count += 1
    return len(states), count


def scope_witnesses():
    word = (0, 1, 4, 2, 1, 0)
    r, m = crt_window(word[:-1], 2)
    s, n = crt_window(word[1:], 2)
    need(
        (r, m, s, n) == (8744416693, 10319560704, 56027458909, 208971104256),
        'depth-two edge',
    )
    need(1024 * s == 6561 * r + 43, 'integer window successor')
    inside = source(inputs()['reset_179'])
    x = inside['anchors'][0]
    folded = (40 * x - 3) / 43
    need(valuation(x.denominator, 43) == 0, 'original missing-43 denominator')
    need(valuation(folded.denominator, 43) == 1, 'fold introduces 43 pole')
    outside = source([3, 0, 0])
    need(
        tuple(
            valuation(v, 43)
            for v in (
                outside['D'],
                outside['C'],
                (outside['C'] + outside['D']) // 258,
                outside['q'],
            )
        )
        == (2, 1, 0, 1),
        'outside-branch full valuations',
    )
    exponents = [1] * 4 + [2] * 6
    c = e = 0
    for a in exponents:
        c = 3 * c + 2**e
        e += a
    y = F(c, 2**e - 3 ** len(exponents))
    need(y == F(7789, 499), 'dense-word source')
    need(46 * y - 30 * ((3 * y + 1) / 2) == F(304, 499), 'form outside zero module')
    for k in range(5):
        start = 93 + 128 * k
        av, _ = trace(F(start), 7)
        bv, _ = trace(F(9 * start - 5), 7)
        need(av[-1] == bv[-1] == F(27 * start + 49, 128), 'local coalescence cylinder')
