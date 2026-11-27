"""Exhaustive sparse target membership with the original integer period retained.

Finite checks do not assert an infinite integer realization or an H2 supplier.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import combinations
from math import comb, lcm, log2
from pathlib import Path

from flint import fmpq_mat, fmpz, fmpz_mat, nmod_mat
from util.projective_charge import form_product, logq
from util.return_data import data, int_kernel, normalize
from util.return_pairs import report
from util.source_orbits import orbit, pd_times

OWNER = Path(__file__).resolve().parents[1]


def need(ok, message):
    if not ok:
        raise ArithmeticError(message)


def rational_solution(rows, target, pick):
    n = len(pick)
    A = [[r[j] for j in pick] + [b] for r, b in zip(rows, target)]
    R, rank = fmpq_mat(A).rref()
    vals = [F(0)] * n
    for i in range(R.nrows()):
        pivot = next((j for j in range(n) if R[i, j]), None)
        if pivot is None:
            if R[i, n]:
                return None
            continue
        vals[pivot] = F(str(R[i, n]))
    need(
        all(
            sum(r[j] * x for j, x in zip(pick, vals)) == b for r, b in zip(rows, target)
        ),
        'exact solution after retaining the period row',
    )
    return vals


def integral_target_order(rows, target, pick):
    A = fmpz_mat([[r[j] for r in rows] for j in pick])
    H, U = A.hnf(transform=True)
    remain = list(map(F, target))
    coeff = [F(0)] * len(pick)
    for i in range(H.nrows()):
        pivot = next((j for j in range(H.ncols()) if H[i, j]), None)
        if pivot is None:
            continue
        divisor = int(H[i, pivot])
        c = remain[pivot] / divisor
        coeff[i] = c
        remain = [x - c * int(H[i, j]) for j, x in enumerate(remain)]
    if any(remain):
        return None
    order = lcm(*(c.denominator for c in coeff))
    gamma = [
        int(order * sum(coeff[i] * int(U[i, j]) for i in range(U.nrows())))
        for j in range(len(pick))
    ]
    need(
        all(
            sum(r[j] * g for j, g in zip(pick, gamma)) == order * b
            for r, b in zip(rows, target)
        ),
        'minimal integral target multiplier and its legal lift',
    )
    return order, gamma


def egcd(a, b):
    oldr, r, olds, s, oldt, t = a, b, 1, 0, 0, 1
    while r:
        q = oldr // r
        oldr, r = r, oldr - q * r
        olds, s = s, olds - q * s
        oldt, t = t, oldt - q * t
    if oldr < 0:
        oldr, olds, oldt = -oldr, -olds, -oldt
    return oldr, olds, oldt


def full_unit_image(D, L, rec, rows, target, pick, gamma, Jtarget=1):
    ss, hh, m = rec['starts'], rec['refinements'], rec['m']
    T = max(ss[j] for j in pick) + m
    aa = [
        3 ** (L['O'][ss[j]] + hh[j] + rec['profile'][m]) * 2 ** (T - ss[j] - m)
        for j in pick
    ]
    A0 = sum(a * g for a, g in zip(aa, gamma))
    basis = int_kernel([[r[j] for j in pick] for r in rows], len(pick))
    step = 0
    step_lift = [0] * len(pick)
    for v in basis:
        value = sum(a * g for a, g in zip(aa, v))
        new, c1, c2 = egcd(step, value)
        step_lift = [c1 * x + c2 * y for x, y in zip(step_lift, v)]
        step = new
    need(
        sum(a * g for a, g in zip(aa, step_lift)) == step,
        'complete source step in the unit fiber',
    )
    z0 = D['vals'][0]
    choices = []
    nearest = (F(Jtarget * 2**T, z0) - A0) // step if step else 0
    for n in range(nearest - 1, nearest + 3) if step else [0]:
        gg = [x + n * y for x, y in zip(gamma, step_lift)]
        A = sum(a * g for a, g in zip(aa, gg))
        B = Jtarget * 2**T - z0 * A
        choices.append((abs(A) + abs(B), gg, A, B))
    _, gg, A, B = min(choices, key=lambda x: x[0])
    need(
        all(
            sum(r[j] * g for j, g in zip(pick, gg)) == Jtarget * b
            for r, b in zip(rows, target)
        ),
        'selected image still has every original row',
    )
    # Reconstruct full constants instead of trusting B=2^T-z0*A alone.
    all_values = []
    for s in range(m + 1):
        As = Bs = J = 0
        for j, g in zip(pick, gg):
            t, h = ss[j], hh[j]
            v = t + s
            level = L['a'][v] - h
            div = 3**level
            residue = D['vals'][v] % div
            As += g * (D['P'][v] // div) * 2 ** (T - m + s - v)
            Bs += g * ((D['E'][v] - 2**v * residue) // div) * 2 ** (T - m + s - v)
            J += g * (D['vals'][v] // div)
        need(Jtarget * int(s == m) == J, 'whole fixed-target interpolation')
        need(As * z0 + Bs == 2 ** (T - m + s) * J, 'complete original pair at each row')
        all_values.append(J)
        if s == m:
            need(
                (As, Bs) == (A, B), 'full source and constant agree at the terminal row'
            )
    out = dict(
        columns=list(pick),
        starts=[ss[j] for j in pick],
        refinements=[hh[j] for j in pick],
        coefficients=list(map(str, gg)),
        source_step=str(step),
        unit_kernel_rank=len(basis),
        source_nonzero=bool(A),
        source=str(F(A, 2**T)),
        target_multiplier=str(Jtarget),
        full_image=report(A, B, Jtarget, z0, T),
        all_values=all_values,
        scope=(
            'optimal full primitive pair in this unit support; coefficient exterior product not optimized within its fiber'
            if Jtarget == 1
            else 'minimum unnormalized pair height at the minimal target; full gcd recomputed; no primitive optimum claim'
        ),
    )
    if A:
        vs = [F(g * a, Jtarget * 2**T) for a, g in zip(aa, gg) if g]
        error = abs(F(B, Jtarget * 2**T))
        if not error:
            need(Jtarget != 1, 'unit target cannot have zero critical error here')
            out['critical_exact_zero'] = True
            return out
        forms = form_product([F(1)] + vs, [1] + [-z0] * len(vs), 3)
        G = int(forms['exterior'])
        minimum = min([F(1)] + list(map(abs, vs)))
        out.update(
            error_bits=-logq(error),
            exterior_bits=log2(G),
            minimum_term=str(minimum),
            critical_margin_bits=-logq(error) - log2(G) + logq(minimum),
            critical_forms=forms,
        )
    return out


def run_bank(ix, rec, support=6, stop_on_source=False):
    m, ss, hh = rec['m'], rec['starts'], rec['refinements']
    need(m == 8 and len(ss) == 20, 'two frozen wide fixtures')
    D = data(rec['map'], int(rec['seed']), max(ss) + m + 1)
    L = normalize(D)
    completed = orbit(int(rec['seed']))
    pd = pd_times(completed)
    need(all(t in pd for t in ss), 'all retained starts are global original pd times')
    need(
        all(D['vals'][t] == completed[t] + 1 for t in range(len(D['vals']))),
        'literal fixed-seed orbit agrees through every selected window',
    )
    values = [
        [D['vals'][t + s] // 3 ** (L['a'][t + s] - h) for t, h in zip(ss, hh)]
        for s in range(m + 1)
    ]
    digits = [
        [
            2 * values[s + 1][j]
            - 3 ** (rec['profile'][s + 1] - rec['profile'][s]) * values[s][j]
            for j in range(len(ss))
        ]
        for s in range(m)
    ]
    need(
        all(-2 <= x <= 3 for r in digits for x in r),
        'original bounded innovation range',
    )
    rows = [[1] * len(ss), values[0]] + digits
    target = [0] * (m + 1) + [2]
    # The frozen full lift certifies that the complete integral target exists.
    held = rec['unit_lift']
    need(
        all(sum(x * g for x, g in zip(r, held)) == b for r, b in zip(rows, target)),
        'retained full lift belongs to the complete affine class',
    )
    prime = 1000003
    need(fmpz(prime).is_prime(), 'prime modulus for the rank exclusions')
    modular = [[x % prime for x in r] for r in rows]
    total = modular_exclusions = exact_exclusions = rational_count = integer_count = 0
    witnesses = []
    integral_images = []
    best_image = None
    orders = {}
    free_target = None
    dropped = None
    for pick in combinations(range(len(ss)), support):
        total += 1
        modA = [[r[j] for j in pick] for r in modular]
        rank = nmod_mat(modA, prime).rank()
        aug_rank = nmod_mat([r + [b] for r, b in zip(modA, target)], prime).rank()
        if rank == support and aug_rank == support + 1:
            modular_exclusions += 1
        else:
            sol = rational_solution(rows, target, pick)
            if sol is None:
                exact_exclusions += 1
            else:
                rational_count += 1
                order, lifted = integral_target_order(rows, target, pick)
                orders[str(order)] = orders.get(str(order), 0) + 1
                integers = lifted if order == 1 else None
                if support >= 7 and (
                    free_target is None or order < int(free_target['target_multiplier'])
                ):
                    free_target = full_unit_image(
                        D, L, rec, rows, target, pick, lifted, Jtarget=order
                    )
                if integers is not None:
                    integer_count += 1
                    candidate = full_unit_image(D, L, rec, rows, target, pick, integers)
                    if support <= 7 or len(integral_images) < 8:
                        integral_images.append(candidate)
                    image = candidate['full_image']
                    ratio = F(2 ** image['precision'], int(image['height']))
                    if best_image is None or ratio > best_image[0]:
                        best_image = (ratio, candidate)
                if len(witnesses) < 8:
                    witnesses.append(
                        dict(
                            columns=list(pick),
                            starts=[ss[j] for j in pick],
                            rational=list(map(str, sol)),
                            integral=integers,
                        )
                    )
        if dropped is None:
            small_rows = [rows[0]] + rows[2:]
            small_target = [target[0]] + target[2:]
            sol = rational_solution(small_rows, small_target, pick)
            if sol is not None:
                period_defect = sum(values[0][j] * g for j, g in zip(pick, sol))
                den = lcm(*(g.denominator for g in sol))
                gamma = [int(g * den) for g in sol]
                actual_values = [
                    sum(r[j] * g for j, g in zip(pick, gamma)) for r in values
                ]
                # A nonzero initial value propagates through every supposedly zero row.
                need(
                    all(
                        F(actual_values[s])
                        == F(3 ** rec['profile'][s], 2**s) * actual_values[0]
                        for s in range(m)
                    ),
                    'unpaid initial row survives at every earlier shift',
                )
                need(
                    F(actual_values[m])
                    == F(3 ** rec['profile'][m], 2**m) * actual_values[0] + den,
                    'complete terminal value includes the period defect',
                )
                dropped = dict(
                    columns=list(pick),
                    starts=[ss[j] for j in pick],
                    rational=list(map(str, sol)),
                    period_defect=str(period_defect),
                    cleared_coefficients=list(map(str, gamma)),
                    target_multiplier=den,
                    actual_values=list(map(str, actual_values)),
                )
        if (
            stop_on_source
            and best_image is not None
            and best_image[1]['source_nonzero']
        ):
            break
    exhaustive = total == comb(len(ss), support)
    need(
        (exhaustive or stop_on_source)
        and total == modular_exclusions + exact_exclusions + rational_count,
        'support coverage with disjoint outcomes',
    )
    return dict(
        asset_index=ix,
        map=rec['map'],
        seed=rec['seed'],
        m=m,
        a0=rec['a0'],
        starts=ss,
        refinement=hh,
        rows=rows,
        target=target,
        support_tested=support,
        exhaustive=exhaustive,
        total=total,
        modular_prime=prime,
        modular_exclusions=modular_exclusions,
        exact_exclusions=exact_exclusions,
        rational_supports=rational_count,
        integral_supports=integer_count,
        witnesses=witnesses,
        integral_images=integral_images,
        best_integral_image=best_image[1] if best_image is not None else None,
        best_primitive_ratio=str(best_image[0]) if best_image is not None else None,
        minimal_target_orders=orders,
        smallest_free_target_example=free_target,
        omitted_period_witness=dropped,
        full_lift_support=sum(bool(g) for g in held),
    )
