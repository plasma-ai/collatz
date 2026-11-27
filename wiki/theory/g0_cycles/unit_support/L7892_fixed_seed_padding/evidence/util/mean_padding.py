"""Exact tests for maximal-mean descent and fixed-point padding.

No finite padding search is an existence or impossibility theorem for an
unknown source. The controls check literal equations, supports, conductors,
and the distinction between positive offset and unit-integral realization.
"""

from fractions import Fraction as Q
from math import gcd


def check(ok, data):
    if not ok:
        raise AssertionError(data)


def normalize(m, c, word):
    C = 0
    A = 0
    for a in word:
        C = m * C + 2**A
        A += a
    D = 2**A - m ** len(word)
    if not D:
        return None
    x = Q(c * C, D)
    xs = []
    for a in word:
        xs.append(x)
        x = Q(m * x + c, 2**a)
    check(x == xs[0], (m, c, word))
    return dict(
        D=D,
        C=C,
        states=xs,
        mean=Q(A, len(word)),
        integral=all(z.denominator == 1 and z > 0 and z.numerator % 2 for z in xs),
    )


def compositions(n, k):
    if k == 1:
        yield (n,)
        return
    for a in range(n + 1):
        for tail in compositions(n - a, k - 1):
            yield (a,) + tail


def pad_word(source, pad, counts):
    result = []
    for a, count in zip(source, counts):
        result.extend([a])
        result.extend(list(pad) * count)
    return result


def Cheb(j, x, sign):
    a, b = 0, 1
    for _ in range((j - 1) // 2):
        a, b = b, 2 * x * b - a
    return b + sign * a


def run():
    out = {}
    # Rational-control order is forced by its word, not sorted numerically.
    cases = [
        ('T1', 3, 1, (2,), (2,)),
        ('R47', 3, 1, (1, 1, 1, 4), (2,)),
        ('offset47', 3, 47, (1, 1, 1, 4), (2,)),
        ('M5', 3, -1, (1, 2), (1,)),
        ('M17', 3, -1, (1, 1, 1, 2, 1, 1, 4), (1,)),
        ('F13', 5, 1, (1, 1, 5), (1, 4)),
        ('F17', 5, 1, (1, 3, 3), (1, 4)),
    ]
    for label, m, c, word, pad in cases:
        base = normalize(m, c, word)
        seed = normalize(m, c, pad)
        tests = 0
        hits = []
        single = []
        defect_checks = 0
        for total in range(1, 9):
            for counts in compositions(total, len(word)):
                candidate = normalize(m, c, pad_word(word, pad, counts))
                tests += 1
                if candidate['integral']:
                    hits.append(
                        dict(
                            counts=counts,
                            states=candidate['states'],
                            mean=candidate['mean'],
                        )
                    )
                # Source/base balance certifies the weighted mean exactly.
                check(
                    candidate['mean']
                    == Q(sum(word) + total * sum(pad), len(word) + total * len(pad)),
                    label,
                )
                if m == 3 and c > 0:
                    # Aligned phase defects for distributed copies of exponent 2.
                    positions = []
                    cursor = 0
                    for count in counts:
                        positions.append(cursor)
                        cursor += 1 + count
                    phases = [candidate['states'][pos] for pos in positions]
                    defects = [u - v for u, v in zip(base['states'], phases)]
                    for i, (a, b) in enumerate(zip(word, counts)):
                        nxt = (i + 1) % len(word)
                        check(
                            2 ** (a + 2 * b) * defects[nxt] - 3 ** (b + 1) * defects[i]
                            == 2**a * (4**b - 3**b) * (base['states'][nxt] - c),
                            (label, counts, i),
                        )
                    if label != 'T1':
                        check(all(z > 0 for z in defects), (label, counts, defects))
                        check(all(z > 0 for z in candidate['states']), (label, counts))
                        check(
                            max(candidate['states']) < max(base['states']),
                            (label, counts),
                        )
                    else:
                        check(all(z == 0 for z in defects), (label, counts))
                    defect_checks += 1
        # Insertion of r copies of fixed point 1 (or 47) after a full source period.
        if m == 3 and c > 0:
            k, A = len(word), sum(word)
            D = base['D']
            n = base['states'][0]
            for r in range(1, 33):
                candidate = normalize(m, c, word + (2,) * r)
                Dr = 4**r * 2**A - 3 ** (k + r)
                check(
                    candidate['states'][0] == c + Q(3**r * D * (n - c), Dr), (label, r)
                )
                # For r=1, gcd(D_1,3D)=1, so an ordinary unit source requires D_1 | n-1.
                if r == 1:
                    check(gcd(Dr, 3 * D) == 1, (label, Dr, D))
                single.append(dict(r=r, D=Dr, x=candidate['states'][0]))
        out[label] = dict(
            base=base,
            seed=seed,
            tests=tests,
            hits=hits[:20],
            hit_count=len(hits),
            single=single,
            defect_checks=defect_checks,
        )

    # A true ordinary all-positive balanced multiset whose normalized mean is
    # large enough to force a small minimum but whose conductor never cancels.
    rows = (
        [(7, 1, 11)] * 3
        + [(11, 1, 17)] * 2
        + [(17, 2, 13)] * 3
        + [(65, 2, 49)] * 3
        + [(385, 2, 289), (833, 2, 625)]
    )
    lhs = rhs = 1
    for u, a, v in rows:
        check(3 * u + 1 == 2**a * v, (u, a, v))
        lhs *= u
        rhs *= v
    check(lhs == rhs, 'prime balance')
    normalized = normalize(3, 1, tuple(a for u, a, v in rows))
    check(normalized['mean'] == Q(21, 13) and not normalized['integral'], normalized)
    check(52**13 < 2**21 * 17**13, 'minimum bound <=15')
    out['balanced13'] = dict(rows=rows, normalization=normalized)
    # A sparse-padding restriction uses only explicit first descent through 15.
    small_paths = {}
    for n in range(1, 16, 2):
        x = n
        path = [x]
        for _ in range(100):
            if x == 1:
                break
            x = 3 * x + 1
            while x % 2 == 0:
                x //= 2
            path.append(x)
        check(x == 1, ('small convergence', n, path))
        small_paths[n] = path
    check(13 * 52**13 < 17 * 51**13, '13B<k exact inequality')
    out['sparse_padding'] = dict(
        paths=small_paths, inequality=[13 * 52**13, 17 * 51**13]
    )
    # A positive ordinary offset example demonstrates that the construction
    # really can descend when the unit lattice condition is replaced. Its
    # fixed-point seed acquires prime 47, absent from the source states.
    c = 47 * 269
    planted_base = normalize(3, c, (1, 1, 1, 4))
    planted_pad = normalize(3, c, (1, 1, 1, 4, 2))
    check(
        planted_base['integral'] and planted_pad['integral'], 'planted offset padding'
    )
    check(
        max(planted_pad['states']) < max(planted_base['states']),
        'planted strict descent',
    )
    check(
        all(z.numerator % 47 for z in planted_base['states']), 'seed has new prime 47'
    )
    out['planted_offset'] = dict(
        c=c, source=planted_base, descendant=planted_pad, seed=c, new_seed_prime=47
    )
    # Two distinct cuts: an exact cofactor formula exposes the remaining
    # residue-selection problem without a coefficient-box search.
    two_cut = []
    for c0 in (1, 47, 47 * 269):
        word0 = (1, 1, 1, 4)
        for shift in range(4):
            word = word0[shift:] + word0[:shift]
            source0 = normalize(3, c0, word)
            k, A = len(word), sum(word)
            D2 = 16 * 2**A - 9 * 3**k
            for ell in range(1, k):
                E = sum(word[:ell])
                n0 = source0['states'][0]
                ne = source0['states'][ell]
                numerator = 4 * 2**A * (n0 - c0) + 3 ** (k - ell + 1) * 2**E * (ne - c0)
                candidate = normalize(3, c0, word[:ell] + (2,) + word[ell:] + (2,))
                check(
                    n0 - candidate['states'][0] == numerator / D2,
                    ('two-cut formula', c0, shift, ell),
                )
                two_cut.append(
                    dict(
                        c=c0,
                        shift=shift,
                        ell=ell,
                        numerator=numerator,
                        D=D2,
                        integral=candidate['integral'],
                    )
                )
    out['two_cut'] = two_cut

    # A primitive loss prime can occur on both sides even with the retained
    # g-adic index law and its necessary congruence. It is not a full junction.
    g, s, r, j, J, ap, p = 7, 3, 1, 65, 77, 4, 131
    W = Cheb(j, 6 * g**s + 1, 1)
    Z = Cheb(J, 2 ** (ap + 1) * g**r - 1, -1)
    check(W % p == 0 and Z % p == 0, 'common lost prime')
    firstW = next(i for i in range(1, j + 1, 2) if Cheb(i, 6 * g**s + 1, 1) % p == 0)
    firstZ = next(
        i for i in range(1, J + 1, 2) if Cheb(i, 2 ** (ap + 1) * g**r - 1, -1) % p == 0
    )
    check((firstW, firstZ) == (65, 11), (firstW, firstZ))
    check(j % g and J % g == 0 and J % (g * g), 'retained index valuations')
    check(((-1) ** ((J - 1) // 2) * J - j * g) % g == 0, 'necessary congruence')
    check(Z != g * W, 'not equality')
    check(3 * 343 + 1 == 2 * 515 and 3 * 37 + 1 == 16 * 7, 'base literal equations')
    nout = g**s * W * W
    nin = g**r * Z * Z
    check(
        3 * nout + 1 == 2 * 515 * Cheb(j, 6 * g**s + 1, -1) ** 2,
        'outgoing lifted equation',
    )
    previous = 37 * Cheb(J, 223, 1) ** 2
    check(3 * previous + 1 == 16 * nin, 'incoming lifted equation')
    out['overlap'] = dict(
        g=g,
        s=s,
        r=r,
        j=j,
        J=J,
        a=ap,
        p=p,
        firstW=firstW,
        firstZ=firstZ,
        W=W,
        Z=Z,
        n_out=nout,
        n_in=nin,
        previous=previous,
    )
    # Both bases in the overlap are full fundamental positive rows. Exact
    # minimal Pell solutions are tiny enough to check directly here.
    from math import isqrt

    for t in (3 * 343, 3 * 37):
        rem = t * (t + 1)
        D = 1
        p0 = 2
        while p0 * p0 <= rem:
            e = 0
            while rem % p0 == 0:
                e += 1
                rem //= p0
            if e % 2:
                D *= p0
            p0 += 1
        if rem > 1:
            D *= rem
        first = next(
            x
            for x in range(2, 2 * t + 2)
            if (x * x - 1) % D == 0 and isqrt((x * x - 1) // D) ** 2 == (x * x - 1) // D
        )
        check(first == 2 * t + 1, ('fundamental overlap base', t, D, first))
    return out
