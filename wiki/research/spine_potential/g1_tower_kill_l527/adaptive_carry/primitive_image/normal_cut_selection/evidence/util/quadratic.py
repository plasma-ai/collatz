"""Exact full-prefix checks and repairs for the quadratic ladder.

Exact form coefficients, gcds, parity residues and valuation are checked with optimization-immune failures.
Logarithms only display the finite margins.  No universal bound is fitted.
"""

from __future__ import annotations

import sys
from pathlib import Path

from common import require
from flint import fmpq, fmpq_mat

UTIL = Path(__file__).resolve().parents[3] / 'automatic_interpolation/evidence/util'
sys.path.insert(0, str(UTIL))
import coupled
import forms
import verify_forms

OUT = Path(__file__).resolve().parents[1] / 'output'
q = fmpq(2, 3)
quad = [4 + i * i for i in range(500)]


def coefficients(d, n, count):
    K = forms.clocks(d, n, count)
    return [2**k * q ** K[k] for k in range(count)]


def local_form(d, n, N, L):
    e = coefficients(d, n, L + N + 40)
    M = fmpq_mat(
        [
            [e[k - i] if k >= i else fmpq(0) for i in range(1, N + 1)]
            for k in range(L + 1, L + N + 1)
        ]
    )
    rhs = fmpq_mat([[-e[k]] for k in range(L + 1, L + N + 1)])
    sol = M.solve(rhs) if N else None
    b = [fmpq(1)] + [sol[i, 0] for i in range(N)]
    for k in range(L + 1, L + N + 1):
        require(
            sum((b[i] * e[k - i] for i in range(min(k, N) + 1)), fmpq(0)) == 0,
            'sum((b[i]*e[k-i] for i in range(min(k,N)+1)),fmpq(0)) == 0',
        )
    a = [
        sum((b[i] * e[k - i] for i in range(min(k, N) + 1)), fmpq(0))
        for k in range(L + 1)
    ]
    U, V, den, content = coupled.primitive(sum(b, fmpq(0)), -sum(a, fmpq(0)))
    K = forms.clocks(d, n, L + N + 40)
    prec = K[L + N + 10] + L + N + 10
    alpha = coupled.fast_residue(K, 1, prec)
    r = (U * alpha + V) % (1 << prec)
    require(r, 'r')
    val = forms.v2(r)
    A, B, global_content, charge = verify_forms.original_pair(d, n, U, V)
    global_v = val + charge - forms.v2(global_content)
    source = verify_forms.original_seed(d, global_v + 1)
    require(
        forms.v2((A * source + B) % (1 << (global_v + 1))) == global_v,
        'forms.v2((A*source+B) % (1 << (global_v+1))) == global_v',
    )
    height = abs(A) + abs(B)
    row = dict(
        anchor=n,
        depth=d[n],
        N=N,
        L=L,
        local_val=val,
        local_margin=val - forms.lg(abs(U) + abs(V)),
        valuation=global_v,
        height_bits=height.bit_length(),
        surplus=global_v - forms.lg(height),
        full_content_hex=hex(global_content),
        positive_integer_root=A != 0 and -B % A == 0 and -B // A > 0,
        root_sign=0 if B == 0 else (-1 if A * B > 0 else 1),
        U_hex=hex(U),
        V_hex=hex(V),
        A_hex=hex(A),
        B_hex=hex(B),
    )
    return row, b, e


def check_tail_reduction():
    # First reconstruct alpha from direct shortcut-x composition of a suffix.
    tail_cases = identity_checks = 0
    for g in (1, 2, 3):
        for c in (1, 4):
            d = [c + i * i for i in range(100)]
            for n in (0, 1, 4, 8, 12):
                precision = 1200
                modulus = 1 << precision
                s = t = C = 0
                for h in d[n:]:
                    three = pow(3, h, modulus)
                    C = (three * C + ((three - (1 << h)) << t)) % modulus
                    s += h
                    t += h + g
                    if t >= precision:
                        break
                seed = -C * pow(pow(3, s, modulus), -1, modulus) % modulus
                require((seed + 1) % (1 << d[n]) == 0, '(seed+1) % (1 << d[n]) == 0')
                bank = (seed + 1) >> d[n]
                useful = precision - d[n]
                km = forms.clocks(d, n, 80)
                alpha = coupled.fast_residue(km, g, useful)
                mod2 = 1 << useful
                require(
                    (3 ** d[n] * bank + (2**g - 1) * alpha) % mod2 == 0,
                    '(3 ** d[n] * bank+(2**g-1)*alpha) % mod2 == 0',
                )
                tail_cases += 1
                # Cubic-tail identity as coefficients, not just one residue.
                S = lambda k: k * (k + 1) * (2 * k + 1) // 6
                for k in range(20):
                    require(
                        km[k] == c * k + S(n + k) - S(n), 'km[k] == c*k+S(n+k)-S(n)'
                    )
                    require(
                        km[k] == S(k) + n * k * k + (c + n * (n + 1)) * k,
                        'km[k] == S(k)+n*k*k+(c+n*(n+1))*k',
                    )
                    identity_checks += 2
    # Full positional scores, excluding a right-hand boundary where a future
    # anchor could be missed. The analytic proof establishes the infinite case.
    d = quad[:100]
    clock = 0
    starts = []
    scores = []
    depths = []
    for h in d:
        starts.append(clock)
        for r in range(h):
            depths.append(h - r)
            scores.append(3 * (h - r) - 2 * (clock + r))
        depths.append(0)
        scores.append(-2 * (clock + h))
        clock += h + 1
    future = -(10**20)
    pd = [False] * len(scores)
    for t in range(len(scores) - 1, -1, -1):
        future = max(future, scores[t])
        pd[t] = scores[t] == future
    count = 0
    for i in range(10, 90):
        for r in range(d[i]):
            expected = 5 * (d[i] - r) >= 3 * d[i + 1] - 2
            require(pd[starts[i] + r] == expected, 'pd[starts[i]+r]==expected')
            count += 1
        require(not pd[starts[i] + d[i]], 'not pd[starts[i]+d[i]]')
    return dict(
        tail_cases=tail_cases,
        coefficient_identity_checks=identity_checks,
        pd_positions=count,
    )


def chain_test():
    out = []
    # r consecutive tail functions. A common denominator degree N with
    # cancellation k=N+1..2N-r+1 supplies exactly the scalar row interval
    # N+1..2N, after duplicate rows have been identified.
    for n in (6, 8, 10, 12):
        for N in (1, 2, 3, 4):
            row, b, e = local_form(quad, n, N, N)
            for count in (2, 3):
                end = 2 * N - count + 1
                if end < N + 1:
                    out.append(
                        dict(
                            anchor=n,
                            N=N,
                            components=count,
                            standing='no positive equal-order cancellation at this degree',
                        )
                    )
                    continue
                matrix = []
                rhs = []
                for j in range(count):
                    for k in range(N + 1, end + 1):
                        matrix.append([e[k - i + j] / e[j] for i in range(1, N + 1)])
                        rhs.append(-e[k + j] / e[j])
                        require(
                            sum(
                                (b[i] * e[k - i + j] / e[j] for i in range(N + 1)),
                                fmpq(0),
                            )
                            == 0,
                            'sum((b[i]*e[k-i+j]/e[j] for i in range(N+1)),fmpq(0)) == 0',
                        )
                # Rescaling rows by e[j] exhibits exactly N unique scalar rows.
                distinct = sorted(
                    set(k + j for j in range(count) for k in range(N + 1, end + 1))
                )
                require(
                    distinct == list(range(N + 1, 2 * N + 1)),
                    'distinct==list(range(N+1,2*N+1))',
                )
                require(fmpq_mat(matrix).rank() == N, 'fmpq_mat(matrix).rank()==N')
                out.append(
                    dict(
                        anchor=n,
                        N=N,
                        components=count,
                        rows=len(matrix),
                        rank=N,
                        scalar_pair_identical=True,
                        original_surplus=row['surplus'],
                    )
                )
    return out


def two_place(row):
    # Exact partial sum and rigorous real tail interval. Successive ratios
    # 2*q^d decrease, so tail <= first omitted term/(1-next ratio).
    n = row['anchor']
    U = int(row['U_hex'], 16)
    V = int(row['V_hex'], 16)
    e = coefficients(quad, n, 25)
    total = sum(e[:24], fmpq(0))
    ratio = 2 * q ** quad[n + 25]
    tail_bound = e[24] / (1 - ratio)
    error = U * total + V
    lower = abs(error) - abs(U) * tail_bound
    upper = abs(error) + abs(U) * tail_bound
    require(lower > 0, 'lower>0')

    def lgq(x):
        return forms.lg(int(x.numerator)) - forms.lg(int(x.denominator))

    return dict(
        anchor=n,
        N=row['N'],
        L=row['L'],
        lower_num_den_hex=[hex(int(lower.numerator)), hex(int(lower.denominator))],
        upper_num_den_hex=[hex(int(upper.numerator)), hex(int(upper.denominator))],
        real_error_log2_interval=[lgq(lower), lgq(upper)],
        product_log2_interval=[
            lgq(lower) - row['local_val'],
            lgq(upper) - row['local_val'],
        ],
        original_surplus=row['surplus'],
    )
