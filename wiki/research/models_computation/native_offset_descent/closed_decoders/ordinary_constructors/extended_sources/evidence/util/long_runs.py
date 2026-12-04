"""Exact rational identities and explicitly scoped fixtures."""

from fractions import Fraction as F

from .checks import require
from .core import affine, at, co, iv, prods, strip6


def run():
    data = [
        (
            2,
            6,
            (1, 1, 4),
            (1, 2, 4, 3),
            (1, 2, 4, 1),
            (F(409, 486), -F(133, 486)),
            (F(3272, 729), -F(101, 729)),
            391,
            3,
            14,
        ),
        (
            3,
            6,
            (1, 1, 1, 3),
            (2, 3, 2, 1, 3),
            (2, 3, 2, 1, 2),
            (F(113, 162), -F(65, 162)),
            (F(1808, 243), -F(77, 243)),
            7087,
            8,
            18,
        ),
    ]
    for r, e, C, L, D, H, G, floor, q, s in data:
        A = (1,) * r + (2,)
        B = A + (e,)
        fA, fB, fC, fL, fD = map(affine, (A, B, C, L, D))
        expected_fixed = F(73, 943) if r == 2 else F(227, 1805)
        require(
            fB[1] / (1 - fB[0]) == expected_fixed < 1, 'pure B is not an ordinary cycle'
        )
        require(co(H, fA) == co(fA, H), 'co(H, fA) == co(fA, H)')
        require(co(H, fC) == co(fB, G), 'co(H, fC) == co(fB, G)')
        require(co(G, fL) == co(fB, G), 'co(G, fL) == co(fB, G)')
        require(co(G, fD) == co(fA, H), 'co(G, fD) == co(fA, H)')
        require(
            all((strip6(z.denominator) == 1 for z in H + G)),
            'all((strip6(z.denominator) == 1 for z in H + G))',
        )
        la = 7 if r == 2 else 47
        modulus_A = 2 ** (sum(A) + 1)
        numerator_A = int(fA[1] * 2 ** sum(A))
        residue_A = (
            (2 ** sum(A) - numerator_A) * pow(3 ** len(A), -1, modulus_A) % modulus_A
        )
        require(residue_A == la, 'actual native A cylinder')
        modulus_B = 2 ** (sum(B) + 1)
        numerator_B = int(fB[1] * 2 ** sum(B))
        residue_B = (
            (2 ** sum(B) - numerator_B) * pow(3 ** len(B), -1, modulus_B) % modulus_B
        )
        native_floor = next(
            residue_B + k * modulus_B
            for k in range(3)
            if (residue_B + k * modulus_B) % 3 == 1
        )
        require(native_floor == floor, 'actual B cylinder with incoming exponent two')
        require(min(at(H, la), at(G, la)) > 0, 'min(at(H, la), at(G, la)) > 0')
        T = prods(A, (F(1), F(0)))[-1]
        require(
            all(
                (
                    T[0] >= z[0] and at(T, la) >= at(z, la)
                    for z in prods(B, (F(1), F(0)))
                )
            ),
            'all((T[0] >= z[0] and at(T, la) >= at(z, la) for z in prods(B, (F(1), F(0)))))',
        )
        terms = []
        block_max = {}
        for tag, w, state in [
            ('entry', C, H),
            ('loop', L, co(fB, G)),
            ('exit', D, co(fB, G)),
            ('neutral', A, co(iv(fA), H)),
        ]:
            group = prods(w, state)
            terms.extend(((tag, i, t) for i, t in enumerate(group, 1)))
            maxima = [
                t
                for t in group
                if all((t[0] >= z[0] and at(t, la) >= at(z, la) for z in group))
            ]
            require(maxima, 'maxima')
            block_max[tag] = list(map(str, maxima[0]))
        dominant = [
            t
            for t in terms
            if all(
                (
                    t[2][0] >= z[2][0] and at(t[2], floor) >= at(z[2], floor)
                    for z in terms
                )
            )
        ]
        require(dominant, 'dominant')
        tag, index, bd = dominant[0]
        require(
            all((bd[0] >= z[2][0] and at(bd, la) >= at(z[2], la) for z in terms)),
            'all((bd[0] >= z[2][0] and at(bd, la) >= at(z[2], la) for z in terms))',
        )
        require(
            T[0] > bd[0] and at(T, floor) > at(bd, floor),
            'T[0] > bd[0] and at(T, floor) > at(bd, floor)',
        )
        kappa = bd[0] / T[0]
        eta = bd[1] - kappa * T[1]
        expected = (
            (F(409, 486), -F(532, 486)) if r == 2 else (F(113, 162), -F(260, 162))
        )
        require((kappa, eta) == expected, 'stated exact complete-height formula')
        expected_lines = (
            {
                'entry': (F(409, 72), F(209, 72)),
                'loop': (F(409, 256), F(849, 256)),
                'exit': (F(409, 256), F(849, 256)),
                'neutral': (F(818, 243), -F(266, 243)),
            }
            if r == 2
            else {
                'entry': (F(113, 16), F(65, 16)),
                'loop': (F(339, 128), F(323, 128)),
                'exit': (F(339, 128), F(323, 128)),
                'neutral': (F(226, 81), -F(130, 81)),
            }
        )
        require(
            block_max == {k: list(map(str, v)) for k, v in expected_lines.items()},
            'all stated production envelope lines',
        )
        exact = tag in ('entry', 'neutral')
        W = B * q + A * s
        target = C + L * (q - 1) + D + A * (s - 1)
        n, E = (len(W), sum(W))
        require(
            (len(target), sum(target)) == (n, E), '(len(target), sum(target)) == (n, E)'
        )
        fs, ft = (affine(W), affine(target))
        x = fs[1] / (1 - fs[0])
        y = at(H, x)
        require(
            x > floor and at(ft, y) == y and (y > 0),
            'x > floor and at(ft, y) == y and (y > 0)',
        )
        require(
            x.denominator % y.denominator == 0, 'x.denominator % y.denominator == 0'
        )
        M = max((at(z, x) for z in prods(W, (F(1), F(0)))))
        Mt = max((at(z, y) for z in prods(target, (F(1), F(0)))))
        require(
            M == at(T, x) and Mt <= kappa * M + eta < M,
            'M == at(T, x) and Mt <= kappa * M + eta < M',
        )
        if exact:
            require(Mt == kappa * M + eta, 'Mt == kappa * M + eta')

        def check_trace(word, z):
            start = z
            for v in word:
                require(
                    z > 0 and z.numerator % 2 and z.denominator % 2,
                    'z > 0 and z.numerator % 2 and z.denominator % 2',
                )
                p = 3 * z + 1
                require(
                    (p.numerator & -p.numerator).bit_length() - 1 == v,
                    '(p.numerator & -p.numerator).bit_length() - 1 == v',
                )
                z = p / 2**v
            require(z == start, 'z == start')

        check_trace(W, x)
        check_trace(target, y)

        def control_map(w, production, offset):
            aa, bb = (F(1), F(0))
            for v in w:
                aa, bb = (production * aa / 2**v, (production * bb + offset) / 2**v)
            return (aa, bb)

        for production, offset in ((5, 1), (3, -1)):
            fa = control_map(A, production, offset)
            require(co(H, fa) != co(fa, H), 'co(H, fa) != co(fa, H)')
        for qq in range(1, 9):
            for ss in range(1, 9):
                src = B * qq + A * ss
                tgt = C + L * (qq - 1) + D + A * (ss - 1)
                require(
                    (len(src), sum(src)) == (len(tgt), sum(tgt)),
                    '(len(src), sum(src)) == (len(tgt), sum(tgt))',
                )
                require(
                    co(H, affine(tgt)) == co(affine(src), H),
                    'co(H, affine(tgt)) == co(affine(src), H)',
                )
