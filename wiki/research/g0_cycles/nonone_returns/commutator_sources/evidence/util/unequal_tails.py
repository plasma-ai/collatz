"""Exact unequal-tail comparison on 134 complete paired sources."""

from fractions import Fraction as Q
from pathlib import Path
import json


def need(ok, msg):
    if not ok:
        raise ValueError(msg)


def rho(w):
    n = a = 0
    for e in w:
        n = 3 * n + (1 << a)
        a += e
    return n


def word(labels):
    return [e for l in labels for e in [1] * l + [2, 2]]


P = [int(e) for e in '2222222211221']
QW = [int(e) for e in '1221122222222']
u0 = 1 << 23
v0 = 3**13
D0 = rho(P) - rho(QW)
bprefix = sum(QW[:12])
C = Q(rho(P[:12]) - rho(QW[:12]), 1 << bprefix)
H = Q(3**12 * D0, 1 << bprefix)


def examine(tau, sigma):
    h = len(tau)
    t = sum(tau)
    need(len(sigma) == h and sum(sigma) == t, 'same actual tail counts')
    w = P + tau + QW + sigma
    k = 13 + h
    a = 23 + t
    i = total_labels = 0
    while i < len(w):
        label = 0
        while i < len(w) and w[i] == 1:
            label += 1
            i += 1
        need(label <= 2 and w[i : i + 2] == [2, 2], 'whole paired parsing')
        total_labels += label
        i += 2
    need(total_labels % 6 == 0, 'seven-normalizer count residual')
    D = (1 << (2 * a)) - 3 ** (2 * k)
    u = 1 << a
    v = 3**k
    need(D > 0, 'positive full conductor')
    ys = [rho(w)]
    for e in w:
        z = 3 * ys[-1] + D
        need(z % (1 << e) == 0, 'native exact division')
        ys.append(z >> e)
        need(ys[-1] > 0 and ys[-1] % 2 == 1, 'positive odd numerator')
    need(ys[-1] == ys[0], 'whole native closure')
    x = Q(ys[12], D)
    y = Q(ys[k + 12], D)
    M = 2 * x - y
    delta = rho(tau) - rho(sigma)
    L0 = Q(3**h * D0 + u0 * delta, u + v)
    need(Q(ys[k] - ys[0], D) == L0, 'actual antipodal difference')
    predicted = (
        C
        - H / (u0 * Q(1 << t, 3**h) + v0)
        - Q(3**12 * u0 * delta, (1 << bprefix) * (u + v))
    )
    need(M == predicted, 'nonidentical-tail exact correction')
    gamma = w[12 : 12 + k]
    retained = 2 * 3**12 * rho(tau)
    need(0 < retained < rho(gamma), 'positive actual retained subnumerator')
    B = 2 * x * (u - v) / u
    paid = B - Q(2 * retained, u)
    remainder = Q(2 * 3 ** (h + 12), u) + Q(4 * rho(QW[:12]), u0)
    need(paid - M == remainder and remainder > 0, 'paid bound exact remainder')
    debt = 0
    carry = []
    ds = []
    for j in range(14):
        ds.append(debt)
        carry.append(Q(ys[k + j], D) - 2**debt * Q(ys[j], D))
        if j < 13:
            debt += w[j] - w[k + j]
    need(ds[-1] == 0 and ds[12] == 1, 'same complete debt excursion')
    cross = [
        j
        for j in range(1, 12)
        if ds[j] > 0 and ds[j + 1] > 0 and carry[j] > 0 > carry[j + 1]
    ]
    res = (M.numerator * pow(M.denominator, -1, 1 << 13)) % (1 << 13) or 1 << 13
    numerator_sigma = (u + v) * M
    need(numerator_sigma.denominator == 1, 'actual plus-conductor numerator')
    need(
        (numerator_sigma.numerator - (u + v) * res) % (1 << 13) == 0,
        'exact same-source retained residue equation',
    )
    return dict(
        L0=str(L0),
        M=str(M),
        paid=str(paid),
        residue=res,
        debt_crossings=cross,
        seed_ge_one=any(carry[j] >= 1 for j in cross),
        positive_M=M > 0,
        paid_lt_five=paid < 5,
        residue_beats_paid=res >= paid,
        M_value=float(M),
        paid_value=float(paid),
    )


def main():
    for aa, bb, value in [(0, 1, 126), (0, 2, 630), (1, 2, 756)]:
        need(
            rho(word([aa, bb])) - rho(word([bb, aa])) == value,
            'paired commutator constant',
        )
    controls = [
        (3, -1, 5, [1, 2]),
        (3, -1, 17, [1, 1, 1, 2, 1, 1, 4]),
        (5, 1, 13, [1, 1, 5]),
        (5, 1, 17, [1, 3, 3]),
        (3, 1, -1, [1]),
        (3, 1, -5, [1, 2]),
        (3, 1, -17, [1, 1, 1, 2, 1, 1, 4]),
        (3, 1, 1, [2]),
    ]
    for multiplier, forcing, start, exponents in controls:
        current = start
        for e in exponents:
            need(
                (multiplier * current + forcing) % (1 << e) == 0,
                'control exact division',
            )
            current = (multiplier * current + forcing) >> e
            need(current % 2 == 1, 'control native valuation')
        need(current == start, 'control closure')
    rows = []
    for r, z in [(13, 16), (35, 43)]:
        base = [0] * z + [2] * (3 * r)
        tau = word(base)
        for j in range(1, z):
            # One 2 crosses j zero blocks. Both words still start with 0.
            moved = [0] * (z - j) + [2] + [0] * j + [2] * (3 * r - 1)
            sigma = word(moved)
            # The complete commutator is the sum of the actual adjacent swaps.
            evolving = base[:]
            acc = 0
            for step in range(j):
                pos = z - 1 - step
                prefix = word(evolving[:pos])
                suffix = word(evolving[pos + 2 :])
                acc += 630 * (1 << sum(prefix)) * 3 ** len(suffix)
                evolving[pos : pos + 2] = [2, 0]
            need(
                evolving == moved and rho(tau) - rho(sigma) == acc,
                'telescoping block commutators',
            )
            for direction, left, right in [
                ('forward', tau, sigma),
                ('reverse', sigma, tau),
            ]:
                rows.append(
                    dict(
                        kind='long_02_exchange',
                        r=r,
                        z=z,
                        blocks_crossed=j,
                        direction=direction,
                        **examine(left, right),
                    )
                )
        # Add the same contracting suffix, then exchange one adjacent 1/2.
        # The source tails are no longer identical; all effects are measured.
        common = base + [1, 2] * 3
        for pos in range(len(base), len(common) - 1):
            moved = common[:]
            aa, bb = moved[pos : pos + 2]
            moved[pos : pos + 2] = [bb, aa]
            left, right = word(common), word(moved)
            pre, suf = word(common[:pos]), word(common[pos + 2 :])
            local = 756 if (aa, bb) == (1, 2) else -756
            need(
                rho(left) - rho(right) == local * (1 << sum(pre)) * 3 ** len(suf),
                'local nonidentical suffix commutator',
            )
            for direction, ta, tb in [
                ('forward', left, right),
                ('reverse', right, left),
            ]:
                rows.append(
                    dict(
                        kind='suffix_12_exchange',
                        r=r,
                        z=z,
                        position=pos,
                        direction=direction,
                        **examine(ta, tb),
                    )
                )
    crossed = [
        x for x in rows if x['debt_crossings'] and x['positive_M'] and x['seed_ge_one']
    ]
    out = dict(
        domain='Two fixed source families: one label-2 moved across 1..z-1 label-0 blocks; also each adjacent 1/2 exchanged in a common appended (12)^3 suffix, in either actual tail. Both conductors retained.',
        controls=len(controls),
        tested=len(rows),
        actual_reversing_seeded=len(crossed),
        all_seeded_paid_lt_five=all(x['paid_lt_five'] for x in crossed),
        seeded_residue_failures=sum(not x['residue_beats_paid'] for x in crossed),
        unrestricted_paid_failures=sum(not x['paid_lt_five'] for x in rows),
        rows=rows,
    )
    (Path(__file__).resolve().parents[1] / 'output' / 'unequal_tails.json').write_text(
        json.dumps(out, indent=2) + '\n'
    )
    need(
        len(rows) == 134
        and len(crossed) == 10
        and out['unrestricted_paid_failures'] == 57,
        'full declared unequal-tail test domain',
    )
    print(json.dumps({k: v for k, v in out.items() if k != 'rows'}, indent=2))


if __name__ == '__main__':
    main()
