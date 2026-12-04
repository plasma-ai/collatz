"""Exact rational identities and explicitly scoped fixtures."""

from fractions import Fraction as F

from .checks import require
from .core import affine, at, co, prods, strip6


def run():
    A = (1, 1, 2)
    B = A + (6,)
    U = (1, 1, 1, 2)
    H = (F(409, 486), -F(133, 486))
    J = (F(409, 432), F(65, 432))
    source_prefix = B + U + B * 2
    target_prefix = (1, 1, 4, 1, 2, 3, 2, 1, 4, 1, 3, 1, 3, 2, 1, 1, 1, 6)
    loop = (3, 1, 2, 4)
    exitword = (1,)
    fS = affine(source_prefix)
    require(
        co(H, affine(target_prefix)) == co(fS, J),
        'co(H, affine(target_prefix)) == co(fS, J)',
    )
    require(
        co(J, affine(loop)) == co(affine(B), J),
        'co(J, affine(loop)) == co(affine(B), J)',
    )
    require(
        co(J, affine(exitword)) == co(affine(A), H),
        'co(J, affine(exitword)) == co(affine(A), H)',
    )
    require(
        all((strip6(z.denominator) == 1 for z in H + J)),
        'all((strip6(z.denominator) == 1 for z in H + J))',
    )
    require(min(at(H, 7), at(J, 7)) > 0, 'min(at(H, 7), at(J, 7)) > 0')
    T = (F(27, 4), F(19, 4))
    bd = (F(409, 72), F(209, 72))
    require(
        all(
            (
                T[0] >= z[0] and at(T, 391) >= at(z, 391)
                for z in prods(source_prefix, (F(1), F(0)))
            )
        ),
        'all((T[0] >= z[0] and at(T, 391) >= at(z, 391) for z in prods(source_prefix, (F(1), F(0)))))',
    )
    stages = {
        'prefix': prods(target_prefix, H),
        'loop': prods(loop, co(fS, J)),
        'exit': prods(exitword, co(fS, J)),
    }
    for terms in stages.values():
        require(
            all((bd[0] >= z[0] and at(bd, 391) >= at(z, 391) for z in terms)),
            'all((bd[0] >= z[0] and at(bd, 391) >= at(z, 391) for z in terms))',
        )
    require(bd in stages['prefix'], "bd in stages['prefix']")
    require(
        co(H, T) == (F(409, 486) * T[0], F(409, 486) * T[1] - F(266, 243)),
        'co(H, T) == (F(409, 486) * T[0], F(409, 486) * T[1] - F(266, 243))',
    )
    for q in range(2, 13):
        for h in range(1, 9):
            src = B + U + B * q + A * h
            tgt = target_prefix + loop * (q - 2) + exitword + A * (h - 1)
            require(
                (len(src), sum(src)) == (len(tgt), sum(tgt)),
                '(len(src), sum(src)) == (len(tgt), sum(tgt))',
            )
            require(
                co(H, affine(tgt)) == co(affine(src), H),
                'co(H, affine(tgt)) == co(affine(src), H)',
            )
    q, h = (2, 11)
    W = B + U + B * q + A * h
    target = target_prefix + loop * (q - 2) + exitword + A * (h - 1)
    f = affine(W)
    x = f[1] / (1 - f[0])
    y = at(H, x)
    require(
        x > 391 and y > 0 and (at(affine(target), y) == y),
        'x > 391 and y > 0 and (at(affine(target), y) == y)',
    )
    M = max((at(z, x) for z in prods(W, (F(1), F(0)))))
    Mt = max((at(z, y) for z in prods(target, (F(1), F(0)))))
    require(
        Mt == F(409, 486) * M - F(266, 243) < M,
        'Mt == F(409, 486) * M - F(266, 243) < M',
    )
    require(x.denominator % y.denominator == 0, 'x.denominator % y.denominator == 0')

    def native(word, z):
        start = z
        for e in word:
            require(
                z > 0 and z.numerator % 2 and z.denominator % 2,
                'z > 0 and z.numerator % 2 and z.denominator % 2',
            )
            p = 3 * z + 1
            require(
                (p.numerator & -p.numerator).bit_length() - 1 == e,
                '(p.numerator & -p.numerator).bit_length() - 1 == e',
            )
            z = p / 2**e
        require(z == start, 'z == start')

    native(W, x)
    native(target, y)
