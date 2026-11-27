"""Two-level window averaging: exact literal construction and native controls."""

from math import gcd, lcm
from pathlib import Path

from . import literal as C
from . import potentials as P

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def mix(w, h, z, m=3, offset=1):
    n = len(w)
    E = [sum(w[(i + j) % n] for j in range(h)) for i in range(n)]
    levels = sorted(set(E))
    C.need(len(levels) == 2, 'two window levels')
    u, top = levels
    d = top - u
    C.need(1 <= z < d, 'strict interior exponent')
    c0 = C.F((1 << d) - (1 << z), (1 << d) - 1)
    ch = C.F((1 << z) - 1, (1 << u) * ((1 << d) - 1))
    r = tuple(z if e == top else 0 for e in E)
    t = P.word(w, r)
    C.need(min(t) > 0, 'positive literal exponent after averaging')
    xs = C.cycle(w, m, offset)
    ys = C.cycle(t, m, offset)
    for i in range(n):
        v = c0 + ch * (1 << E[i])
        C.need(v == 1 << r[i], 'power-of-two mixture vector')
        C.need(
            ys[i] == (c0 * xs[i] + ch * (1 << E[i]) * xs[(i + h) % n]) / v,
            'actual two-source phase mixture',
        )
    C.need(min(ys) > min(xs) and max(ys) < max(xs), 'strict primitive positive mixing')
    den = lcm(c0.denominator, ch.denominator)
    rec = P.record(w, r, m, offset)
    if gcd(den, C.det(w, m)) == 1:
        C.need(rec['full_G'], 'whole source conductor from coprime coefficients')
    return dict(
        window=h,
        levels=levels,
        interior=z,
        coefficients=[str(c0), str(ch)],
        coefficient_denominator=den,
        intersection=gcd(den, C.det(w, m)),
        record=rec,
    )


def main():
    words = tests = 0
    for n in range(2, 7):
        for a in range(n + 1, 2 * n + 1):
            if (1 << a) <= 3**n:
                continue
            for w in C.compositions(n, a):
                if C.period(w) != n or min(w[i:] + w[:i] for i in range(n)) != w:
                    continue
                words += 1
                for h in range(1, n):
                    E = {sum(w[(i + j) % n] for j in range(h)) for i in range(n)}
                    if len(E) != 2:
                        continue
                    d = max(E) - min(E)
                    for z in range(1, d):
                        mix(w, h, z)
                        tests += 1
    cases = [
        mix((1, 1, 3), 1, 1),
        mix((1, 3, 3), 1, 1, 5),
        mix((1, 1, 5), 1, 2, 5),
        mix((1,) * 9 + (4, 4, 4), 1, 1),
    ]
    out = dict(
        primitive_canonical_sources=words, exact_constructions=tests, cases=cases
    )
    print('window tests', words, tests, flush=True)
    for case in cases:
        rec = case['record']
        print(
            'window example',
            rec['source'],
            'q',
            rec['source_conductor'],
            '->',
            rec['target_conductor'],
            'denominator intersection',
            case['intersection'],
            flush=True,
        )

    return out
