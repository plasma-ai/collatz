"""Exact finite first tests and inherited module complexity accounting."""

import ast
from fractions import Fraction as F
from pathlib import Path

from .checks import require
from .core import affine, at, co, decode, iv, prods, strip6


def run():
    for r in range(1, 17):
        A = (1,) * r + (2,)
        B = A + (2 * r + 2,)
        entry, exit_word = (2,) * (r + 1), (2,) * (r + 2)
        fa, fb = affine(A), affine(B)
        ca = fa[1] / (1 - fa[0])
        fba = affine(B + A)
        z = fba[1] / (1 - fba[0])
        lam = (1 - ca) / (z - ca)
        H = (lam, (1 - lam) * ca)
        G = co(co(iv(fb), H), affine(entry))
        require(co(H, fa) == co(fa, H), 'naive long-run neutral row')
        require(co(H, affine(entry)) == co(fb, G), 'naive long-run entry')
        require(co(G, affine(exit_word)) == co(fa, H), 'naive long-run exit')
        loop = co(co(iv(G), fb), G)
        numerator = loop[1] * 2 ** sum(B)
        target = decode(numerator, len(B), sum(B))
        if r == 1:
            require(target == (2, 3, 2), 'short design recovers 232')
        if r == 2:
            require(
                numerator == 463 and target is None,
                'r=2 forced numerator fails decoding',
            )
            require(
                any(strip6(x.denominator) == 13 for x in H + G),
                'naive r=2 new denominator core',
            )
        if target is not None:
            require(
                affine(target) == loop,
                'successful finite naive row matches its numerator',
            )

    A, U = (1, 1, 2), (1, 1, 1, 2)
    B, V = A + (6,), U + (6,)
    H = (F(409, 486), -F(133, 486))
    H3 = (F(113, 162), -F(65, 162))
    ca, cu = affine(A)[1] / (1 - affine(A)[0]), affine(U)[1] / (1 - affine(U)[0])
    require(
        at(H, cu) == -F(613, 441) and at(H3, ca) == -F(53, 33),
        'pure other-A anchor obstructions',
    )
    require(H3[0] / H[0] == F(339, 409), 'incompatible displayed recurring slopes')
    attempts = 0
    for k in range(1, 11):
        for h in range(1, 5):
            for tail in (B, V):
                word = U * k + tail + A * h
                f = co(co(iv(H), affine(word)), H)
                numerator = f[1] * 2 ** sum(word)
                require(
                    numerator.denominator == 1, 'direct mixed return integral numerator'
                )
                require(
                    decode(numerator, len(word), sum(word)) is None,
                    'direct mixed return fails decoder',
                )
                attempts += 1
    require(attempts == 80, 'direct mixed design finite domain')
    successes = []
    attempts = 0
    for k in range(1, 9):
        for q in range(1, 5):
            for h in range(1, 4):
                for name, tail in (('B', B), ('V', V)):
                    word = B + U * k + tail * q + A * h
                    f = co(co(iv(H), affine(word)), H)
                    target = decode(f[1] * 2 ** sum(word), len(word), sum(word))
                    attempts += 1
                    if target is not None:
                        require(affine(target) == f, 'B-entry decoded affine identity')
                        source_terms = prods(word, (F(1), F(0)))
                        bounds = [
                            z
                            for z in source_terms
                            if all(
                                z[0] >= v[0] and at(z, 391) >= at(v, 391)
                                for v in source_terms
                            )
                        ]
                        require(
                            bool(bounds)
                            and all(
                                bounds[0][0] > z[0] and at(bounds[0], 391) > at(z, 391)
                                for z in prods(target, H)
                            ),
                            'B-entry complete finite height comparison',
                        )
                        successes.append((k, q, h, name))
    require(
        attempts == 192
        and successes == [(1, q, h, 'B') for q in range(2, 5) for h in range(1, 4)],
        'exact finite B-entry repair scope',
    )

    path = Path(__file__).resolve().parents[3] / 'three_block/evidence/util/core.py'
    values = {}
    for node in ast.parse(path.read_text()).body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
            name = node.targets[0].id
            if name in ('A', 'B', 'T', 'U', 'W', 'Z', 'J'):
                values[name] = ast.literal_eval(node.value)

    def source(s):
        return sum((values['A'] if c == 'A' else values['B'] for c in s), ())

    def complexity(w):
        return sum(e >= 2 for e in w)

    R, S, V0 = 'BBAABBBABBBBAAA', 'BBBABABBB', 'BBBABABBAAAAABABA'
    E0, L = 'BABBBBBB', R + 'AAB' + S
    for src, tgt, change in (
        (source('AAAAAA'), values['T'], 0),
        (values['B'], (2, 2, 2), 1),
        (source(L), values['U'] + (1, 1, 2, 1, 3) + values['W'], -6),
        (source(E0 + R), values['J'] + values['U'], -3),
        (source('BAAB' + V0), (2, 2, 2, 1, 1, 2, 1, 3) + values['Z'], -7),
    ):
        require((len(src), sum(src)) == (len(tgt), sum(tgt)), 'L9708 module counts')
        require(
            complexity(tgt) - complexity(src) == change, 'L9708 exact complexity change'
        )
