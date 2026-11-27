"""Weighted congruence modules and certified finite-jet saturation."""

from __future__ import annotations

import math
from fractions import Fraction
from typing import Any

import flint

from . import common as arith, sections


def weighted_window(family: Any, L: Any, M: Any, target: Any = None) -> Any:
    """Reconstruct and check weighted window."""
    f = arith.word(4 * max(M, target or 0) + 500, family)
    E = arith.even_counts(f, M + 1)
    original_T = M + 1 + arith.sigma_two(E, M - L)
    T = target if target is not None else original_T
    size = T + L + 1
    fl = [f.get(n, 0) for n in range(size)]
    fsq = list(map(int, (flint.fmpz_poly(fl) ** 2).coeffs()))
    fsq = (fsq + [0] * size)[:size]
    polynomials = []
    evalpairs = []
    for i in range(L + 1):
        polynomial = [fl[n - i] if n >= i else 0 for n in range(size)]
        polynomials.append(polynomial)
        evalpairs.append(
            [2**i * 3 ** (L - i), arith.evaluate(arith.sparse(polynomial[: L + 1]), L)]
        )
    for i in range(L):
        polynomial = [
            (-2 * fsq[n - i] if n >= i else 0) + (3 * fsq[n - i - 1] if n > i else 0)
            for n in range(size)
        ]
        polynomials.append(polynomial)
        evalpairs.append([0, arith.evaluate(arith.sparse(polynomial[: L + 1]), L)])
    d = len(polynomials)
    equations, moduli, exponents = ([], [], [])
    for n in range(L + 1, T):
        modulus = 1 << T - n
        values = [p[n] for p in polynomials]
        common = math.gcd(modulus, *values)
        modulus //= common
        if modulus == 1:
            continue
        values = [x // common % modulus for x in values]
        equations.append(values)
        moduli.append(modulus)
        exponents.append(n)
    q = len(equations)
    rows = [[equations[j][i] for j in range(q)] for i in range(d)]
    rows += [[-moduli[i] if i == j else 0 for j in range(q)] for i in range(q)]
    A = flint.fmpz_mat(rows)
    H, U = A.hnf(transform=True)
    if H != U * A:
        raise AssertionError('HNF transform')
    K = [
        list(map(int, U.tolist()[i][:d]))
        for i, row in enumerate(H.tolist())
        if not any(row)
    ]
    if len(K) != d or flint.fmpz_mat(K).rank() != d:
        raise AssertionError('wrong weighted congruence module rank')
    for vector in K:
        for values, modulus in zip(equations, moduli):
            if sum((x * y for x, y in zip(vector, values))) % modulus:
                raise AssertionError('coefficient congruence failed')
    pairs = flint.fmpz_mat(K) * flint.fmpz_mat(evalpairs)
    basis = arith.hnf(pairs.tolist())
    new = arith.image_summary(f, L, M, basis)
    oldK = sections.full_kernel(f, L, M)
    oldbasis, _ = sections.evaluate_kernel(oldK, f, L, M)
    if original_T >= T and any(not arith.in_lattice(row, basis) for row in oldbasis):
        raise AssertionError('exact cancellation module not included')
    old = arith.image_summary(f, L, M, oldbasis)
    result = {
        'family': family,
        'L': L,
        'M': M,
        'T': T,
        'coefficients': d,
        'congruences': q,
        'old_basis': oldbasis,
        'weighted_basis': basis,
        'old_v': old['v'],
        'new_v': new['v'],
        'old_Q_bits': old['exact_best_Q_bits'],
        'new_Q_bits': new['exact_best_Q_bits'] + T - original_T,
        'new_delta': new['delta'],
        'new_odd_index': new['odd_index'],
        'new_common_power': new['common_power'],
        'new_cyclic_precision': new['cyclic_precision'],
        'new_witness': new['image_witness'],
        'full_relation_rank': d,
        'modulus_exponents': [m.bit_length() - 1 for m in moduli],
    }
    return result


def dyadic_smith(rows: Any, precision: Any) -> Any:
    """Smith valuations using only reversible operations modulo 2^precision."""
    modulus = 1 << precision
    mask = modulus - 1
    A = [[int(x) & mask for x in row] for row in rows]
    m, n = (len(A), len(A[0]))
    values = []
    for k in range(min(m, n)):
        best = None
        for i in range(k, m):
            for j in range(k, n):
                x = A[i][j]
                if x:
                    v = (x & -x).bit_length() - 1
                    if best is None or v < best[0]:
                        best = (v, i, j)
        if best is None:
            break
        v, i, j = best
        A[k], A[i] = (A[i], A[k])
        for row in A:
            row[k], row[j] = (row[j], row[k])
        unit = A[k][k] >> v
        inverse = pow(unit, -1, modulus)
        A[k] = [x * inverse & mask for x in A[k]]
        if A[k][k] != 1 << v:
            raise AssertionError('dyadic pivot normalization')
        for i in range(k + 1, m):
            if A[i][k] % (1 << v):
                raise AssertionError('pivot does not divide column')
            multiplier = A[i][k] >> v
            if multiplier:
                for j in range(k, n):
                    A[i][j] = A[i][j] - multiplier * A[k][j] & mask
            if A[i][k]:
                raise AssertionError('dyadic row elimination')
        for j in range(k + 1, n):
            if A[k][j] % (1 << v):
                raise AssertionError('pivot does not divide row')
            A[k][j] = 0
        values.append(v)
    if values != sorted(values):
        raise AssertionError('Smith valuations not ordered')
    return values


def test_dyadic() -> Any:
    """Reconstruct and check test dyadic."""
    count = 0
    for m in range(2, 8):
        for n in range(2, 8):
            for seed in (1, 7):
                rows = [
                    [
                        ((i + 2) * (j + 3) * seed + i * i - 3 * j * j + 5) ** 2
                        * 2 ** ((i + 2 * j + seed) % 7)
                        for j in range(n)
                    ]
                    for i in range(m)
                ]
                S = flint.fmpz_mat(rows).snf()
                exact = [arith.v2(int(S[i, i])) for i in range(min(m, n)) if S[i, i]]
                got = dyadic_smith(rows, 64)
                if exact != got:
                    raise AssertionError(
                        ('dyadic Smith mismatch', m, n, seed, exact, got)
                    )
                count += 1
    return count


def saturation(family: Any, L: Any, M: Any) -> Any:
    """Reconstruct and check saturation."""
    N = 4 * L + 32
    f = arith.word(N + 1, family)
    fl = [f.get(i, 0) for i in range(N + 1)]
    fsq = list(map(int, (flint.fmpz_poly(fl) ** 2).coeffs()))
    fsq = (fsq + [0] * (N + 1))[: N + 1]
    rows = []
    for n in range(L + 1, N + 1):
        row = [fl[n - i] for i in range(L + 1)]
        row += [-2 * fsq[n - i] + 3 * fsq[n - i - 1] for i in range(L)]
        rows.append([2**n * x for x in row])
    vals = dyadic_smith(rows, N + 2)
    rank = len(vals)
    if rank != 2 * L + 1:
        raise AssertionError(
            ('weighted map not injective at tested jet', family, L, rank)
        )
    kappa = max(vals)
    if kappa > N + 1:
        raise AssertionError(('jet not yet certified complete', family, L, N, kappa))
    current = weighted_window(family, L, M, kappa)
    nxt = weighted_window(family, L, M, kappa + 1)
    sat = arith.odd_saturation(current['weighted_basis'])
    sat_next = arith.odd_saturation(nxt['weighted_basis'])
    if sat_next != [[2 * x for x in row] for row in sat]:
        raise AssertionError('predicted image homothety failed')
    if sections.exact_q(current['new_witness'], current['T']) != sections.exact_q(
        nxt['new_witness'], nxt['T']
    ):
        raise AssertionError('primitive quotient should plateau')
    result = {
        'family': family,
        'L': L,
        'M_reference': M,
        'jet_endpoint': N,
        'rank': rank,
        'kappa': kappa,
        'smith_v2': vals,
        'plateau_Q_bits': current['new_Q_bits'],
        'plateau_image_odd_saturation': sat,
        'at_kappa': current,
        'at_kappa_plus_one': nxt,
    }
    return result


def cycle(p: Any, e: Any, x0: Any) -> Any:
    """Reconstruct and check cycle."""
    x, seen, bits = (x0, set(), [])
    while x not in seen:
        seen.add(x)
        bits.append(x & 1)
        x = (p * x + e) // 2 if x & 1 else x // 2
    if x != x0:
        raise AssertionError('not periodic from the seed')
    F, odd_count = arith.series_from_parities(bits)
    E = len(bits) - odd_count
    denominator = {0: 1, odd_count: -(1 << E)}
    f, _ = arith.series_from_parities(bits * 140)
    product = arith.multiply(denominator, f, 128)
    if product != F:
        raise AssertionError('periodic series identity')
    a = p**odd_count - 2 ** (odd_count + E)
    b = arith.evaluate(F, odd_count, p)
    N = (p - 2) * x0 + e
    if a % 2 != 1 or e * a * N + b != 0 or N <= 0:
        raise AssertionError('wrong signed bank or unit horizontal evaluation')
    if arith.integer_root_free(e * a, b):
        raise AssertionError('cyclic root direction must be excluded')
    values = []
    for T in (16, 32, 64, 128):
        norm, witness = arith.cone_min(N, 1 << T)
        q = Fraction(1 << T, norm)
        if q > N or (witness[0] * N + witness[1]) % (1 << T):
            raise AssertionError('cyclic cone ceiling')
        values.append(
            {'T': T, 'Q_numerator': q.numerator, 'Q_denominator': q.denominator}
        )
    row = {
        'p': p,
        'offset': e,
        'x0': x0,
        'N': N,
        'period': len(bits),
        'O': odd_count,
        'E': E,
        'F': F,
        'unit_evaluation': a,
        'b': b,
        'bounds': values,
    }
    return row
