"""Exact first tests of literal-norm control under (p*x-2) deflation."""

import json
import random
from math import comb
from pathlib import Path

import flint

HERE = Path(__file__).resolve().parent.parent
P = flint.fmpz_poly


def check(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def norm(polys, L, p, b):
    return sum(
        b**k * sum(abs(int(c)) * 2**i * p ** (L - i) for i, c in enumerate(poly))
        for k, poly in enumerate(polys)
    )


def run():
    rng = random.Random(139203)
    count = 0
    for p in (3, 5):
        for b in (1, 7):
            for ell in (0, 1, 3, 8, 17):
                for m in (1, 2, 4, 8):
                    for D in (1, 2, 4):
                        Q = [
                            P(
                                [rng.randrange(-9, 10) for _ in range(ell)]
                                + [rng.choice((-3, -1, 1, 3))]
                            )
                            for _ in range(D + 1)
                        ]
                        factor = P([-2, p]) ** m
                        S = [factor * q for q in Q]
                        L = ell + m
                        Uq, Us = norm(Q, ell, p, b), norm(S, L, p, b)
                        check(
                            Uq * (2 * p) ** m <= comb(L, m) * Us,
                            'exact weighted deflation bound',
                        )
                        for q, s in zip(Q, S):
                            quotient, remainder = divmod(s, factor)
                            check(
                                not remainder and quotient == q,
                                'integral exact quotient',
                            )
                            image = sum(
                                int(c) * 2**i * p ** (L - i) for i, c in enumerate(s)
                            )
                            check(image == 0, 'inflated source has zero specialization')
                            check(
                                int(s[L]) % (p**m) == 0,
                                'multiplicity costs leading coefficient height',
                            )
                        count += 1
    data = json.loads((HERE / 'assets' / 'full_source_witnesses.json').read_text())[
        'cases'
    ][0]
    z = data['witness']
    sources = [
        P([int(q.get(str(i), 0)) for i in range(z['L'] + 1)]) for q in z['source']
    ]
    U = norm(sources, z['L'], 3, data['bound'])
    check(U == z['cost'], 'literal witness cost')
    for m in (1, 2, 3):
        factor = P([-2, 3]) ** m
        lifted = [factor * q for q in sources]
        cost = norm(lifted, z['L'] + m, 3, data['bound'])
        check(U * 6**m <= comb(z['L'] + m, m) * cost, 'actual-source deflation bound')
        recovered = [divmod(q, factor)[0] for q in lifted]
        check(recovered == sources, 'original bank witness recovered exactly')
    out = dict(randomized_exact_cases=count, actual_source_cases=3, p_values=[3, 5])
    (HERE / 'output' / 'specialization_deflation.json').write_text(
        json.dumps(out, indent=2)
    )
    print(json.dumps(out), flush=True)


if __name__ == '__main__':
    run()
