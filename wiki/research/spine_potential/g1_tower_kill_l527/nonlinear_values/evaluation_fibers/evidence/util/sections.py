"""Full integer kernels and shared-fiber block updates."""

from __future__ import annotations

import math
from fractions import Fraction
from typing import Any

import flint

from . import common


def integer_kernel(A: Any) -> Any:
    """Full integer row kernel of the columns of A, using unimodular HNF."""
    H, U = A.hnf(transform=True)
    if H != U * A:
        raise AssertionError('bad HNF transform')
    rows = [
        list(map(int, U.tolist()[i]))
        for i, row in enumerate(H.tolist())
        if not any(row)
    ]
    if len(rows) != A.nrows() - A.rank():
        raise AssertionError('kernel rank')
    if not rows:
        return flint.fmpz_mat(0, A.nrows(), [])
    kernel = flint.fmpz_mat(rows).lll()
    smith = kernel.snf()
    if any(smith[i, i] != 1 for i in range(kernel.nrows())):
        raise AssertionError('integer kernel is not saturated')
    return kernel


def equation_matrix(f: Any, L: Any, M: Any) -> Any:
    """Reconstruct and check equation matrix."""
    fl = [f.get(i, 0) for i in range(M + 1)]
    fsq = list(map(int, (flint.fmpz_poly(fl) ** 2).coeffs()))
    fsq = (fsq + [0] * (M + 1))[: M + 1]
    rows = [[fl[n - i] for n in range(L + 1, M + 1)] + [0] for i in range(L + 1)]
    rows += [
        [fsq[n - i] for n in range(L + 1, M + 1)] + [2**i * 3 ** (L - i)]
        for i in range(L + 1)
    ]
    for j in range(M - L + 1):
        content = math.gcd(*(row[j] for row in rows))
        if content:
            for row in rows:
                row[j] //= content
    return flint.fmpz_mat(rows)


def full_kernel(f: Any, L: Any, M: Any) -> Any:
    """Reconstruct and check full kernel."""
    return integer_kernel(equation_matrix(f, L, M))


def evaluate_kernel(K: Any, f: Any, L: Any, M: Any) -> Any:
    """Reconstruct and check evaluate kernel."""
    finite_f = {n: c for n, c in f.items() if n <= M}
    pairs = []
    for row in K.tolist():
        ok, pair = common.section_pair(list(map(int, row)), L, M, finite_f)
        if not ok:
            raise AssertionError('bad full kernel member')
        pairs.append(pair)
    Y = flint.fmpz_mat(pairs)
    H, U = Y.hnf(transform=True)
    W = U * K
    basis = [list(map(int, row)) for row in H.tolist() if any(row)]
    return (basis, W)


def increase_window(K: Any, f: Any, L: Any, M: Any) -> Any:
    """Propagate the actual coefficient kernel by one equation, with fiber."""
    basis, W = evaluate_kernel(K, f, L, M)
    n = M + 1
    fl = [f.get(i, 0) for i in range(n + 1)]
    fsq = list(map(int, (flint.fmpz_poly(fl) ** 2).coeffs()))
    fsq = (fsq + [0] * (n + 1))[: n + 1]
    row = [fl[n - i] for i in range(L + 1)] + [fsq[n - i] for i in range(L + 1)]
    vals = [int(x[0]) for x in (W * flint.fmpz_mat([[x] for x in row])).tolist()]
    rank = len(basis)
    g = math.gcd(*vals[rank:]) if len(vals) > rank else 0
    nxt = integer_kernel(flint.fmpz_mat([[x] for x in vals])) * W
    if nxt.nrows():
        nxt = nxt.lll()
    return (nxt, {'fiber_gcd': g, 'lift_residuals': vals[:rank], 'old_image': basis})


def basis_signature(K: Any, f: Any, L: Any, M: Any) -> Any:
    """Reconstruct and check basis signature."""
    basis, _ = evaluate_kernel(K, f, L, M)
    if len(basis) != 2:
        return {
            'L': L,
            'M': M,
            'rank': K.nrows(),
            'image_rank': len(basis),
            'basis': basis,
        }
    result = common.image_summary(f, L, M, basis)
    result['rank'] = K.nrows()
    result.update(common.root_sieve(basis, result['T']))
    return result


def minimal_multiplier(pair: Any, basis: Any) -> Any:
    """Least k>0 for k*pair in a full-rank HNF row lattice."""
    (a, b), (_, d) = basis
    x, y = pair
    det = a * d
    return det // math.gcd(det, x * d, a * y - b * x)


def density_blocks(last: Any) -> Any:
    """Reconstruct and check density blocks."""
    bits, blocks = ([], [])
    odds = evens = 0
    for s in range(1, last + 1):
        burst = 3 * s - math.isqrt(s) - (math.isqrt(s) ** 2 < s)
        start = len(bits)
        anchor_odd = odds
        block = [1] * (4 * s) + [0] + [1, 0] * burst
        bits += block
        blocks.append(
            {
                's': s,
                'time_start': start,
                'odd_start': anchor_odd,
                'odd_run_end': anchor_odd + 4 * s,
                'odd_end': anchor_odd + 4 * s + burst,
                'depth': 4 * s,
                'burst': burst,
                'time_end': len(bits),
            }
        )
        odds += 4 * s + burst
        evens += 1 + burst
    return (bits, blocks)


def exact_q(pair: Any, T: Any) -> Any:
    """Reconstruct and check exact q."""
    g = math.gcd(*pair)
    return Fraction((1 << T) * common.odd_part(g), sum(abs(x) for x in pair))


def log_fraction(q: Any) -> Any:
    """Reconstruct and check log fraction."""
    return math.log2(q.numerator) - math.log2(q.denominator)


def walk_blocks(first: Any = 5, last: Any = 7) -> Any:
    """Reconstruct and check walk blocks."""
    bits, blocks = density_blocks(last + 35)
    f, _ = common.series_from_parities(bits)
    start, end = (blocks[first - 1]['odd_start'], blocks[last - 1]['odd_end'])
    M = start
    L = (M + 9) // 3
    K = full_kernel(f, L, M)
    old = basis_signature(K, f, L, M)
    initial = old.copy()
    frozen = old['image_witness']
    result = []
    while end > M:
        next_L = (M + 10) // 3
        operations = []
        if next_L > L:
            operations.append(('degree', next_L, M))
        operations.append(('window', next_L, M + 1))
        for kind, newL, newM in operations:
            fiber = None
            if kind == 'window':
                K, fiber = increase_window(K, f, L, M)
            else:
                K = full_kernel(f, newL, newM)
            new = basis_signature(K, f, newL, newM)
            scale = 3 if kind == 'degree' else 1
            lifted = [scale * x for x in old['image_witness']]
            multiplier = minimal_multiplier(lifted, new['basis'])
            cost = common.v2(multiplier)
            moved = [multiplier * x for x in lifted]
            if not common.in_lattice(moved, new['basis']):
                raise AssertionError('direction transport')
            transported_q = exact_q(moved, new['T'])
            old_q = exact_q(old['image_witness'], old['T'])
            predicted = old_q * Fraction(2) ** (new['T'] - old['T'] - cost)
            if transported_q != predicted:
                raise AssertionError('wrong directional gain')
            new_q = exact_q(new['image_witness'], new['T'])
            if new_q < transported_q:
                raise AssertionError('optimizer below transported direction')
            if fiber is not None and fiber['fiber_gcd']:
                a, b = lifted
                (c, d), (_, e) = fiber['old_image']
                ca, cb = (a // c, (b - a // c * d) // e)
                residual = (
                    ca * fiber['lift_residuals'][0] + cb * fiber['lift_residuals'][1]
                )
                g = fiber['fiber_gcd']
                if multiplier != g // math.gcd(g, residual):
                    raise AssertionError('fiber cost differs from exact membership')
            fixed_k = minimal_multiplier(frozen, new['basis'])
            fixed_pair = [fixed_k * x for x in frozen]
            phase_block = next(b for b in blocks if b['odd_start'] <= M < b['odd_end'])
            phase = 'run' if phase_block['odd_run_end'] > M else 'burst'
            row = {
                'kind': kind,
                'block': phase_block['s'],
                'phase': phase,
                'old_L': L,
                'old_M': M,
                'L': newL,
                'M': newM,
                'rank': K.nrows(),
                'old_T': old['T'],
                'T': new['T'],
                'v': new['v'],
                'delta': new['delta'],
                'common_power': new['common_power'],
                'odd_index': new['odd_index'],
                'basis': new['basis'],
                'precision_gain': new['T'] - old['T'],
                'direction_cost': cost,
                'transport_gain': new['T'] - old['T'] - cost,
                'renewal_gain': log_fraction(new_q / transported_q),
                'Q_bits': log_fraction(new_q),
                'old_Q_bits': log_fraction(old_q),
                'fixed_direction_Q_bits': log_fraction(exact_q(fixed_pair, new['T'])),
                'root_free_floor_bits': new['root_free_floor_bits'],
                'witness': new['image_witness'],
                'multiplier': multiplier,
            }
            if fiber:
                row.update(fiber)
            result.append(row)
            L, M, old = (newL, newM, new)
    report = {'initial': initial, 'blocks': blocks[first - 1 : last], 'steps': result}
    summary = []
    for block in blocks[first - 1 : last]:
        for phase in ['run', 'burst']:
            rows = [
                r for r in result if r['block'] == block['s'] and r['phase'] == phase
            ]
            entry = {
                'block': block['s'],
                'phase': phase,
                'operations': len(rows),
                'precision_gain': sum(r['precision_gain'] for r in rows),
                'direction_cost': sum(r['direction_cost'] for r in rows),
                'transport_gain': sum(r['transport_gain'] for r in rows),
                'renewal_gain': sum(r['renewal_gain'] for r in rows),
                'Q_gain': rows[-1]['Q_bits'] - rows[0]['old_Q_bits'],
                'end_Q_bits': rows[-1]['Q_bits'],
                'fixed_end_Q_bits': rows[-1]['fixed_direction_Q_bits'],
            }
            summary.append(entry)
    report['summary'] = summary
    return report


def joint_block(L: Any, M0: Any, M1: Any) -> Any:
    """Reconstruct and check joint block."""
    f = common.word(4 * M1 + 500, 'density')
    K = full_kernel(f, L, M0)
    old_basis, W = evaluate_kernel(K, f, L, M0)
    old = basis_signature(K, f, L, M0)
    fl = [f.get(i, 0) for i in range(M1 + 1)]
    f2 = list(map(int, (flint.fmpz_poly(fl) ** 2).coeffs()))
    f2 = (f2 + [0] * (M1 + 1))[: M1 + 1]
    equations = [[fl[n - i] for n in range(M0 + 1, M1 + 1)] for i in range(L + 1)]
    equations += [[f2[n - i] for n in range(M0 + 1, M1 + 1)] for i in range(L + 1)]
    residuals = W * flint.fmpz_mat(equations)
    zero_fiber_image = flint.fmpz_mat(residuals.tolist()[2:])
    fiber_smith = zero_fiber_image.snf()
    smith_values = [
        abs(int(fiber_smith[i, i]))
        for i in range(min(fiber_smith.nrows(), fiber_smith.ncols()))
    ]
    joint_kernel = integer_kernel(residuals)
    coefficients = common.hnf(
        [list(map(int, row[:2])) for row in joint_kernel.tolist()]
    )
    predicted = common.hnf(
        (flint.fmpz_mat(coefficients) * flint.fmpz_mat(old_basis)).tolist()
    )
    Knew = joint_kernel * W
    actual_basis, _ = evaluate_kernel(Knew, f, L, M1)
    fresh = full_kernel(f, L, M1)
    fresh_basis, _ = evaluate_kernel(fresh, f, L, M1)
    if predicted != actual_basis or actual_basis != fresh_basis:
        raise AssertionError('joint fiber image differs from direct endpoint')
    if Knew.nrows() != fresh.nrows():
        raise AssertionError('wrong full endpoint rank')
    new = basis_signature(Knew, f, L, M1)
    k = minimal_multiplier(old['image_witness'], predicted)
    determinant_ratio = (
        predicted[0][0] * predicted[1][1] // (old_basis[0][0] * old_basis[1][1])
    )
    row = {
        'L': L,
        'M0': M0,
        'M1': M1,
        'equations': M1 - M0,
        'old_rank': K.nrows(),
        'new_rank': Knew.nrows(),
        'fiber_rank': zero_fiber_image.rank(),
        'fiber_smith': smith_values,
        'induced_coefficients': coefficients,
        'old_image': old_basis,
        'new_image': predicted,
        'block_index': determinant_ratio,
        'block_index_v2': common.v2(determinant_ratio),
        'block_index_odd': common.odd_part(determinant_ratio),
        'direction_multiplier': k,
        'direction_cost': common.v2(k),
        'precision_gain': new['T'] - old['T'],
        'old_Q_bits': old['exact_best_Q_bits'],
        'new_Q_bits': new['exact_best_Q_bits'],
        'transport_gain': new['T'] - old['T'] - common.v2(k),
        'old_witness': old['image_witness'],
        'new_witness': new['image_witness'],
    }
    return row


def toy() -> Any:
    """Reconstruct and check toy."""
    residual = flint.fmpz_mat([[1, 0], [0, 1], [1, 1], [0, 2]])
    K = integer_kernel(residual)
    image = common.hnf([list(map(int, row[:2])) for row in K.tolist()])
    if image != [[1, 1], [0, 2]]:
        raise AssertionError('joint-fiber control')
    if any(math.gcd(*(int(residual[i, j]) for i in [2, 3])) != 1 for j in [0, 1]):
        raise AssertionError('coordinatewise fiber should impose no condition')
    return {
        'image': image,
        'coordinatewise_conditions': 'none',
        'joint_condition': 'x-y even',
    }


def burst_choices(s: Any) -> Any:
    """Reconstruct and check burst choices."""
    bits, blocks = density_blocks(42)
    item = blocks[s - 1]
    start, end = (item['time_start'], item['time_end'])
    M0 = item['odd_start']
    f0, _ = common.series_from_parities(bits)
    L0 = (M0 + 9) // 3
    K0 = full_kernel(f0, L0, M0)
    before = basis_signature(K0, f0, L0, M0)
    length = 2 * item['burst']
    count, remainder = divmod(length, 6)
    rows = []
    for choice in range(1 << count):
        filler = []
        for j in range(count):
            filler += [1, 1, 0, 1, 1, 0] if choice >> j & 1 else [1, 0, 1, 0, 1, 0]
        filler += [1, 0] * (remainder // 2)
        if len(filler) != length or filler[-1] != 0:
            raise AssertionError('bad shallow filler')
        replacement = [1] * item['depth'] + [0] + filler
        tape = bits[:start] + replacement + bits[end:]
        f, _ = common.series_from_parities(tape)
        M = M0 + item['depth'] + sum(filler)
        L = (M + 9) // 3
        K = full_kernel(f, L, M)
        result = basis_signature(K, f, L, M)
        rows.append(
            {
                'choice': choice,
                'cells': count,
                'L': L,
                'M': M,
                'T': result['T'],
                'v': result['v'],
                'delta': result['delta'],
                'Q_bits': result['exact_best_Q_bits'],
                'Q_gain': result['exact_best_Q_bits'] - before['exact_best_Q_bits'],
                'basis': result['basis'],
                'witness': result['image_witness'],
            }
        )
    least = min(rows, key=lambda r: exact_q(r['witness'], r['T']))
    greatest = max(rows, key=lambda r: exact_q(r['witness'], r['T']))
    summary = {
        'block': s,
        'choices': len(rows),
        'minimum': least,
        'maximum': greatest,
        'initial_Q_bits': before['exact_best_Q_bits'],
    }
    return {'summary': summary, 'rows': rows}
