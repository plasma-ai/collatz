"""Exact repeated-word charges and changing-defect countercells.

Word valuations on finite integer realizers and evaluations on forced
real shadows are separate checks, never an inferred integer orbit."""

from fractions import Fraction
from util.source_payment import affine, step, v2


def F(d, x):
    return (3**d - 2 ** (d + 1)) * x + 3**d - 2**d


def transition_cells():
    out = []
    for d in (3, 4, 5, 8, 16, 32, 64, 128):
        w = [b for k in (d, d + 1, d + 2) for b in [1] * k + [0]]
        N, S, A = affine(w)
        M = -A * pow(3**S, -1, 2**N) % 2**N
        if not M > 0:
            raise RuntimeError('periodic_defects.transition_cells: exact obligation')
        xs = [M]
        for b in w:
            if not xs[-1] % 2 == b:
                raise RuntimeError(
                    'periodic_defects.transition_cells: exact obligation'
                )
            xs.append(step(xs[-1]))
        y = xs[d + 1]
        v_start, v_old_end, v_new_start = (v2(F(d, M)), v2(F(d, y)), v2(F(d + 1, y)))
        if not (v_start, v_old_end, v_new_start) == (2 * d + 1, d, 2 * d + 3):
            raise RuntimeError('periodic_defects.transition_cells: exact obligation')
        if not 2 ** (d + 1) * F(d, y) == 3**d * F(d, M):
            raise RuntimeError('periodic_defects.transition_cells: exact obligation')
        if not F(d, M) == 2 ** (d + 1) * (y - M):
            raise RuntimeError('periodic_defects.transition_cells: exact obligation')
        if not F(d, y) == 3**d * (y - M):
            raise RuntimeError('periodic_defects.transition_cells: exact obligation')
        if not 0 < F(d + 1, y) < 5 * F(d, y):
            raise RuntimeError('periodic_defects.transition_cells: exact obligation')
        jump2 = (d + 1) * v_new_start - d * v_old_end
        if not jump2 == d * d + 5 * d + 3:
            raise RuntimeError('periodic_defects.transition_cells: exact obligation')
        out.append(
            dict(
                d=d,
                source=M,
                B=M.bit_length(),
                next_state=y,
                valuations=[v_start, v_old_end, v_new_start],
                twice_weighted_boundary_jump=jump2,
                ratio=str(Fraction(F(d + 1, y), F(d, y))),
            )
        )
    return out


def repeated_bound(B, shallow=False, last_d=10):
    T, S, n = (0, 0, 0)
    rows = []
    for d in range(1, last_d + 1):
        m = (3 * d + 4) // 5
        w = [1] * d + ([1, 0] * m if shallow else [0])
        K, a, A = affine(w)
        p, q = (3**a, 2**K)
        r = 2 ** (d - 1)
        if p > q:
            C = (p - q) * 3**S
            H = (p - q) * T + A * 2**n
            required = max(1, (2 ** (n + r * K) - H + C - 1) // C)
            rows.append(
                dict(
                    d=d,
                    start=n,
                    K=K,
                    a=a,
                    repeats=r,
                    required_source_bits=required.bit_length(),
                    excludes_B=required > 2**B - 1,
                )
            )
        Ar = A * (p**r - q**r) // (p - q) if p != q else A * r * p ** (r - 1)
        T = p**r * T + 2**n * Ar
        S += r * a
        n += r * K
    return rows


def ramp_repeat_check(blocks=64):
    w = ''.join(('1' * j + '0' for j in range(1, blocks + 1)))
    square_count, max_excess = (0, -(10**9))
    for n in range(len(w)):
        for k in range(1, min(120, (len(w) - n) // 2) + 1):
            v = w[n : n + k]
            if w[n + k : n + 2 * k] != v:
                continue
            square_count += 1
            if '0' in v:
                if not v.count('0') == 1:
                    raise RuntimeError(
                        'periodic_defects.ramp_repeat_check: exact obligation'
                    )
                if not w[n + 2 * k : n + 3 * k] != v:
                    raise RuntimeError(
                        'periodic_defects.ramp_repeat_check: exact obligation'
                    )
            max_excess = max(max_excess, 2 * k - n)
    return dict(
        blocks=blocks,
        max_period_checked=120,
        squares=square_count,
        max_optimistic_excess=max_excess,
    )


def ramp_all_block_floors(heads=64, memory=64):
    x = Fraction(255)
    minimum = None
    parity_precision_tests = 0
    for j in range(1, heads + 1):
        if not x >= 16 * 2**j:
            raise RuntimeError(
                'periodic_defects.ramp_all_block_floors: exact obligation'
            )
        p, q, A, K = (1, 1, 0, 0)
        for m in range(1, memory + 1):
            d = j + m - 1
            pp, qq, AA = (3**d, 2 ** (d + 1), 3**d - 2**d)
            p, A, q, K = (pp * p, pp * A + q * AA, q * qq, K + d + 1)
            fx = (p - q) * x + A
            ratio = abs(fx) / 2 ** (K + j)
            if not ratio >= 1:
                raise RuntimeError(
                    (
                        'periodic_defects.ramp_all_block_floors: exact obligation',
                        (j, m, ratio),
                    )
                )
            minimum = ratio if minimum is None else min(minimum, ratio)
            if j <= 8 and m <= 8:
                word = [b for k in range(j, j + m) for b in [1] * k + [0]] + [1] * (
                    j + 1
                )
                NN, SS, TT = affine(word)
                source = -TT * pow(3**SS, -1, 2**NN) % 2**NN
                fv = (p - q) * source + A
                if not (fv != 0 and v2(abs(fv)) == K + j):
                    raise RuntimeError(
                        'periodic_defects.ramp_all_block_floors: exact obligation'
                    )
                parity_precision_tests += 1
        x = Fraction(3**j - 2**j, 2 ** (j + 1)) + Fraction(3**j, 2 ** (j + 1)) * x
    return dict(
        formal_real_source=255,
        head_count=heads,
        memory_count=memory,
        floor_tests=heads * memory,
        exact_word_valuation_tests=parity_precision_tests,
        minimum_floor_ratio=str(minimum),
    )
