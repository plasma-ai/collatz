"""Exact rational and signed controls and dyadic component tests."""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path

from common import require

OUT = Path(__file__).resolve().parents[1] / 'output'


def rational_controls():
    # Period 1100 fixes 5/7, while the transported integer T_7 cycle is
    # 5,11,20,10. The word polynomial 7M-5 has an inadmissible integer root
    # but an admissible positive rational root. Thus the guards differ.
    cycle = [Fraction(5, 7), Fraction(11, 7), Fraction(20, 7), Fraction(10, 7)]
    for x, next_x in zip(cycle, cycle[1:] + cycle[:1]):
        require(
            ((3 * x + 1) / 2 if x.numerator & 1 else x / 2) == next_x,
            '((3*x+1)/2 if x.numerator&1 else x/2)==next_x',
        )
    require(7 * cycle[0] - 5 == 0, '7*cycle[0]-5==0')
    require(all(7 * M - 5 for M in range(1, 100)), 'all(7*M-5 for M in range(1,100))')
    # Integer residue lifting and compression bound for finitely many odd s.
    counts = []
    for s in (1, 3, 7, 11):
        for k in range(1, 11):
            seen = set()
            for start in range(1, 2**k + 1):
                x = start
                word = ones = 0
                for j in range(k):
                    bit = x & 1
                    word |= bit << j
                    ones += bit
                    x = (3 * x + s) // 2 if bit else x // 2
                require(word not in seen, 'word not in seen')
                seen.add(word)
                require(
                    x <= 3**ones + s * (Fraction(3, 2) ** ones - 1),
                    'x <= 3**ones+s*(Fraction(3,2)**ones-1)',
                )
                require(x < (s + 1) * 3**ones, 'x < (s+1)*3**ones')
            counts.append(dict(s=s, k=k, residues=len(seen)))
    return sum(row['residues'] for row in counts)


def signed_controls():
    steps = 0
    for a, eta, cycle in ((3, -1, [5, 7, 10]), (5, 1, [13, 33, 83, 208, 104, 52, 26])):
        for x, next_x in zip(cycle, cycle[1:] + cycle[:1]):
            y = (a - 2) * x + eta
            require(
                ((a * x + eta) // 2 if x & 1 else x // 2) == next_x,
                '((a*x+eta)//2 if x&1 else x//2)==next_x',
            )
            require(
                ((a * y) // 2 if x & 1 else (y + eta) // 2) == (a - 2) * next_x + eta,
                '((a*y)//2 if x&1 else (y+eta)//2)==(a-2)*next_x+eta',
            )
            if a == 5:
                require(y % 3 == 1, 'y%3==1')
            steps += 1
    u = [629, -963, 295, 195]
    deposits = [1, 3, 7, 1]
    depths = [3, 1, 1, 1]
    aa = [Fraction(1, 8), Fraction(27, 32), Fraction(81, 256), Fraction(243, 4096)]
    bb = [Fraction(1, 8), Fraction(35, 32), Fraction(201, 256), Fraction(2395, 4096)]
    require(
        sum(ui * di for ui, di in zip(u, deposits)) == 0,
        'sum(ui*di for ui,di in zip(u,deposits))==0',
    )
    A = sum(ui * 3 ** (di - 1) * ai for ui, di, ai in zip(u, depths, aa))
    B = sum(ui * 3 ** (di - 1) * bi for ui, di, bi in zip(u, depths, bb))
    require(
        (A, B) == (Fraction(9, 4096), Fraction(-63, 4096)),
        '(A,B)==(Fraction(9,4096),Fraction(-63,4096))',
    )
    require(7 * A + B == 0, '7*A+B==0')
    return dict(cycle_steps=steps, original_seed_seven_root='9(M-7)/4096')


def hybrid_jets():
    # G(R,z)=sum epsilon_n R^(n(n+1)/2)z^n. Verify both branches and
    # the B-way identity, then the finite modular jet-relation first test.
    def eps(k):
        return 1 - 2 * (k.bit_count() & 1)

    p = 1000003
    R = 2 * pow(3, -1, p) % p
    coefficient_checks = 0
    ranks = []
    for B in (2, 4, 8):
        for n in range(64):
            for j in range(B):
                require(eps(B * n + j) == eps(n) * eps(j), 'eps(B*n+j)==eps(n)*eps(j)')
                require(
                    (B * n + j) * (B * n + j + 1) // 2
                    == B * B * n * (n + 1) // 2
                    + (B * j + B * (1 - B) // 2) * n
                    + j * (j + 1) // 2,
                    '(B*n+j)*(B*n+j+1)//2 == B*B*n*(n+1)//2 + (B*j+B*(1-B)//2)*n+j*(j+1)//2',
                )
                coefficient_checks += 1
        for J in (0, 1, 2):
            # Component F_j(w)=sum epsilon_n R^(B^2 n(n+1)/2+B j n) w^n.
            # Each derivative is (w*d/dw)^k. Seek degree<=1 polynomial
            # coefficients plus a degree<=1 rational-head polynomial.
            cols = [(j, k, h) for j in range(B) for k in range(J + 1) for h in (0, 1)]
            matrix = []
            for n in range(2, len(cols) + 42):
                row = []
                for j, k, h in cols:
                    m = n - h
                    row.append(
                        eps(m)
                        * pow(m, k, p)
                        * pow(R, B * B * m * (m + 1) // 2 + B * j * m, p)
                        % p
                    )
                matrix.append(row)
            rank = modrank(matrix, p)
            require(rank == len(cols), 'rank==len(cols)')
            ranks.append(
                dict(B=B, J=J, polynomial_degree=1, rank=rank, columns=len(cols))
            )
    return ranks


def modrank(matrix, p):
    a = [row[:] for row in matrix]
    row = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(row, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[row], a[pivot] = a[pivot], a[row]
        inv = pow(a[row][col], -1, p)
        a[row] = [x * inv % p for x in a[row]]
        for i in range(row + 1, len(a)):
            factor = a[i][col]
            if factor:
                a[i] = [(x - factor * y) % p for x, y in zip(a[i], a[row])]
        row += 1
    return row
