"""All-phase tests of chained carries and the missing symmetric conductor.

Reconstructs complete sources; never samples independent endpoint residues.
Includes the two-tail packet, four arbitrary-prefix witnesses, and the
nonpaired sigma-admitted controls of L8621.
"""

from __future__ import annotations

from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json

from .arithmetic import rho, word, need, commutators
from random import Random

HERE = Path(__file__).resolve().parents[1] / 'output'
P = [int(e) for e in '2222222211221']
Q = [int(e) for e in '1221122222222']


def sources():
    for r, z in ((13, 16), (35, 43)):
        base = [0] * z + [2] * (3 * r)
        tau = word(base)
        for j in range(1, z):
            sigma = word([0] * (z - j) + [2] + [0] * j + [2] * (3 * r - 1))
            yield f'02/{r}/{j}/f', P + tau + Q + sigma
            yield f'02/{r}/{j}/r', P + sigma + Q + tau
        common = base + [1, 2] * 3
        for pos in range(len(base), len(common) - 1):
            moved = common[:]
            moved[pos : pos + 2] = moved[pos : pos + 2][::-1]
            yield f'12/{r}/{pos}/f', P + word(common) + Q + word(moved)
            yield f'12/{r}/{pos}/r', P + word(moved) + Q + word(common)
    for labels in (
        '10010000112122010',
        '00201101021021221220200100110001011002',
        '012201202222002010110120000',
        '0122022012221021001211120010001',
    ):
        yield 'seeded/' + labels, word(list(map(int, labels)))
    for r in (21, 24):
        alpha = '22222222212212221111121212111111212' + '122' * r + '111211222211211211'
        beta = '11221211211121122111122122221112112' + '122' * r + '122221112221112222'
        yield f'nonpaired_sigma/{r}', list(map(int, alpha + beta))


def examine(name, w):
    K, A = len(w), sum(w)
    need(K % 2 == A % 2 == 0, 'even source counts')
    k, a = K // 2, A // 2
    u, v = 1 << a, 3**k
    delta, sigma = u - v, u + v
    D = delta * sigma
    need(delta > 0 and gcd(delta, sigma) == 1, 'both coprime positive conductors')
    ys = [rho(w)]
    for e in w:
        t = 3 * ys[-1] + D
        need(t % (1 << e) == 0 and (t >> e) % 2 == 1, 'native complete rational source')
        ys.append(t >> e)
    need(ys[-1] == ys[0], 'complete closure')
    xs = [F(t, D) for t in ys[:-1]]
    prefixes = [0]
    for e in w * 3:
        prefixes.append(prefixes[-1] + e)
    debt = lambda i: a - prefixes[i + k] + prefixes[i]
    den_plus, den_minus = set(), set()
    balanced = []
    for i in range(K):
        d = debt(i)
        X, Y = xs[i], xs[(i + k) % K]
        if d >= 0:
            carry, total = Y - (1 << d) * X, Y + (1 << d) * X
        else:
            carry, total = (1 << -d) * Y - X, (1 << -d) * Y + X
        den_plus.add(carry.denominator)
        den_minus.add(total.denominator)
        need(sigma % carry.denominator == 0, 'carry only sees sigma')
        need(delta % total.denominator == 0, 'sum only sees delta')
        if d == 0:
            balanced.append(i)
    need(len(den_plus) == len(den_minus) == 1, 'all-phase denominator invariance')
    cp, cm = next(iter(den_plus)), next(iter(den_minus))
    need(xs[0].denominator == cp * cm, 'full denominator factorization')
    need(bool(balanced), 'balanced cut exists')
    # Partition a complete actual half-turn at all zero-debt cuts. Every
    # segment is balanced. Keep exact forcing and propagate the same carry.
    i = balanced[0]
    cuts = [j for j in range(k + 1) if debt(i + j) == 0]
    L0 = xs[(i + k) % K] - xs[i]
    L = L0
    S = T = 0
    Gcomposed = 0
    for left, right in zip(cuts, cuts[1:]):
        ell = right - left
        x = [w[(i + j) % K] for j in range(left, right)]
        y = [w[(i + k + j) % K] for j in range(left, right)]
        E = sum(x)
        need(E == sum(y), 'same segment counts')
        G = rho(x) - rho(y)
        L = (3**ell * L - G) / (1 << E)
        actual = xs[(i + k + right) % K] - xs[(i + right) % K]
        need(L == actual, 'same-source chained equation')
        Gcomposed = 3**ell * Gcomposed + (1 << T) * G
        S += ell
        T += E
    need((S, T) == (k, a) and L == -L0, 'one half-turn closes antisymmetrically')
    need(Gcomposed == sigma * L0, 'chain telescopes to sigma equation')
    # At every balanced cut the sigma test and all carry-integrality tests
    # have identical truth values, independently of the delta test.
    all_integer_carries = cp == 1
    for j in balanced:
        alpha = [w[(j + t) % K] for t in range(k)]
        beta = [w[(j + k + t) % K] for t in range(k)]
        need(
            ((rho(alpha) - rho(beta)) % sigma == 0) == all_integer_carries,
            'no new divisibility at another balanced cut',
        )
    if name.startswith('nonpaired_sigma'):
        need(cp == 1 and cm > 1, 'integer carry chain does not admit delta')
        need(L0.denominator == 1, 'all lattice endpoints integral')
    return dict(
        name=name,
        K=K,
        A=A,
        phases=K,
        balanced=len(balanced),
        chain_segments=len(cuts) - 1,
        plus_denominator=str(cp),
        minus_denominator=str(cm),
        full_denominator=str(xs[0].denominator),
        sigma_admitted=cp == 1,
        delta_admitted=cm == 1,
        starting_gap=str(L0),
    )


def one_turn():
    # x=2^(4r)(1122)^(r-1)11, y=(1122)^r 2^(4r-2).
    # End at the first zero debt, two rows before the whole block swap ends.
    out = []
    for r in range(1, 81):
        x = [2] * (4 * r) + [1, 1, 2, 2] * (r - 1) + [1, 1]
        y = [1, 1, 2, 2] * r + [2] * (4 * r - 2)
        ell, A = len(x), sum(x)
        need(ell == 8 * r - 2 and A == sum(y) == 14 * r - 4, 'one-turn counts')
        d = 0
        for j, (e, b) in enumerate(zip(x, y)):
            d += e - b
            need(d > 0 if j + 1 < ell else d == 0, 'strict positive excursion')
        G = rho(x) - rho(y)
        q = 3 ** (4 * r)
        need(
            17 * G == 10 * ((1 << (8 * r)) - q) * (q - (1 << (6 * r))),
            'two-block exact commutator after trimming common 22',
        )
        # 3^(4r-2) divides 17N+160 for any integral lattice point.
        modulus = 3**ell
        N = G * pow(2, -A, modulus) % modulus or modulus
        need(G - (N << A) <= 0, 'one-turn has no positive lattice point')
        if r >= 2:
            need(
                F(160, 64**r) + F(160, q) < F(1, 9),
                'uniform ternary price bound; both summands decrease with r',
            )
        out.append(dict(r=r, l=ell, A=A, bound_num=str(G), bound_den=str(1 << A)))
    return out


def main():
    rows = [examine(name, w) for name, w in sources()]
    need(
        len(rows) == 140 and sum(row['phases'] for row in rows) == 115296,
        'complete source domain',
    )
    for n in range(31):
        x = [2, 1, 2, 2] + [1, 1, 2, 2] * n + [1]
        y = [1, 1, 2, 2] + [1, 1, 2, 2] * n + [2]
        ell, E = len(x), sum(x)
        G = rho(x) - rho(y)
        need(
            17 * G == 202 * (81 ** (n + 1) - 64 ** (n + 1)),
            'exact residue-limit numerator',
        )
        R = G * pow(3, -ell, 1 << (E + 1)) % (1 << (E + 1))
        need(
            (51 * R - 202) % (1 << (6 * n + 7)) == 0, '2-adic limit with denominator 51'
        )
        if n < 2:
            need(R == (142, 10766)[n], 'first residue values')
    controls = []
    for m, f, s, w in (
        (3, -1, 5, [1, 2]),
        (3, -1, 17, [1, 1, 1, 2, 1, 1, 4]),
        (5, 1, 13, [1, 1, 5]),
        (5, 1, 17, [1, 3, 3]),
    ):
        z = s
        for e in w:
            t = m * z + f
            need(t % (1 << e) == 0 and (t >> e) % 2 == 1, 'native control')
            z = t >> e
        need(z == s, 'cycle control closure')
        controls.append([m, f, s])
    out = dict(
        sources=len(rows),
        phases=sum(r['phases'] for r in rows),
        rows=rows,
        one_turn=one_turn(),
        controls=controls,
        commutators=commutators(Random(20261030), 1000),
    )
    (HERE / 'source_chains.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps({k: v for k, v in out.items() if k not in ('rows', 'one_turn')}))
    print('Nonpaired controls:', json.dumps([r for r in rows if r['sigma_admitted']]))


if __name__ == '__main__':
    main()
