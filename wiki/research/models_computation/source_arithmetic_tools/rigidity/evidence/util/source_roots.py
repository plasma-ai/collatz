"""Exact source-root, derivative, and same-word-lift tests."""

from .checks import require
import json
import math
from fractions import Fraction as F
from pathlib import Path
from . import hankel_span as hs
from flint import fmpz_mat

OUT = Path(__file__).resolve().parent


def v2(x):
    if not x:
        return None
    return v2i(x.numerator) - v2i(x.denominator)


def v2i(x):
    x = abs(x)
    return (x & -x).bit_length() - 1


def jets():
    p, q, L, T = (3, 2, 3, 12)
    gamma = [27, 24, -25, 4, 45, -74, 15, -14, 8, 0, 0, 0, 0]
    u, c = hs.orbit(1, p, q, T + L + 1)
    w = [F(x + 1) for x in u]
    s = [1 - x for x in c]
    lam = F(p, q)
    lp = [lam**i for i in range(T + L + 2)]
    b = [w[i] - 2 * lp[i] for i in range(len(w))]
    dot = lambda a, b: sum((x * y for x, y in zip(a, b)))
    t = dot(gamma, s)
    cc = dot(gamma, [w[i] * s[i] for i in range(T + 1)])
    leading = (p + q) * sum((gamma[i] * lp[i] ** 2 for i in range(T + 1)))
    linear = 2 * sum(
        (gamma[i] * lp[i] * ((p + q) * b[i] - p * s[i]) for i in range(T + 1))
    )
    constant = sum(
        (
            gamma[i] * ((p + q) * b[i] ** 2 - 2 * p * b[i] * s[i] + (p - q) * s[i])
            for i in range(T + 1)
        )
    )
    require(
        (leading, linear, constant) == (0, F(-45, 8), F(45, 4)),
        '(leading, linear, constant) == (0, F(-45, 8), F(45, 4))',
    )
    require(linear * 2 + constant == 0, 'linear * 2 + constant == 0')
    moment_diffs = []
    symbolic_diffs = []
    for j in range(1, L):
        dd = dot(gamma, [s[i + j] - s[i] for i in range(T + 1)])
        mixed = dot(gamma, [w[i + j] * s[i + j] - w[i] * s[i] for i in range(T + 1)])
        sym = dot(gamma, [lp[i + j] * s[i + j] - lp[i] * s[i] for i in range(T + 1)])
        require(dd == mixed == 0, 'dd == mixed == 0')
        moment_diffs.append(str(mixed))
        symbolic_diffs.append(str(sym))
    D = math.lcm(linear.denominator, constant.denominator)
    ai, bi = (int(D * linear), int(D * constant))
    g = math.gcd(abs(ai), abs(bi))
    aa, bb = (ai // g, bi // g)
    require((D, g, aa, bb) == (8, 45, -1, 2), '(D, g, aa, bb) == (8, 45, -1, 2)')
    K = 2 * L + v2i(D) - v2i(g)
    require(
        K == 9 and aa * 2 + bb == 0 and (aa % 2 != 0),
        'K == 9 and aa * 2 + bb == 0 and (aa % 2 != 0)',
    )
    N = T + L + 1
    lift = q**N
    u2, c2 = hs.orbit(1 + lift, p, q, N)
    require(c2 == c[:N], 'c2 == c[:N]')
    w2 = [F(x + 1) for x in u2]
    lifted_mixed = []
    for j in range(1, L):
        value = dot(gamma, [w2[i + j] * s[i + j] - w2[i] * s[i] for i in range(T + 1)])
        predicted = lift * F(symbolic_diffs[j - 1])
        require(value == predicted, 'value == predicted')
        lifted_mixed.append(str(value))
    require(aa * (2 + lift) + bb == -lift, 'aa * (2 + lift) + bb == -lift')
    return {
        'gamma': gamma,
        'source': 2,
        'polynomial': [str(linear), str(constant)],
        'D': D,
        'content': g,
        'primitive_pair': [aa, bb],
        'precision_at_source': K,
        'derivative_v2': v2(F(aa)),
        'symbolic_mixed_differences': symbolic_diffs,
        'word_length': N,
        'lift': lift,
        'same_word': True,
        'lifted_mixed_differences': lifted_mixed,
        'primitive_lift_value': -lift,
    }


def primitive_source_forms():
    out = []
    for p, q in [(9, 8), (243, 128), (2187, 2048)]:
        for L in [8, 16]:
            D = 3 * L
            u, c = hs.orbit(1, p, q, D + L)
            basis = hs.kernel_basis(c, L, D, 1, 1)
            a = min(basis, key=lambda a: sum((abs(x) for x in a)))
            from .hankel_checks import peel

            a, _ = peel(a, p, q)
            require(
                all(
                    (
                        sum((a[i] * c[i + j] for i in range(len(a)))) == 0
                        for j in range(L)
                    )
                ),
                'all((sum((a[i] * c[i + j] for i in range(len(a)))) == 0 for j in range(L)))',
            )
            lam = F(p, q)
            v = [F(0)]
            for cc in c:
                v.append(lam * v[-1] + F(cc, q))
            aa = sum((a[i] * p**i * q ** (D - i) for i in range(len(a))))
            bb = q**D * sum((a[i] * v[i] for i in range(len(a))))
            require(bb.denominator == 1, 'bb.denominator == 1')
            bb = int(bb)
            require(aa != 0 and aa + bb == 0, 'aa != 0 and aa + bb == 0')
            g = math.gcd(abs(aa), abs(bb))
            prim = (aa // g, bb // g)
            require(prim in [(1, -1), (-1, 1)], 'prim in [(1, -1), (-1, 1)]')
            out.append(
                {
                    'p': p,
                    'q': q,
                    'L': L,
                    'primitive': prim,
                    'content_bits': g.bit_length(),
                }
            )
    return out


def arithmetic_chains():
    out = []
    for p, q in [(9, 8), (243, 128), (2187, 2048)]:
        for source in [F(1, 2), F(3, 8), F(-1, 4), F(1, 5), F(7, 15)]:
            z = source
            vals = [str(z)]
            den2 = [v2i(z.denominator)]
            for j in range(12):
                cc = j % 2
                z = (p * z + cc) / q
                vals.append(str(z))
                den2.append(v2i(z.denominator))
            if source.denominator % 2 == 0:
                require(
                    den2 == [v2i(source.denominator) + j * v2i(q) for j in range(13)],
                    'den2 == [v2i(source.denominator) + j * v2i(q) for j in range(13)]',
                )
            out.append(
                {
                    'p': p,
                    'q': q,
                    'source': str(source),
                    'denominator_v2': den2,
                    'scope': 'formal rational arithmetic only',
                }
            )
    return out


def denominator_thresholds():
    out = []
    for p, q, c0 in [(9, 8, 0), (243, 128, 106), (2187, 2048, 0)]:
        M = c0 + 1
        require(q**4 > p**3 and q**8 > p**7, 'q ** 4 > p ** 3 and q ** 8 > p ** 7')
        eta = F(1) + F(M, p - q)
        cases = []
        for L in [8, 16, 32, 64, 128]:
            B = 8 * (M + 1) * L**2
            nonroot = M * B < q**L
            denominator = 2 * q ** (4 * L) > B * p ** (3 * L)
            paid = eta * B * p ** (7 * L) < q ** (8 * L)
            cases.append(
                {
                    'L': L,
                    'B': B,
                    'nonroot_threshold': nonroot,
                    'denominator_threshold': denominator,
                    'all_4L_shifts_paid_for_u0_1': paid,
                }
            )
        fixed = []
        for c in [c0, c0 + 1]:
            s = -F(c, p - q)
            require(
                (p * s + c) / q == s and s.denominator % 2 == 1,
                '(p * s + c) / q == s and s.denominator % 2 == 1',
            )
            fixed.append(str(s))
        out.append(
            {
                'p': p,
                'q': q,
                'c0': c0,
                'q4_gt_p3': True,
                'q8_gt_p7': True,
                'thresholds': cases,
                'signed_fixed_sources': fixed,
            }
        )
    return out


def symbolic_jet_root():
    """Keep the full coefficient denominator and content under a valid lift."""
    p, q, L, T = (3, 2, 3, 12)
    N = T + L
    u, c = hs.orbit(1, p, q, N)
    w = [F(x + 1) for x in u]
    s = [1 - x for x in c]
    lam = F(p, q)
    pp = [lam**i for i in range(N + 1)]
    bb = [w[i] - 2 * pp[i] for i in range(N + 1)]
    raw = []
    for j in range(1, L):
        raw.append([F(s[i + j] - s[i]) for i in range(T + 1)])
        raw.append([pp[i + j] * s[i + j] - pp[i] * s[i] for i in range(T + 1)])
        raw.append([bb[i + j] * s[i + j] - bb[i] * s[i] for i in range(T + 1)])
    raw.append([pp[i] ** 2 for i in range(T + 1)])
    raw.append(
        [
            (p + q) * w[i] ** 2 - 2 * p * w[i] * s[i] + (p - q) * s[i]
            for i in range(T + 1)
        ]
    )
    mat = []
    for row in raw:
        dd = math.lcm(*(v.denominator for v in row))
        ii = [int(dd * v) for v in row]
        gg = math.gcd(*ii)
        mat.append([v // gg for v in ii] if gg else ii)
    nn, dim = fmpz_mat(mat).nullspace()
    candidates = []
    for k in range(dim):
        gam = [int(nn[i, k]) for i in range(T + 1)]
        gg = math.gcd(*gam)
        gam = [v // gg for v in gam]
        a = 2 * sum(
            (gam[i] * pp[i] * ((p + q) * bb[i] - p * s[i]) for i in range(T + 1))
        )
        b = sum(
            (
                gam[i] * ((p + q) * bb[i] ** 2 - 2 * p * bb[i] * s[i] + (p - q) * s[i])
                for i in range(T + 1)
            )
        )
        require(2 * a + b == 0, '2 * a + b == 0')
        if not a:
            continue
        D = math.lcm(a.denominator, b.denominator)
        ai, bi = (int(D * a), int(D * b))
        g = math.gcd(abs(ai), abs(bi))
        primitive = [ai // g, bi // g]
        require(primitive in [[1, -2], [-1, 2]], 'primitive in [[1, -2], [-1, 2]]')
        K = 2 * L + v2i(D) - v2i(g)
        require(K <= N, 'K <= N')
        h = q**N
        u2, c2 = hs.orbit(1 + h, p, q, N)
        require(c2 == c, 'c2 == c')
        w2 = [F(x + 1) for x in u2]
        for j in range(1, L):
            require(
                sum(
                    (
                        gam[i] * (w2[i + j] * s[i + j] - w2[i] * s[i])
                        for i in range(T + 1)
                    )
                )
                == 0,
                'sum((gam[i] * (w2[i + j] * s[i + j] - w2[i] * s[i]) for i in range(T + 1))) == 0',
            )
        Nv = sum(
            (
                gam[i] * ((p + q) * w2[i] ** 2 - 2 * p * w2[i] * s[i] + (p - q) * s[i])
                for i in range(T + 1)
            )
        )
        require(
            Nv == a * (2 + h) + b
            and Nv.denominator == 1
            and (Nv.numerator % q ** (2 * L) == 0),
            'Nv == a * (2 + h) + b and Nv.denominator == 1 and (Nv.numerator % q ** (2 * L) == 0)',
        )
        require(
            int(D * Nv // g) == primitive[0] * h, 'int(D * Nv // g) == primitive[0] * h'
        )
        candidates.append(
            {
                'gamma': gam,
                'linear': str(a),
                'constant': str(b),
                'D': D,
                'content': g,
                'primitive': primitive,
                'primitive_precision': K,
                'lift_precision': N,
                'derivative_remaining_precision': K - N,
            }
        )
    require(candidates, 'candidates')
    return {
        'L': L,
        'T': T,
        'word_length': N,
        'dimension': dim,
        'nonconstant_rows': candidates,
    }
