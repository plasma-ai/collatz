"""Exact endpoint-lattice zero subtraction on all complete native controls.

The five base sources are repeated 1,2,4 times. Congruences use their native
smooth primes. A nonzero subunit image is an error, including for rank-one
and rank-zero source-row modules. No positive-conductor assumption is made.
"""

import gmpy2
from gmpy2 import mpq, mpz
from flint import fmpz_mat

from .lattice import need, numerators, congruence_basis, reduce_basis


def native_affine(w, r, j, p, c):
    aa, bb = mpq(1), mpq(0)
    for t in range((j - r) % len(w)):
        aa, bb = (
            p * aa / (1 << w[(r + t) % len(w)]),
            (p * bb + c) / (1 << w[(r + t) % len(w)]),
        )
    return aa, bb


def inspect(w, p, c, label, depth=0):
    d, ns = numerators(w, p, c)
    if d < 0:
        d, ns = -d, [-n for n in ns]
    k = len(w)
    need(
        all(n > 0 and n % d == 0 and (n // d) % 2 for n in ns), 'ordinary native source'
    )
    r = min(range(k), key=lambda j: ns[j])
    minimum = mpq(ns[r], d)
    lo, hi = minimum - mpq(1, 3), minimum + mpq(2, 5)
    raw = []
    for i in range(k):
        factor = (1 << w[i]) - (1 << w[(i + 1) % k])
        aa, bb = native_affine(w, r, (i + 2) % k, p, c)
        raw.append((factor * aa, factor * bb, factor * ns[(i + 2) % k]))
    # Differences against an actual row also cover words without a zero charge.
    aff = []
    q = mpz(1)
    chosen = []
    for i in range(1, k):
        aa, bb, nn = [raw[i][h] - raw[0][h] for h in range(3)]
        need(aa * minimum + bb == mpq(nn, d), 'native affine source identity')
        if aa or bb:
            aff.append((aa, bb))
            chosen.append((i, 0, nn))
            q = gmpy2.lcm(q, aa.denominator, bb.denominator)
    if not aff:
        return dict(
            label=label,
            K=k,
            p=p,
            c=c,
            rank=0,
            cases=[dict(levels=[0, 0], tested=1, near=1, zero=1, excess=0)],
        )
    matrix = fmpz_mat([[int(aa * q), int(bb * q)] for aa, bb in aff])
    h, t = matrix.hnf(transform=True)
    need(h == t * matrix, 'native HNF transform')
    basis = []
    for i in range(len(aff)):
        if h[i, 0] or h[i, 1]:
            basis.append(
                [mpq(int(h[i, 0]), q), mpq(int(h[i, 1]), q)]
                + [int(t[i, j]) for j in range(len(aff))]
            )
    out = dict(label=label, K=k, p=p, c=c, rank=len(basis), cases=[])
    for s, u in [(0, 0), (4, 2), (8, 4)]:
        modulus = (1 << s) * p**u
        if len(basis) == 2:
            con, index = congruence_basis(basis, chosen, modulus)
            reduced, _ = reduce_basis(con, lo, hi)
            rows = [
                [a * x + b * y for x, y in zip(*reduced)]
                for a in range(-3, 4)
                for b in range(-3, 4)
            ]
            delta = abs(con[0][0] * con[1][1] - con[0][1] * con[1][0]) / (
                modulus * modulus
            )
            # Obtain the exact point-image generator and corresponding zero generator.
            values = [
                sum(c * z[2] for c, z in zip(row[2:], chosen)) // modulus for row in con
            ]
            g = gmpy2.gcd(*values)
            zero = [
                (values[1] * x - values[0] * y) / g / modulus
                for x, y in zip(con[0][:2], con[1][:2])
            ]
            eta = mpq(g, d)
            lam = abs(zero[0])
            need(zero[0] * minimum + zero[1] == 0, 'primitive point-zero generator')
            need(delta == lam * eta, 'covolume = zero slope times point step')
            need(eta >= 1, 'native integral point spacing')
        else:
            nn = sum(c * z[2] for c, z in zip(basis[0][2:], chosen))
            multiple = modulus // gmpy2.gcd(nn, modulus)
            con = [[multiple * x for x in basis[0]]]
            rows = [[a * x for x in con[0]] for a in range(-3, 4)]
            eta = abs(mpq(nn * multiple, d * modulus))
            delta = lam = None
        near = zero_count = 0
        for row in rows:
            n = sum(c * z[2] for c, z in zip(row[2:], chosen))
            need(
                n % modulus == 0 and n % (d * modulus) == 0,
                'native normalized integer image',
            )
            endpoint = (
                max(abs(row[0] * lo + row[1]), abs(row[0] * hi + row[1])) / modulus
            )
            if endpoint < 1:
                near += 1
                zero_count += int(n == 0)
                need(n == 0, 'endpoint-small native form is exact zero')
        out['cases'].append(
            dict(
                levels=[s, u],
                tested=len(rows),
                near=near,
                zero=zero_count,
                excess=near - zero_count,
                eta=str(eta),
                endpoint_covolume=float(delta * (hi - lo)) if delta else None,
                primitive_zero_endpoint=float(lam * max(minimum - lo, hi - minimum))
                if lam
                else None,
            )
        )
    return out
