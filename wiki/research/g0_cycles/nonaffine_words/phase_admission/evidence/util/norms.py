"""Exact carries, full pair coordinates and source-phase quotients.

All mathematical checks raise explicitly and survive python -O.
"""

from fractions import Fraction
from math import gcd, log2


def need(condition, message):
    if not condition:
        raise ValueError(str(message))


from core import cycle, polyword, val, christoffel, source


def norms():
    import flint
    from flint import fmpq_poly, fmpq, acb, arb, nmod_poly

    flint.ctx.prec = 160

    def asq(fr):
        return fmpq(fr.numerator, fr.denominator)

    def norm_exact(cc):
        K = len(cc)
        modulus = fmpq_poly([fmpq(-1, 2)] + [0] * (K - 1) + [1])
        return modulus.resultant(fmpq_poly([asq(x) for x in cc]))

    def mul(x, y):
        K = len(x)
        z = [Fraction(0) for _ in x]
        for i, a in enumerate(x):
            for j, b in enumerate(y):
                q, r = divmod(i + j, K)
                z[r] += a * b / Fraction(2) ** q
        return z

    rows = []
    for m, d, seed in [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17), (3, 7, 5)]:
        w, xs = cycle(seed, m, d)
        K, A, cc = polyword([w])
        gg = [Fraction(0) for _ in range(K)]
        P = 0
        for i, e in enumerate(w):
            q, r = divmod(A * i, K)
            gg[r] += Fraction(xs[i]) * Fraction(2) ** (P - q)
            P += e
        beta = [Fraction(0) for _ in cc]
        q, r = divmod(A, K)
        beta[r] += Fraction(m, 2**q)
        beta[0] -= 1
        alphaA = [Fraction(0) for _ in cc]
        alphaA[r] = Fraction(1, 2**q)
        need(
            mul(beta, gg) == [-d * x for x in mul(alphaA, cc)],
            'mul(beta, gg) == [-d * x for x in mul(alphaA, cc)]',
        )
        NP, NG = (norm_exact(cc), norm_exact(gg))
        D = 2**A - m**K
        g = gcd(K, A)
        Dbase = 2 ** (A // g) - m ** (K // g)
        need(
            abs(NP) == abs(fmpq(Dbase**g, d**K) * NG),
            'abs(NP) == abs(fmpq(Dbase ** g, d ** K) * NG)',
        )
        rows.append(
            dict(
                m=m,
                d=d,
                seed=seed,
                K=K,
                A=A,
                D=D,
                norm_phi=str(NP),
                norm_gamma=str(NG),
                count_gcd=g,
                norm_factor=Dbase**g,
                quotient_identity=True,
                norm_identity=True,
            )
        )
    ps = christoffel(617, 396)
    ps[506] = (4, 0, ps[506][2])
    r, F, U, V = source(ps)
    Urot, Vrot = (U[3:] + U[:3], V[3:] + V[:3])
    K, A, cc = polyword([Urot, Vrot], [1, 4])
    alpha = arb(2) ** (-arb(1) / K)
    coeff = [acb(asq(c)) * acb(alpha**i) for i, c in enumerate(cc)]
    images = acb.dft(coeff)
    abs_images = [abs(z) for z in images]
    need(all((z > 0 for z in abs_images)), 'all((z > 0 for z in abs_images))')
    lognorm = sum((z.log() / arb(2).log() for z in abs_images))
    logH = arb(r.D).log() / arb(2).log()
    hmin = min((val(c.numerator, 2) - val(c.denominator, 2) for c in cc if c))
    norm_v2 = min(
        (
            K * (val(c.numerator, 2) - val(c.denominator, 2)) - i
            for i, c in enumerate(cc)
            if c
        )
    )
    p3 = nmod_poly([c.numerator * pow(c.denominator, -1, 3) % 3 for c in cc], 3)
    f3 = nmod_poly([-1] + [0] * (K - 1) + [2], 3)
    gg = f3.gcd(p3)
    need(
        gg == nmod_poly([1, 1], 3) and K % 3 != 0,
        'gg == nmod_poly([1, 1], 3) and K % 3 != 0',
    )
    modulus = 3**32
    root = 2
    for _ in range(7):
        root = (
            root
            - (2 * pow(root, K, modulus) - 1)
            * pow(2 * K * pow(root, K - 1, modulus), -1, modulus)
        ) % modulus
    need(
        (2 * pow(root, K, modulus) - 1) % modulus == 0,
        '(2 * pow(root, K, modulus) - 1) % modulus == 0',
    )
    evaluation = 0
    for c in reversed(cc):
        evaluation = (
            evaluation * root + c.numerator * pow(c.denominator, -1, modulus)
        ) % modulus
    need(evaluation, 'evaluation')
    norm_v3 = val(evaluation, 3)
    need(
        (norm_v2, norm_v3) == (-25900, 2),
        'exact norm valuations of the weighted defect',
    )
    primitive_log = lognorm - norm_v2 - norm_v3 * arb(3).log() / arb(2).log()
    large = dict(
        K=K,
        A=A,
        log2_norm=str(lognorm),
        log2_H=str(logH),
        norm_above_H=bool(lognorm > logH),
        coefficient_min_v2=hmin,
        norm_v2=norm_v2,
        norm_v3=norm_v3,
        log2_primitive_integer=str(primitive_log),
        primitive_above_H=bool(primitive_log > logH),
        min_embedding_abs=str(min(abs_images)),
        certified=True,
    )
    need(
        large['norm_above_H'] and large['primitive_above_H'],
        "large['norm_above_H'] and large['primitive_above_H']",
    )
    ans = dict(controls=rows, brief_weighted_half=large)
    return ans
