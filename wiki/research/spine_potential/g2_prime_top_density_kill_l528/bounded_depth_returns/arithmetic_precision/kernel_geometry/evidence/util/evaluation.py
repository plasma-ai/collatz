"""Check the actual rational evaluation map and its division kernel, exactly."""

from checks import CHECKER, require, write_output
import json
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from flint import fmpq_mat, fmpz_mat
from rows import make_rows
from lattices import basis_and_content

q, t = (Q(8, 9), Q(1024, 2187))


def run(n, bits):
    m, ell = (9 * n, n // 2)
    start = m - n + 2
    eps = lambda j: bits[j - start] if start <= j < start + len(bits) else 0
    ds = [0]
    for k in range(m + ell + 3):
        ds.append(ds[-1] + eps(k + 2))
    es = [k * (k - 1) // 2 + v for k, v in enumerate(ds)]
    rows, _, _, _, _ = make_rows(n, eps, first=0, last=ell)
    r = m - n
    tails = [Q(0)]
    for k in range(r + 1, m + 1):
        tails.append(tails[-1] + q ** (es[k] - es[r]) * t ** (k - r))
    qr = [(q**m * t) ** j for j in range(n + 1)]
    pr = [qr[j] * tails[n - j] for j in range(n + 1)]
    ar = rows[1:]
    M = fmpq_mat([[str(x) for x in row] for row in ar + [pr, qr]])
    require(M.rank() == ell + 2, 'M.rank() == ell + 2')
    small = [row[:n] for row in rows]
    basis, _, _, _ = basis_and_content(small)
    require(len(basis) == n - ell - 1, 'len(basis) == n - ell - 1')
    aa, bb = (3 ** (2 * m + 7), 2 ** (3 * m + 10))
    for y in basis:
        y = [int(v) for v in y]
        x = [0] * (n + 1)
        for j, v in enumerate(y):
            x[j] -= bb * v
            x[j + 1] += aa * v
        require(
            all((sum((a * b for a, b in zip(row, x))) == 0 for row in ar)),
            'all((sum((a * b for a, b in zip(row, x))) == 0 for row in ar))',
        )
        require(
            sum((a * b for a, b in zip(pr, x))) == 0,
            'sum((a * b for a, b in zip(pr, x))) == 0',
        )
        require(
            sum((a * b for a, b in zip(qr, x))) == 0,
            'sum((a * b for a, b in zip(qr, x))) == 0',
        )
    return 1


def main():
    out = []
    for n in (4, 6):
        count = 0
        for bits in product((0, 1), repeat=n + n // 2):
            count += run(n, bits)
        out.append(
            dict(
                n=n,
                complete_profiles=count,
                evaluated_rank=2,
                evaluation_kernel_dimension=n - n // 2 - 1,
                failures=0,
            )
        )
        print(out[-1], flush=True)
    write_output('evaluation', out)


if __name__ == '__main__':
    main()
    raise SystemExit(CHECKER.finish())
