"""Complete one- and two-even-block enumeration in the proved finite box."""

from fractions import Fraction as F
from itertools import combinations

from .common import affine, crt, early_bound, follow, price_parameters, require, valuation


def calibration():
    g, kappa, emax = 8, F(4, 5), 4
    require(2**emax <= kappa * F(3, 2)**g < 2 ** (emax + 1),
            'small even budget')
    words = admissible = 0
    for r in range(1, 13):
        for k in range(r + 1, r + g + 1):
            for e in range(1, emax + 1):
                if 2**e * F(2, 3)**(k - r) > kappa:
                    continue
                length = k + e
                for positions in combinations(range(length), e):
                    pos = set(positions)
                    word = ''.join('E' if j in pos else 'O' for j in range(length))
                    a, c, d = affine(word)
                    words += 1
                    if (d + c) % 3**r:
                        continue
                    modulus = 3**(k - r)
                    ur = ((d + c) // 3**r) * pow(d, -1, modulus) % modulus
                    if ur % 3 == 0:
                        continue
                    admissible += 1
                    tail = len(word) - len(word.rstrip('O'))
                    i = r - tail
                    prefix = word[:length - tail] if tail else word
                    require(0 <= i <= min(r, early_bound(e)), 'early clock calibration')
                    require(prefix.endswith('E') and len(prefix) <= i + g + e,
                            'prefix form calibration')
                    u = crt(1, 2, ur, modulus) + 2 * modulus
                    h = (d * 3**r * u - d - c) // a
                    require(follow(h, word) == 3**r * u - 1, 'native full calibration')
                    require(follow(h, prefix) == 3**i * 2**(r - i) * u - 1,
                            'native early calibration')
    require((words, admissible) == (84830, 3924), 'complete small calibration totals')


def one_block():
    g, ys, kappa, eta, w0, emax = price_parameters()
    count, best = 0, None
    for e in range(1, emax + 1):
        for i in range(valuation(2**e - 1) + 1):
            q = 2**e * 3**i * (ys - 5) + (1 - 2**e) * 2**i
            a = min(valuation(q), g + i)
            alpha = 2**e * F(2, 3)**(a - i)
            require(alpha > kappa and (alpha - kappa) * w0 - 2**e - eta > 0,
                    'one-block whole-value exclusion')
            count += 1
            best = alpha if best is None else min(best, alpha)
    require((count, best) == (297, F(2)), 'complete one-block totals')


def two_blocks():
    """No anchor pruning: all i,e,f and every guard-valid b in the full box."""
    g, ys, kappa, eta, w0, emax = price_parameters()
    jmax = early_bound(emax)
    p2 = [2**j for j in range(g + jmax + emax + 4)]
    p3 = [3**j for j in range(g + jmax + emax + 4)]
    count, best = 0, None
    for i in range(jmax + 1):
        base = p3[i] * (ys - 5)
        for f in range(1, emax):
            q1 = p2[f] * base + (1 - p2[f]) * p2[i]
            bmax = min(valuation(q1), g + i)
            for b in range(1, bmax + 1):
                z1 = p2[b] * (q1 // p3[b]) - p2[i]
                for e in range(1, emax - f + 1):
                    count += 1
                    a = min(valuation(p2[e] * z1 + p2[i]), g + i - b)
                    d = a + b - i
                    # a>=1 is the normalized word class. d>0 is necessary
                    # for any paying head by the full-carry theorem.
                    if a < 1 or d <= 0:
                        continue
                    alpha = F(p2[e + f + d], p3[d])
                    require(alpha > kappa, 'two-block slope exclusion')
                    require((alpha - kappa) * w0 - p2[e + f] - eta > 0,
                            'two-block whole-value exclusion')
                    row = (i, a, e, b, f, alpha)
                    if best is None or alpha < best[-1]:
                        best = row
    require(count == 4832899, 'complete two-block box count')
    require(best == (1, 4, 1, 3, 4, F(2048, 729)), 'minimum two-block slope')


def pruned_two_blocks():
    """Use the proved signed-anchor pruning, then compare with the full box."""
    g, ys, kappa, eta, w0, emax = price_parameters()
    counts = [0, 0]
    best = None

    def examine(i, b, f, e, q1):
        nonlocal best
        counts[1] += 1
        require(q1 % 3**b == 0, 'pruned inverse block divides')
        z1 = 2**b * (q1 // 3**b) - 2**i
        a = min(valuation(2**e * z1 + 2**i), g + i - b)
        if a < 1:
            return
        alpha = 2**(e + f) * F(2, 3)**(a + b - i)
        require(alpha > kappa and (alpha - kappa) * w0 - 2**(e + f) - eta > 0,
                'pruned whole-value exclusion')
        row = (i, a, e, b, f, alpha)
        if best is None or alpha < best[-1]:
            best = row

    for f in range(1, emax):
        kf = valuation(2**f - 1)
        for i in range(kf + 1):
            q1 = 2**f * 3**i * (ys - 5) + (1 - 2**f) * 2**i
            for b in range(1, min(valuation(q1), g + i) + 1):
                counts[0] += 1
                for e in range(1, emax - f + 1):
                    examine(i, b, f, e, q1)
        for b in range(1, kf + 1):
            anchor = 2**b * ((1 - 2**f) // 3**b) - 1
            for e in range(1, emax - f + 1):
                imax = b + valuation(2**e * anchor + 1)
                for i in range(kf + 1, imax + 1):
                    q1 = 2**f * 3**i * (ys - 5) + (1 - 2**f) * 2**i
                    examine(i, b, f, e, q1)
    require(counts == [247, 23787], 'pruned block counts')
    require(best == (1, 4, 1, 3, 4, F(2048, 729)), 'pruned and full minima agree')
