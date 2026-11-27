"""Exact first tests for the finite zero-gap quadratic rank certificate."""

from __future__ import annotations

import random

import flint

from .shared import common as c, weighted

dyadic_smith = weighted.dyadic_smith
flint.ctx.threads = 1


def rows(f, L, J, weighted=False, p=3):
    fl = [f.get(i, 0) for i in range(J + 1)]
    sq = list(map(int, (flint.fmpz_poly(fl) ** 2).coeffs()))
    sq += [0] * (J + 1 - len(sq))
    result = []
    for n in range(L + 1, J + 1):
        row = [fl[n - i] for i in range(L + 1)]
        if weighted:
            row += [p * sq[n - i - 1] - 2 * sq[n - i] for i in range(L)]
            row = [2**n * x for x in row]
        else:
            row += [sq[n - i] for i in range(L + 1)]
        result.append(row)
    return result


def certificate(f, L):
    s = next(
        (
            n
            for n in sorted(f)
            if n > 3 * L
            and f[n]
            and (not any((f.get(i, 0) for i in range(n - 3 * L, n))))
        )
    )
    J = 2 * s + L
    mat = flint.fmpz_mat(rows(f, L, J))
    if not mat.rank() == 2 * L + 2:
        raise AssertionError('exact mathematical obligation failed')
    weighted = rows(f, L, J, True)
    precision = (
        max((abs(x).bit_length() for row in weighted for x in row)) * (2 * L + 1) + 2
    )
    vals = dyadic_smith(weighted, precision)
    if not len(vals) == 2 * L + 1:
        raise AssertionError('exact mathematical obligation failed')
    kappa = max(vals)
    stop = max(J, kappa - 1)
    completed = dyadic_smith(rows(f, L, stop, True), precision)
    if not (len(completed) == 2 * L + 1 and max(completed) <= kappa):
        raise AssertionError('exact mathematical obligation failed')
    if not max(completed) <= stop + 1:
        raise AssertionError('exact mathematical obligation failed')
    return {
        'L': L,
        'gap_end': s,
        'gap_length': 3 * L,
        'jet': J,
        'rank': mat.rank(),
        'weighted_rank': len(vals),
        'initial_kappa': kappa,
        'completed_jet': stop,
        'completed_smith': completed,
    }


def run():
    rng = random.Random(3488)
    random_count = 0
    for L in range(1, 7):
        for _ in range(30):
            s = 3 * L + 1 + rng.randrange(21)
            J = 2 * s + L
            f = {i: rng.randrange(-3, 4) for i in range(J + 1)}
            for i in range(s - 3 * L, s):
                f[i] = 0
            f[s] = rng.choice([-3, -2, -1, 1, 2, 3])
            if not flint.fmpz_mat(rows(f, L, J)).rank() == 2 * L + 2:
                raise AssertionError('exact mathematical obligation failed')
            random_count += 1
    samples = []
    for name in ['tm', 'shallow']:
        f = c.word(2000, name)
        for L in [1, 2, 3, 4, 6]:
            out = certificate(f, L)
            out['family'] = name
            samples.append(out)
    f = c.word(500, 'shallow')
    for p in [3, 5]:
        for e in [-1, 1]:
            for L in [2, 4]:
                ff = {i: e * x for i, x in f.items()}
                s = next(
                    (
                        n
                        for n in sorted(ff)
                        if n > 3 * L
                        and ff[n]
                        and (not any((ff.get(i, 0) for i in range(n - 3 * L, n))))
                    )
                )
                if (
                    not flint.fmpz_mat(rows(ff, L, 2 * s + L, True, p)).rank()
                    == 2 * L + 1
                ):
                    raise AssertionError('exact mathematical obligation failed')
    periodic = []
    for p, e, x0 in [(3, 1, 1), (3, -1, 5), (3, -1, 17), (5, 1, 1), (5, -1, 1)]:
        x, bits = (x0, [])
        for _ in range(1000):
            bits.append(x & 1)
            x = (p * x + e) // 2 if x & 1 else x // 2
        f, _ = c.series_from_parities(bits)
        L, J = (8, 80)
        rank = flint.fmpz_mat(rows(f, L, J)).rank()
        if not rank < 2 * L + 2:
            raise AssertionError('exact mathematical obligation failed')
        periodic.append({'p': p, 'e': e, 'x0': x0, 'rank': rank, 'columns': 2 * L + 2})
    L, s = (3, 20)
    f = {s: 1, 3 * s: 2, 6 * s: 4}
    short = flint.fmpz_mat(rows(f, L, 2 * s - 1)).rank()
    full = flint.fmpz_mat(rows(f, L, 2 * s + L)).rank()
    if not (short == L + 1 and full == 2 * L + 2):
        raise AssertionError('exact mathematical obligation failed')
    size = 2000
    G = {0: 1}
    for j in range(1, 64):
        start = j * (j + 1) // 2
        if start > size:
            break
        anchor = 2**j * (3 * G[start - 1] // 2 ** (j + 1) + 1)
        for r in range(j + 1):
            n = start + r
            if n <= size:
                if not 3**r * anchor % 2**r == 0:
                    raise AssertionError('exact mathematical obligation failed')
                G[n] = 3**r * anchor // 2**r
    formal = {n: 2 * G[n] - 3 * G[n - 1] for n in range(1, size + 1)}
    formal = {n: v for n, v in formal.items() if v}
    if not min(formal.values()) > 0:
        raise AssertionError('exact mathematical obligation failed')
    for j in range(1, 63):
        n = j * (j + 1) // 2
        if not 1 <= formal[n] <= 2 ** (j + 1):
            raise AssertionError('exact mathematical obligation failed')
    for P in [16, 64, 256, 512]:
        if not c.alpha_mod(formal, P) == 2:
            raise AssertionError('exact mathematical obligation failed')
    if not 1 + sum((formal.get(i, 0) for i in range(4))) == 9:
        raise AssertionError('exact mathematical obligation failed')
    nonword = [certificate(formal, L) for L in [1, 2, 3, 4, 6]]
    out = {
        'random_gap_tests': random_count,
        'samples': samples,
        'signed_multiplier_rank_tests': 8,
        'periodic_controls': periodic,
        'leading_term_control': {
            'L': L,
            's': s,
            'short_rank': short,
            'full_rank': full,
        },
        'nonword_integer_value_control': {
            'alpha': 2,
            'first_bad_index': 3,
            'bad_prefix_sum': 9,
            'deposits_bounded': 62,
            'jets': nonword,
        },
    }
    return out
