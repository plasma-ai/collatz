"""Exact parity/rank and two-prime determinant first tests. Finite checks only."""

from checks import CHECKER, require, write_output
import json
import math
import random
from itertools import product
from pathlib import Path
from flint import fmpz_mat
from lattices import rank_mod, vp
from rows import make_rows


def local_check(n, bits):
    m, ell = (9 * n, n // 2)
    start = m - n + 2
    eps = lambda j: bits[j - start] if start <= j < start + len(bits) else 0
    rows, es, hi, lo, phi = make_rows(n, eps, last=n + 2)
    for i in range(n + 1):
        for j in range(n + 1):
            if 0 <= i + 1 <= n and j + 1 <= n:
                require(
                    es[i][j] - es[i][i] == es[i + 1][j + 1] - es[i + 1][i + 1],
                    'es[i][j] - es[i][i] == es[i + 1][j + 1] - es[i + 1][i + 1]',
                )
    gamma = eps(m + 1)
    cols = list(range(gamma, gamma + ell + 1))
    require(cols[-1] <= n - 1, 'cols[-1] <= n - 1')
    minor0 = fmpz_mat([[r[j] for j in cols] for r in rows[: ell + 1]])
    require(int(minor0.det()) % 2, 'int(minor0.det()) % 2')
    w = eps(m + 2)
    cols1 = list(range(w, w + ell + 1))
    minor1 = fmpz_mat([[r[j] for j in cols1] for r in rows[1 : ell + 2]])
    require(int(minor1.det()) % 2, 'int(minor1.det()) % 2')
    require(
        rank_mod(rows[1 : ell + 1], 2) == ell, 'rank_mod(rows[1:ell + 1], 2) == ell'
    )
    require(
        rank_mod([r[:n] for r in rows[: ell + 1]], 2) == ell + 1,
        'rank_mod([r[:n] for r in rows[:ell + 1]], 2) == ell + 1',
    )
    require(rank_mod(rows[1 : ell + 1], 3) <= 2, 'rank_mod(rows[1:ell + 1], 3) <= 2')
    require(
        all((phi[k + 1] > phi[k] for k in range(1, len(phi) - 1))),
        'all((phi[k + 1] > phi[k] for k in range(1, len(phi) - 1)))',
    )
    require(
        all((phi[k + 1] - phi[k] == 3 * m + 10 for k in range(1, n - 1))),
        'all((phi[k + 1] - phi[k] == 3 * m + 10 for k in range(1, n - 1)))',
    )
    return 1


def cramer_test(n, eps, label):
    ell, m = (n // 2, 9 * n)
    rows, _, _, _, phi = make_rows(n, eps, first=1, last=ell + 1)
    w = eps(m + 2)
    cols = list(range(w, w + ell + 1))
    a = rows[:ell]
    cs = [
        (-1) ** j
        * int(fmpz_mat([[r[c] for k, c in enumerate(cols) if k != j] for r in a]).det())
        for j in range(ell + 1)
    ]
    g = math.gcd(*cs)
    cs = [x // g for x in cs]
    require(
        all((sum((r[c] * x for c, x in zip(cols, cs))) == 0 for r in a)),
        'all((sum((r[c] * x for c, x in zip(cols, cs))) == 0 for r in a))',
    )
    require(
        sum((rows[ell][c] * x for c, x in zip(cols, cs))) % 2,
        'sum((rows[ell][c] * x for c, x in zip(cols, cs))) % 2',
    )
    bits = max((abs(x).bit_length() for x in cs))
    Dexp = m * m + n * n + 8 * m + n
    V = 3 * m * (m + 2 * ell + 1) // 2 + 10 * (m + ell + 1)
    D = 3**Dexp
    H = max((abs(x) for x in cs))
    return dict(
        n=n,
        label=label,
        coefficient_bits=bits,
        bits_over_n2=bits / n**2,
        generic_margin_bits=V - D.bit_length() - bits - 2,
        exact_phi_margin_bits=phi[ell] - D.bit_length() - bits - 2,
        height_above_threshold=H * 3 ** (82 * n * n) > 2 ** (135 * n * n),
        minor_gcd_v3=vp(g, 3),
    )


def main():
    out = {'complete': [], 'cramer': []}
    for n in (4, 6, 8):
        length = n + n // 2 + 1
        count = 0
        for bits in product((0, 1), repeat=length):
            count += local_check(n, bits)
        result = dict(
            n=n,
            profiles=count,
            first_bit=9 * n - n + 2,
            last_bit=9 * n + n // 2 + 2,
            failures=0,
        )
        out['complete'].append(result)
        print(result, flush=True)
    for n in (24, 32, 48, 64, 72, 80):
        r = cramer_test(n, lambda j: j.bit_count() % 2, 'digit_parity')
        out['cramer'].append(r)
        print(r, flush=True)
        write_output('ranks', out)


if __name__ == '__main__':
    main()
    raise SystemExit(CHECKER.finish())
