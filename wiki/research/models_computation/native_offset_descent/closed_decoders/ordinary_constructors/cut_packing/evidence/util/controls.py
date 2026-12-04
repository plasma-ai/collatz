"""Exact author certificate; domain and proof bridge are on the owning pages."""

from .checks import require
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json, random, sys
from .phase import profile, J

P = (1, 2, 1, 2, 2)
Q = (1, 2, 1, 2, 1, 2, 2)
A = P + P + Q
B = P + Q
TARGET = (1, 4, 2, 1, 2, 1, 4, 1, 1, 1, 1, 1, 2, 1, 1, 2, 1)


def affine(w):
    a, b = (F(1), F(0))
    lines = []
    for e in w:
        a, b = (3 * a, 3 * b + 1)
        lines.append((a, b))
        a, b = (a / 2**e, b / 2**e)
    return (a, b, lines)


def native_cycle(w):
    a, b, _ = affine(w)
    x = b / (1 - a)
    start = x
    xs = []
    for e in w:
        require(
            x > 0 and x.numerator % 2 and x.denominator % 2,
            'controls: x > 0 and x.numerator % 2 and x.denominator % 2',
        )
        xs.append(x)
        prod = 3 * x + 1
        require(
            (prod.numerator & -prod.numerator).bit_length() - 1 == e,
            'controls: (prod.numerator & -prod.numerator).bit_length() - 1 == e',
        )
        x = prod / 2**e
    require(x == start, 'controls: x == start')
    return xs


def check():
    aa, ab, alines = affine(A)
    ta, tb, tlines = affine(TARGET)
    require(
        ta == aa and sum(TARGET) == 27 and (len(TARGET) == 17),
        'controls: ta == aa and sum(TARGET) == 27 and (len(TARGET) == 17)',
    )
    require(tb - 120 * ta == ab - 98, 'controls: tb - 120 * ta == ab - 98')
    xmax = F(5448257644411)
    peak = (F(16, 3), F(-4, 3))
    for w in (P, Q):
        a, b, ls = affine(w)
        pa, pb = (F(16, 3) * a, F(16, 3) * b - F(4, 3))
        require((pa, pb) in ls, 'controls: (pa, pb) in ls')
        require(
            all((pa >= u and (pa - u) * F(319, 13) + pb - v >= 0 for u, v in ls)),
            'controls: all((pa >= u and (pa - u) * F(319, 13) + pb - v >= 0 for u, v in ls))',
        )
    for u, v in tlines:
        v -= 120 * u
        require(
            u <= peak[0] and (peak[0] - u) * xmax + peak[1] - v > 0,
            'controls: u <= peak[0] and (peak[0] - u) * xmax + peak[1] - v > 0',
        )
    ns = len(A)
    E = sum(A)
    Nsrc = ab * 2**E
    require(Nsrc.denominator == 1, 'controls: Nsrc.denominator == 1')
    mod = 2 ** (E + 1)
    r = (2**E - int(Nsrc)) * pow(3**ns, -1, mod) % mod
    qres = 3767 * pow(2048, -1, 3**7) % 3**7
    rr = r + mod * ((qres - r) * pow(mod, -1, 3**7) % 3**7)
    fullmod = mod * 3**7
    x = rr + fullmod * ((int(xmax) - rr + fullmod - 1) // fullmod)
    y = x - 120
    xend = x
    yend = y
    xp = []
    yp = []
    for e in A:
        pr = 3 * xend + 1
        xp.append(pr)
        require(
            (pr & -pr).bit_length() - 1 == e,
            'controls: (pr & -pr).bit_length() - 1 == e',
        )
        xend = pr // 2**e
    for e in TARGET:
        pr = 3 * yend + 1
        yp.append(pr)
        require(
            (pr & -pr).bit_length() - 1 == e,
            'controls: (pr & -pr).bit_length() - 1 == e',
        )
        yend = pr // 2**e
    require(yend == xend - 98, 'controls: yend == xend - 98')
    incoming = (2048 * x - 3767) // 2187
    require(
        2187 * incoming + 3767 == 2048 * x,
        'controls: 2187 * incoming + 3767 == 2048 * x',
    )
    for e in Q:
        pr = 3 * incoming + 1
        xp.append(pr)
        require(
            (pr & -pr).bit_length() - 1 == e,
            'controls: (pr & -pr).bit_length() - 1 == e',
        )
        incoming = pr // 2**e
    require(incoming == x, 'controls: incoming == x')
    require(max(xp) == (16 * x - 4) / 3, 'controls: max(xp) == (16 * x - 4) / 3')
    require(max(yp) < max(xp), 'controls: max(yp) < max(xp)')
    w = A + B + B
    xs = native_cycle(w)
    cuts = [xs[0], xs[len(A)], xs[len(A) + len(B)]]
    zs = [(13 * c - 319) / 93312 for c in cuts]
    require(
        min(zs) > 0 and max(zs) < 3 * min(zs),
        'controls: min(zs) > 0 and max(zs) < 3 * min(zs)',
    )
    require(
        any((z.denominator != 1 for z in zs)),
        'controls: any((z.denominator != 1 for z in zs))',
    )
    d = 2 ** sum(w) - 3 ** len(w)
    ys = [d * x for x in xs]
    require(
        all((y.denominator == 1 and y.numerator % 2 for y in ys)),
        'controls: all((y.denominator == 1 and y.numerator % 2 for y in ys))',
    )
    zscaled = [d * z for z in zs]
    require(
        all((z.denominator == 1 for z in zscaled)),
        'controls: all((z.denominator == 1 for z in zscaled))',
    )
    K = max((int(z) for z in zscaled)).bit_length()
    leaf = [1]
    for k in range(1, K + 1):
        leaf.append(leaf[max(0, k - 19)] + leaf[max(0, k - 27)])
    require(len(zscaled) <= leaf[K], 'controls: len(zscaled) <= leaf[K]')
    rng = random.Random(12)
    cases = 0
    worst = F(0)
    for _ in range(100):
        n = rng.randrange(7, 101)
        E = rng.randrange(n + 1, 2 * n)
        if gcd(n, E) != 1:
            continue
        cs = (0, *sorted(rng.sample(range(1, E), n - 1)), E)
        word = [cs[j + 1] - cs[j] for j in range(n)]
        f = profile(word)
        jump = J(word)
        inv = pow(E, -1, n)
        for r in range(n):
            t = r * inv % n
            u = (r + 1) * inv % n
            hd = sum((word[(t + i) % n] != word[(u + i) % n] for i in range(n)))
            require(hd <= 2 * jump, 'controls: hd <= 2 * jump')
            worst = max(worst, F(hd, 2 * jump))
            cases += 1
    require(
        F(3**17, 2**40) / F(3**17, 2**27) == F(1, 2**13),
        'controls: F(3 ** 17, 2 ** 40) / F(3 ** 17, 2 ** 27) == F(1, 2 ** 13)',
    )
    finite = []
    for start, ww, expected in (
        (
            335,
            (1, 1, 1, 3, 2, 1, 1, 1),
            [335, 503, 755, 1133, 425, 319, 479, 719, 1079],
        ),
        (
            169,
            (2, 1, 1, 1, 1, 1, 1, 2),
            [169, 127, 191, 287, 431, 647, 971, 1457, 1093],
        ),
    ):
        val = start
        seq = [val]
        for e in ww:
            prod = 3 * val + 1
            require(
                (prod & -prod).bit_length() - 1 == e,
                'controls: (prod & -prod).bit_length() - 1 == e',
            )
            val = prod // 2**e
            seq.append(val)
        require(seq == expected, 'controls: seq == expected')
        finite.append(max((3 * v + 1 for v in seq[:-1])))
    require(finite == [3400, 4372], 'controls: finite == [3400, 4372]')
    kap = F(777397, 294912)
    require(
        (13 * xmax - 319) / (13 * xmax / kap - 319) < 3,
        'controls: (13 * xmax - 319) / (13 * xmax / kap - 319) < 3',
    )
    out = dict(
        macro=dict(
            source_input=x,
            target_input=y,
            source_endpoint=xend,
            target_endpoint=yend,
            target_word=list(TARGET),
            actual_target_max=max(yp),
            original_global_peak_bound=str((16 * F(x) - 4) / 3),
        ),
        rational_flat_control=dict(
            type=[len(w), sum(w)],
            conductor=d,
            cuts=list(map(str, cuts)),
            z_cuts=list(map(str, zs)),
            normalized_spread=str(max(zs) / min(zs)),
        ),
        scaled_control=dict(offset=d, normalized_cuts=list(map(str, zscaled))),
        phase_adjacent_checks=cases,
        phase_worst_ratio=str(worst),
        finite_335_to_169_maxima=finite,
    )
    print(json.dumps(out, indent=2))
