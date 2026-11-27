"""A permanent unit defect, pulled back to its own one bank exactly.

The base image is pushed through an invertible affine bank substitution;
all common denominators and contents are retained before reduction.
This is not membership in a prescribed mixed determinant family.
"""

from checks import require
from math import gcd, lcm
from flint import fmpq, fmpz_mat
from pade import phi, residue, val2
from kernel import exact_det


def substitution(h, J, c=3, eta=1):
    require(J % h == 0, 'defect:16: J % h == 0')
    q = fmpq(c, 2)
    w = 2 / q
    m = J // h
    z = w * q ** (-m)
    prefix = sum((q ** (-phi(j, h)) * w**j for j in range(J)))
    C = (q / z) ** h
    B = (1 - C) * prefix - C * q ** (-phi(J, h)) * w**J * sum(
        ((z / q) ** s for s in range(h))
    )
    return (C, -eta * B / c)


def defect_residue(h, J, precision, c=3, eta=1):
    modulus = 1 << precision
    total = 0
    j = 0
    while True:
        extra = max(0, j - J)
        denominator_power = 1 + j + phi(j, h) + extra
        numerator_power = 2 * j + phi(j, h) + extra
        if numerator_power >= precision:
            break
        total -= (
            eta
            * pow(2, numerator_power, modulus)
            * pow(pow(c, denominator_power, modulus), -1, modulus)
        )
        j += 1
    return total % modulus


def run(base, J):
    h, n, r, k = [base[t] for t in ('h', 'n', 'r', 'k')]
    C, b = substitution(h, J)
    prec = max(2048, 4 * base['V'] + 4 * J * J + 512)
    ordinary = residue(3, 1, 1, h, prec + J + 3 * h + 16)
    transformed = C * ordinary + b
    require(
        int(transformed.denominator) % 2 == 1,
        'defect:48: int(transformed.denominator) % 2 == 1',
    )
    target = (
        int(transformed.numerator)
        * pow(int(transformed.denominator), -1, 1 << prec)
        % (1 << prec)
    )
    require(
        target == defect_residue(h, J, prec),
        'defect:50: target == defect_residue(h, J, prec)',
    )
    raw = []
    for row in base['hnf']:
        raw.append(
            [
                C * row[0] - b * row[1],
                fmpq(row[1]),
                C * row[2] - b * row[3],
                fmpq(row[3]),
            ]
        )
    scaled = [[0] * 4 for row in raw]
    V = []
    normalizations = []
    for start in (0, 2):
        den = lcm(*(int(row[j].denominator) for row in raw for j in (start, start + 1)))
        ints = [[int(row[j] * den) for j in (start, start + 1)] for row in raw]
        content = gcd(*(x for row in ints for x in row))
        normalizations.append([str(den), str(content)])
        ints = [[x // content for x in row] for row in ints]
        for dst, src in zip(scaled, ints, strict=True):
            dst[start : start + 2] = src
        evaluations = [(a + b * target) % (1 << prec) for a, b in ints]
        require(any(evaluations), 'defect:66: any(evaluations)')
        v = min(((e & -e).bit_length() - 1 for e in evaluations if e))
        require(
            v == base['V'] + val2(C * fmpq(den, content)),
            "defect:68: v == base['V'] + val2(C * fmpq(den, content))",
        )
        V.append(v)
    common = max(V)
    for row in scaled:
        for j in range(4):
            row[j] *= 1 << common - V[j // 2]
    A = fmpz_mat(scaled)
    hn, u = A.hnf(transform=True)
    require(
        u * A == hn and abs(exact_det(u)) == 1 and (hn.det() != 0),
        'defect:76: u * A == hn and abs(exact_det(u)) == 1 and (hn.det() != 0)',
    )
    red, t = hn.lll(transform=True)
    require(
        t * hn == red and abs(exact_det(t)) == 1,
        'defect:78: t * hn == red and abs(exact_det(t)) == 1',
    )
    rows = [[int(red[i, j]) for j in range(4)] for i in range(4)]
    candidates = rows[:]
    for i in range(4):
        for j in range(i):
            for sign in (-1, 1):
                candidates.append([rows[i][s] + sign * rows[j][s] for s in range(4)])
    escaping = [z for z in candidates if z[0] * z[3] != z[1] * z[2]]
    require(escaping, 'defect:86: escaping')
    best = min(escaping, key=lambda z: sum(map(abs, z)))
    for row in rows:
        require(
            (row[0] + row[1] * target) % (1 << common) == 0,
            'defect:89: (row[0] + row[1] * target) % (1 << common) == 0',
        )
        require(
            (row[2] + row[3] * target) % (1 << common) == 0,
            'defect:90: (row[2] + row[3] * target) % (1 << common) == 0',
        )
    H = sum(map(abs, best)).bit_length()
    return dict(
        h=h,
        n=n,
        r=r,
        k=k,
        J=J,
        V=common,
        H=H,
        margin=common - H,
        certificate=best,
        C=str(C),
        b=str(b),
        normalizations=normalizations,
        basis_heights=[sum(map(abs, z)).bit_length() for z in rows],
        index_bits=abs(int(hn.det())).bit_length(),
        hnf=[[int(hn[i, j]) for j in range(4)] for i in range(4)],
    )
