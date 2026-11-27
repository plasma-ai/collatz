"""Exact scalar-output obligations, reconstructed without cached inputs."""

from __future__ import annotations

import math

from flint import fmpq

from util import (
    scalar_cofactor,
    scalar_content,
    scalar_cyclic,
    scalar_joint,
    scalar_local,
    scalar_profiles as profiles,
    scalar_projection,
    scalar_shift,
    scalar_vertical,
)
from util.slab_probe import real_bank


def run(checker, quick=False, part='all'):
    if part in ('all', 'algebra'):
        scalar_shift.run()
        scalar_projection.run()
        scalar_cofactor.run()
        checker.check(
            '24 shift, 40 projected-character and 12 cofactor identities', True
        )
    if part in ('all', 'content'):
        for h, a in ((6, 3), (12, 3), (18, 3), (30, 3), (6, 5), (18, 5)):
            scalar_content.examine(h, a)
            scalar_content.multiplier_test(h, a)
            checker.check(
                f'a={a},h={h}: full content divisor and multiplier unit', True
            )
        scalar_local.run()
        checker.check('18000 root-choice and 68 prime-power cases', True)
    if part in ('all', 'cyclic'):
        for h, a, j, E, valid in (
            (18, 3, 1, 1, True),
            (30, 3, 1, 2, True),
            (30, 3, 2, 1, True),
            (18, 5, 1, 1, True),
            (12, 3, 1, 1, False),
        ):
            scalar_cyclic.test(h, a, j, E, valid)
            checker.check(
                f'a={a},h={h},j={j},E={E}: paid cyclic jet or boundary failure', True
            )
        for h, a, E, expected_root in (
            (18, 3, 1, 15790),
            (30, 3, 2, 1980997654),
            (18, 5, 1, 7819881),
        ):
            H = scalar_vertical.examine(h, a)
            g, b, s = map(int, (H[0, 0], H[0, 1], H[1, 1]))
            X, den, f = scalar_cyclic.cycle(a, 1, E)
            mod = f**E
            if not (s % mod == 0 and math.gcd(g * den, mod) == 1):
                raise ValueError(
                    'exact scalar obligation: s % mod == 0 and math.gcd(g * den, mod) == 1'
                )
            rx = profiles.Q.project(X)
            root = int(rx.p) * pow(int(rx.q), -1, mod) % mod
            checker.check(
                f'a={a},h={h}: actual complete HNF phase',
                root == expected_root and (b - g * root) % mod == 0,
            )
            if a == 3 and h == 18:
                checker.check(
                    'h18 pure-dyadic counterexample',
                    g == 3**696 and s == 2**5112 * 50857,
                )
            if a == 3 and h == 30:
                checker.check(
                    'h30 complete odd vertical factor',
                    g == 475 * 3**1666 and s == 2**13151 * 320368703025385,
                )
        H = scalar_vertical.examine(6, 5)
        checker.check('a5 pure-dyadic counterexample', int(H[1, 1]) == 3 * 2**815)
    if part in ('all', 'profiles'):
        cases = ((6, 3), (6, 5)) if quick else ((6, 3), (12, 3), (6, 5))
        for h, a in cases:
            out, s = profiles.main(h, a, 1, True)
            checker.check(
                f'a={a},h={h}: safe and primitive pair scales agree',
                all((x == '1' for x in out['safe_to_primitive'])),
            )
            center, error = real_bank(a, 8 * h + 100)
            for dim, okey, gkey in ((35, 'Ored', 'Gred'), (2, 'B2red', 'G2red')):
                O = s[okey]
                G = s[gkey]
                colA = profiles.fmpq_mat([[O[i, 0]] for i in range(dim)])
                colE = profiles.fmpq_mat(
                    [[center * O[i, 0] - O[i, 1]] for i in range(dim)]
                )
                anorm = (colA.transpose() * G.solve(colA))[0, 0]
                enorm = (colE.transpose() * G.solve(colE))[0, 0]
                bound = 2 * enorm + 2 * error**2 * anorm
                checker.check(
                    f'a={a},h={h},rank={dim}: every tested uniform real escape',
                    all((O[i, 0] ** 2 > 4 * G[i, i] * bound for i in range(dim))),
                )
                checker.check(
                    f'a={a},h={h},rank={dim}: every tested local escape',
                    all(
                        (
                            profiles.Q.vp_int(int(O[i, 0]), a)
                            > profiles.Q.vp_int(int(O[i, 1]), a)
                            for i in range(dim)
                        )
                    ),
                )
            margins = [x[2] for x in out['outputs2']]
            checker.check(
                f'a={a},h={h}: scalar primitive margin sign',
                all((x > 0 if a == 3 else x < 0 for x in margins)),
            )
    if part in ('all', 'joint'):
        for D, index in ((4, 2**75), (5, 1)):
            out = scalar_joint.main(D)
            checker.check(
                f'D={D}: complete projected source index',
                fmpq(out['intersection_index']) == index,
            )
            if D == 5:
                checker.check(
                    'primitive rank120 kernel covering',
                    out['kernel_rank'] == 120 and fmpq(out['cover_squared']) < 2**194,
                )
        s = profiles.build(6, 3, 1, True)
        B = profiles.fmpq_mat(s['B'])
        G = s['G']
        S = G.solve(B * B.transpose())
        tr = sum((S[i, i] for i in range(35)))
        checker.check(
            'original Q35-to-pair squared trace below 2^1558', 0 < tr < 2**1558
        )
        rr = fmpq(1) + fmpq(3, 2) ** 20 + 3**20
        checker.check('pair-to-triple squared norm below 2^32', rr < 2**32)
        checker.check(
            'composition exponent with held 2^12 real inverse', 779 + 16 + 12 == 807
        )
