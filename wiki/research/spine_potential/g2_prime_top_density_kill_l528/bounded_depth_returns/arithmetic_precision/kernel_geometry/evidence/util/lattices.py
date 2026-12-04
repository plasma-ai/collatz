"""Exact first tests for the lattice mechanisms for the auxiliary kernel. Finite scope only."""

from checks import CHECKER, require, write_output
import json
import math
import random
import sys
import time
from pathlib import Path
from flint import fmpz_mat
from rows import build, window


def vp(x, p):
    x = abs(int(x))
    if not x:
        return None
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def rank_mod(rows, p):
    a = [[int(x) % p for x in r] for r in rows]
    r = 0
    for j in range(len(a[0])):
        pivot = next((k for k in range(r, len(a)) if a[k][j]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = (a[pivot], a[r])
        inv = pow(a[r][j], -1, p)
        a[r] = [x * inv % p for x in a[r]]
        for k in range(len(a)):
            if k != r:
                t = a[k][j]
                a[k] = [(x - t * y) % p for x, y in zip(a[k], a[r])]
        r += 1
        if r == len(a):
            break
    return r


def basis_and_content(rows):
    a = fmpz_mat(rows)
    ell, n1 = (a.nrows(), a.ncols())
    penalty = 2 ** (max((abs(v).bit_length() for r in rows for v in r)) + 8 * n1 + 40)
    embedding = fmpz_mat(
        [
            [int(j == k) for k in range(n1)]
            + [penalty * rows[i][j] for i in range(ell)]
            for j in range(n1)
        ]
    )
    red, tr = embedding.lll(transform=True)
    require(
        red == tr * embedding and abs(int(tr.det())) == 1,
        'red == tr * embedding and abs(int(tr.det())) == 1',
    )
    zero_rows = [i for i in range(n1) if all((not red[i, n1 + j] for j in range(ell)))]
    require(len(zero_rows) == n1 - ell, 'len(zero_rows) == n1 - ell')
    b = fmpz_mat([[red[i, j] for j in range(n1)] for i in zero_rows])
    require(
        a * b.transpose() == fmpz_mat(ell, n1 - ell),
        'a * b.transpose() == fmpz_mat(ell, n1 - ell)',
    )
    gram_a = int((a * a.transpose()).det())
    gram_b = int((b * b.transpose()).det())
    require(gram_a % gram_b == 0, 'gram_a % gram_b == 0')
    g = math.isqrt(gram_a // gram_b)
    require(gram_a == g * g * gram_b, 'gram_a == g * g * gram_b')
    return (b.tolist(), g, gram_a, gram_b)


def describe_basis(rows, target):
    b, g, ga, gb = basis_and_content(rows)
    bits = [max((abs(int(x)).bit_length() for x in v)) for v in b]
    evaluations = [sum((int(x) * y for x, y in zip(v, target))) for v in b]
    odd = [z for z, a in zip(bits, evaluations) if a % 2]
    require(odd, 'odd')
    return dict(
        d=len(b),
        min_bits=min(bits),
        max_bits=max(bits),
        best_odd_bits=min(odd),
        min_target_v2=min((vp(a, 2) for a in evaluations if a)),
        gcd_bits=g.bit_length(),
        gcd_v3=vp(g, 3),
        gcd_prime_to_3_bits=(g // 3 ** vp(g, 3)).bit_length(),
        row_covol_bits=math.log2(ga) / 2,
        kernel_covol_bits=math.log2(gb) / 2,
        g=g,
    )


def one(n, eps, name):
    ell, m, exps, rows, phi = build(n, eps, extra=n + 4)
    a = rows[:ell]
    w, f = window(n, eps)
    dwin = abs(int(fmpz_mat([[r[j] for j in w] for r in a]).det()))
    res = describe_basis(a, rows[ell])
    g = res.pop('g')
    res.update(
        n=n,
        label=name,
        rank_mod3=rank_mod(a, 3),
        window_v3=vp(dwin, 3),
        window_bits=dwin.bit_length(),
    )
    if g // 3 ** vp(g, 3) < 10**10:
        res['gcd_prime_to_3'] = g // 3 ** vp(g, 3)
    res['restricted'] = []
    for N in sorted({ell, 3 * n // 4, n - 1}):
        if N < f:
            continue
        z = describe_basis([r[: N + 1] for r in a], rows[ell][: N + 1])
        z.pop('g')
        z.update(N=N)
        res['restricted'].append(z)
    require(
        all((phi[i + 1] > phi[i] for i in range(len(phi) - 1))),
        'all((phi[i + 1] > phi[i] for i in range(len(phi) - 1)))',
    )
    res['phi_step_near'] = sorted(set((phi[i + 1] - phi[i] for i in range(n - 2))))
    return res


def main():
    rng = random.Random(111017)
    out = []
    ns = list(map(int, sys.argv[1:])) or [4, 6, 8, 12, 16, 20, 24, 32]
    for n in ns:
        table = [rng.randrange(2) for _ in range(12 * n + 100)]
        profiles = [
            ('zero', lambda j: 0),
            ('one', lambda j: 1),
            ('digit_parity', lambda j: j.bit_count() % 2),
            ('random', lambda j: table[j]),
        ]
        for name, eps in profiles:
            start = time.monotonic()
            r = one(n, eps, name)
            r['seconds'] = round(time.monotonic() - start, 3)
            if name == 'random':
                r['local_bits'] = table[9 * n - n + 2 : 9 * n + n // 2 + 3]
            out.append(r)
            print(json.dumps(r), flush=True)
            write_output('lattices', out)


if __name__ == '__main__':
    main()
    raise SystemExit(CHECKER.finish())
