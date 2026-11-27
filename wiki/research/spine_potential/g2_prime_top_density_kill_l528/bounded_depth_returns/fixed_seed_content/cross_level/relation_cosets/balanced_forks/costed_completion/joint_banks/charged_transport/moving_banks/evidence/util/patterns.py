"""Positive globally-pd completions and formal versus numerical content in a repeated pattern."""

from math import gcd, lcm
from sympy import symbols, Poly, factor, resultant
import arithmetic as mb
import kernels as pk


def word_prefix(word):
    rows = [(1, 0, 0)]
    for t, bit in enumerate(word):
        a, E, O = rows[-1]
        rows.append((3 * a, 3 * E, O + 1) if bit else (a, E + 2**t, O))
    return rows


def ternary_log(v, e):
    mod = 3
    period = 2
    K = 0 if v % 3 == 1 else 1
    for _ in range(1, e):
        mod *= 3
        K = next(
            (K + t * period for t in range(3) if pow(2, K + t * period, mod) == v % mod)
        )
        period *= 3
    pk.check(pow(2, K, mod) == v % mod, 'exact power witness')
    return (K, period)


def positive_completions():
    out = []
    for m in (1, 2):
        word = ([1] * 4 + [0] * 2) * m + [1] * 4
        T = len(word)
        pref = word_prefix(word)
        a, E, O = pref[-1]
        K, period = ternary_log((E * pow(2, -T, a) - 1) % a, O)
        while K < 3:
            K += period
        z = (2**T * (2**K + 1) - E) // a
        H = mb.history(z, T + 1)
        pk.check(
            [int(H[t][0] % 2 == 0) for t in range(T)] == word,
            'actual positive itinerary',
        )
        pk.check(H[T][0] == 2**K + 1, 'terminal zero tail')
        depths = [mb.v2(y) for y, *_ in H[: T + 1]]
        pk.check(max(depths) == 4, 'global depth bound up to terminal')
        anchors = list(range(0, 6 * m + 1, 6))
        for s in anchors:
            pk.check(depths[s] == 4, 'depth four anchor')
            pk.check(
                all((3 * depths[t] - 2 * (t - s) <= 12 for t in range(s, T + 1))),
                'pd prefix',
            )
        X = mb.exits(z, H)[: m + 1]
        pk.check(
            [e['u'] - e['T'] for e in X] == [2] * m + [K], 'actual following zero runs'
        )
        out.append(
            dict(
                m=m,
                T=T,
                a=a,
                E=E,
                K=K,
                period=period,
                seed_bits=z.bit_length(),
                seed_expression=f'(2^{T}*(2^{K}+1)-{E})/{a}',
                anchors=anchors,
                exit_times=[e['T'] for e in X],
                zero_lengths=[e['u'] - e['T'] for e in X],
            )
        )
    return out


def formal_double():
    Z = symbols('Z')
    word = ([1] * 4 + [0] * 2) * 4
    pref = word_prefix(word)
    times = [4, 10, 16]
    bank = []
    for T in times:
        a, E, O = pref[T]
        b = E - 2**T
        n = a * Z + b
        y = (a * Z + E) / 2**T
        bank.append(dict(T=T, a=a, b=b, n=n, y=y))
    W = lambda i, j: bank[i]['a'] * bank[j]['b'] - bank[j]['a'] * bank[i]['b']
    nn = [e['n'] for e in bank]
    w = [nn[1] * nn[2] * W(1, 2), -nn[0] * nn[2] * W(0, 2), nn[0] * nn[1] * W(0, 1)]
    P = W(0, 1) * W(0, 2) * W(1, 2)
    R = []
    for j in range(3):
        F = [0, 0]
        for wi, e in zip(w, bank):
            c1 = -e['n'] - e['b'] * e['y']
            c0 = e['n'] + e['b'] - c1
            T = e['T']
            for kk in range(2):
                F[kk] += wi * (c0 * pref[T + j][kk] + c1 * pref[T + j + 1][kk])
        R.append([factor(x) for x in F])
    pk.check(
        R[0] == [-P * Z, P * Z**2] and R[1] == R[0],
        'symbolic double-root zero invariance',
    )
    denom = lcm(*(int(t.q) for f in R[2] for t in Poly(f, Z).all_coeffs()))
    PP, QQ = [Poly(f * denom, Z, domain='ZZ') for f in R[2]]
    common = PP.gcd(QQ)
    P0 = PP.exquo(common)
    Q0 = QQ.exquo(common)
    res = int(resultant(P0.as_expr(), Q0.as_expr(), Z))
    pk.check(res != 0, 'all formal factors removed')
    evalpoly = Poly(Z * P0.as_expr() + Q0.as_expr(), Z)
    out = dict(
        word='111100 repeated four times',
        times=times,
        first_shift=2,
        scaled_denominator=denom,
        formal_common=str(factor(common.as_expr())),
        primitive_polynomials=[str(factor(p.as_expr())) for p in (P0, Q0)],
        evaluation=str(factor(evalpoly.as_expr())),
        resultant=res,
        checks=[],
    )
    T = len(word)
    a, E, O = pref[-1]
    z0 = -E * pow(a, -1, 2**T) % 2**T
    for k in (0, 1, 7):
        z = z0 + k * 2**T
        H = mb.history(z, T + 5)
        pk.check(len(H) > T + 1, 'prefix within actual history')
        pk.check(
            [int(H[t][0] % 2 == 0) for t in range(T)] == word,
            'positive calibration itinerary',
        )
        X = mb.exits(z, H)[:3]
        ww, AA, hh = pk.double_kernel(z, X)
        F = pk.mix(ww, pk.rows(z, X, H, 2))
        pv = int(P0.eval(z))
        qv = int(Q0.eval(z))
        g = gcd(pv, qv)
        pk.check(res % g == 0, 'complete residual content divisor')
        C = int(common.eval(z))
        pk.check(C != 0, 'formal factor nonzero on calibration')
        pk.check(
            tuple((denom * hh * f for f in F)) == (C * pv, C * qv),
            'full symbolic raw row',
        )
        pk.check(
            mb.Qfrac(F, z) == mb.Qfrac((pv, qv), z), 'full-content primitive ratio'
        )
        out['checks'].append(
            dict(
                z=z,
                weights=ww,
                prefix_cost=pk.price(ww, z, X),
                residual_content=g,
                Q=pk.rat(mb.Qfrac(F, z)),
            )
        )
    return out
