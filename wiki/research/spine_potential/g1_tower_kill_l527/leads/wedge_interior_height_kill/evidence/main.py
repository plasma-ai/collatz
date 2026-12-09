#!/usr/bin/env python3
"""Exact audit of the wedge-interior block-height kill and delta-deltahat control.

Covers obligation (ii) across four legs, all decided by Python integers and
``fractions.Fraction`` (floats nowhere):

  A. wedge membership -- integer certificates that the three tested cells
     (R, beta) = (8/5, 1/20), (8/5, 1/10), (8/5, 1/4) lie strictly inside
     the open wedge {R+beta > log2(3)} & {3R-5-2beta < 0} & {beta < log2(3)-1}
     with R < 5/3 (the cells THEOREM R2 names unreachable by the corridor's
     parametrization), and that the control (3/2, 0) is sub-critical;
  B. per cell (schedules d_{i+1} = ceil(R d_i), g_i = ceil(beta d_i),
     d_0 = 40, blocks 0..11): an all-tail integer certificate that the
     E_j decay at ratio <= 1/2 (so the H partial sums are Cauchy with tail
     <= 2 E_{J+1}); the criterion clearance 2^{e_J} > 3^{A_J} H_J at every
     block with floor-log2 margins strictly increasing at strictly
     increasing increments; the realization layer (1+S_{r_J}) <= 2 H_J and
     the corridor deposit-sum domination S_{r_J} <= sum_{h<J} E_h, exact at
     every block;
  C. the delta-deltahat display: delta - deltahat at every run-start window
     lies in {floor(log2(1+S_t)), floor(log2(1+S_t))+1} and is bounded by
     floor(log2(2 H_inf)) + 1 on every tested interior cell (the O(1)
     control N1' demands), while the same identity reproduces COROLLARY
     N1''s opposite-sign exhibit 0^{t-8} 1^7 0 (delta = 1, deltahat = 9-t,
     gap exactly t-8) at t = 12, 20, 40, 80;
  D. the (3/2, 0) sign control: the same margins fall monotonically from
     block 1 on -- the audit distinguishes the analytic sign of
     R + beta - log2(3) rather than asserting growth for every input.

Writes output/wedge_interior_report.json; exit 0 = green (every check
counted, any failure exits 1). Expected runtime: a few seconds.
"""

from __future__ import annotations

import itertools
import json
from fractions import Fraction
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent

CHECKS = 0
FAILURES = 0


def check(label: str, ok: bool) -> None:
    """Count one check and report a failure if ``ok`` is false."""
    global CHECKS, FAILURES
    CHECKS += 1
    if not ok:
        FAILURES += 1
        print(f'FAIL {label}')


def ceil_div(a: int, b: int) -> int:
    """Return ``ceil(a / b)`` for integers ``a`` and positive ``b``."""
    return -((-a) // b)


def floor_log2(q: Fraction) -> int:
    """Return ``floor(log2(q))`` for positive rational ``q`` using exact arithmetic."""
    if q <= 0:
        raise AssertionError(f'floor_log2 requires positive rational, got {q}')
    n, d = q.numerator, q.denominator
    k = n.bit_length() - d.bit_length()
    if k >= 0:
        if n < (d << k):
            k -= 1
    elif (n << (-k)) < d:
        k -= 1
    lo = Fraction(1 << k) if k >= 0 else Fraction(1, 1 << (-k))
    hi = Fraction(1 << (k + 1)) if k + 1 >= 0 else Fraction(1, 1 << (-k - 1))
    if not (lo <= q < hi):
        raise AssertionError(f'floor_log2 bracket failed: {lo} <= {q} < {hi}')
    return k


def wedge_membership(ratio: Fraction, beta: Fraction) -> None:
    """Integer certificates for strict interior membership, R < 5/3."""
    s = ratio + beta
    # R + beta > log2(3)  <=>  2^p > 3^q  for  s = p/q
    check(f'R+beta={s} > log2(3)', pow(2, s.numerator) > pow(3, s.denominator))
    # beta < log2(3) - 1  <=>  2^p < 3^q  for  1 + beta = p/q
    t = 1 + beta
    check(f'beta={beta} < log2(3)-1', pow(2, t.numerator) < pow(3, t.denominator))
    check(
        f'3R-5-2beta < 0 at (R,beta)=({ratio},{beta})',
        3 * ratio - 5 - 2 * beta < 0,
    )
    check(
        f"R={ratio} < 5/3 (outside the corridor's parametrization)",
        ratio < Fraction(5, 3),
    )


def build_schedule(
    ratio: Fraction, beta: Fraction, d0: int, blocks: int
) -> tuple[list[int], list[int]]:
    """Generate the exact integer block-depth and gap schedules."""
    ds = [d0]
    while len(ds) < blocks + 1:  # one extra depth for the E_{J+1} tail bound
        ds.append(ceil_div(ratio.numerator * ds[-1], ratio.denominator))
    gs = [ceil_div(beta.numerator * d, beta.denominator) if beta else 0 for d in ds]
    return ds, gs


def cell_case(
    name: str,
    ratio: Fraction,
    beta: Fraction,
    d0: int,
    blocks: int,
    expected_sign: str,
) -> dict[str, Any]:
    """Run all exact block-height and delta-deltahat checks for one ``(R, beta)`` cell."""
    ds, gs = build_schedule(ratio, beta, d0, blocks)
    interior = expected_sign == 'positive'

    # all-tail decay certificate: for d >= 40 and 4g <= d+3,
    # E_{j+1}/E_j = 2^{d_j+g_j}/3^{d_j} <= 2^{(5d+3)/4}/3^d <= 1/2
    # because 2^{5d+7} <= 3^{4d}: anchored at d = 40 and propagated by
    # 2^5 < 3^4 per unit of d.
    if interior:
        check('tail anchor 2^207 < 3^160', pow(2, 207) < pow(3, 160))
        check('tail step 2^5 < 3^4', pow(2, 5) < pow(3, 4))
        check(
            f'{name}: depths nondecreasing from d0=40',
            ds[0] >= 40 and all(b >= a for a, b in itertools.pairwise(ds)),
        )
        check(
            f'{name}: gap fraction certificate 4 g_j <= d_j + 3',
            all(4 * g <= d + 3 for d, g in zip(ds, gs)),
        )

    # exact per-block data
    A = G = 0
    H = Fraction(1)
    E_list: list[Fraction] = []
    margins: list[int] = []
    run_starts: list[tuple[int, int, int, int, int, Fraction]] = []
    carry = 0  # carry integer over the word prefix
    n = 0  # position
    ratio_ok = True
    clearance_ok = True
    realization_ok = True
    domination_ok = True
    for j in range(blocks + 1):
        r = A + G
        E = Fraction(pow(2, r), pow(3, A))
        E_list.append(E)
        if j > 0:
            ratio_ok = ratio_ok and (2 * E_list[j] <= E_list[j - 1])
        if j == blocks:
            break  # index `blocks` supplies only E_{J+1} for the tail bound
        if j > 0:
            H += E
        # criterion clearance and margin at block j
        e = r + ds[j]
        if interior:
            clearance_ok = clearance_ok and (pow(2, e) > pow(3, A) * H)
        phi = Fraction(pow(2, e), pow(3, A)) / H
        margins.append(floor_log2(phi))
        # realization layer at the run start t = r_j
        s_val = Fraction(carry, pow(3, A))
        realization_ok = realization_ok and (1 + s_val <= 2 * H)
        domination_ok = domination_ok and (s_val <= sum(E_list[:j], Fraction(0)))
        run_starts.append((j, r, ds[j], A, carry, H))
        # advance the word through block j: d_j ones then g_j zeros
        for _ in range(ds[j]):
            carry = 3 * carry + (1 << n)
            n += 1
        n += gs[j]
        A += ds[j]
        G += gs[j]

    diffs = [b - a for a, b in itertools.pairwise(margins)]
    if interior:
        check(f'{name}: E_j decays at ratio <= 1/2 (H Cauchy)', ratio_ok)
        check(
            f'{name}: criterion cleared 2^e_J > 3^A_J H_J at every block',
            clearance_ok,
        )
        check(
            f'{name}: floor-log2 Phi margins strictly increase',
            all(d > 0 for d in diffs),
        )
        check(
            f'{name}: margin increments strictly increase (acceleration)',
            all(b > a for a, b in itertools.pairwise(diffs)),
        )
        check(f'{name}: (1+S_rJ) <= 2 H_J at every block', realization_ok)
        check(f'{name}: S_rJ <= sum_(h<J) E_h at every block', domination_ok)
    else:
        check(
            f'{name}: control margins fall monotonically from block 1',
            all(b < a for a, b in itertools.pairwise(margins[1:]))
            and margins[-1] < margins[0],
        )

    # obligation (ii): the delta-deltahat display on every run-start window
    delta_rows = []
    if interior:
        H_inf_bound = H + 2 * E_list[blocks]  # tail <= 2 E_{J+1}
        cap = floor_log2(2 * H_inf_bound) + 1
        identity_ok = True
        bound_ok = True
        for j, t, L, O_t, C_t, _h_j in run_starts:
            lam = pow(3, O_t) + C_t
            delta = lam.bit_length() - 1 - t - L
            deltahat = pow(3, O_t).bit_length() - 1 - t - L
            gap = delta - deltahat
            fl = floor_log2(Fraction(lam, pow(3, O_t)))  # floor log2(1+S_t)
            identity_ok = identity_ok and gap in (fl, fl + 1)
            bound_ok = bound_ok and gap <= cap
            delta_rows.append(
                {
                    'J': j,
                    'delta_minus_deltahat': gap,
                    'floor_log2_one_plus_S': fl,
                }
            )
        check(
            f'{name}: delta-deltahat = log2(1+S_t) + O(1) '
            '(floor identity) at every run start',
            identity_ok,
        )
        check(
            f'{name}: delta-deltahat <= floor(log2(2 H_inf)) + 1 = {cap} '
            'at every run start',
            bound_ok,
        )

    return {
        'name': name,
        'parameters': {
            'R': str(ratio),
            'beta': str(beta),
            'd0': d0,
            'blocks': blocks,
            'd_next': 'ceil(R*d_i)',
            'g_i': 'ceil(beta*d_i)',
        },
        'floor_log2_Phi_margins': margins,
        'margin_increments': diffs,
        'delta_rows': delta_rows,
    }


def exhibit_leg() -> dict[str, Any]:
    """COROLLARY N1''s opposite-sign exhibit through the same identity."""
    rows = []
    for t in (12, 20, 40, 80):
        # strict past 0^{t-8} 1^7 0, then the maximal window 1^2
        word = [0] * (t - 8) + [1] * 7 + [0]
        if len(word) != t:
            raise AssertionError(f'expected word length {t}, got {len(word)}')
        carry = 0
        ones = 0
        for pos, w in enumerate(word):
            if w:
                carry = 3 * carry + (1 << pos)
                ones += 1
        check(f'exhibit t={t}: O_t = 7', ones == 7)
        check(f'exhibit t={t}: C_t = 2059*2^(t-8)', carry == 2059 << (t - 8))
        lam = pow(3, ones) + carry
        delta = lam.bit_length() - 1 - t - 2
        deltahat = pow(3, ones).bit_length() - 1 - t - 2
        check(f'exhibit t={t}: delta(t,2) = 1', delta == 1)
        check(f'exhibit t={t}: deltahat(t,2) = 9-t', deltahat == 9 - t)
        fl = floor_log2(Fraction(lam, pow(3, ones)))
        check(
            f'exhibit t={t}: gap t-8 in floor-identity bracket',
            delta - deltahat == t - 8 and (delta - deltahat) in (fl, fl + 1),
        )
        rows.append(
            {
                't': t,
                'delta': delta,
                'deltahat': deltahat,
                'floor_log2_one_plus_S': fl,
            }
        )
    return {'rows': rows}


def main() -> int:
    """Run all four wedge-interior audit legs and write the JSON report."""
    cells = [
        ('interior_8_5__1_20', Fraction(8, 5), Fraction(1, 20)),
        ('interior_8_5__1_10', Fraction(8, 5), Fraction(1, 10)),
        ('interior_8_5__1_4', Fraction(8, 5), Fraction(1, 4)),
    ]
    for _, R, beta in cells:
        wedge_membership(R, beta)
    # the control is sub-critical: R + beta < log2(3)  <=>  2^3 < 3^2
    check('control (3/2,0): 2^3 < 3^2 (sub-critical)', pow(2, 3) < pow(3, 2))

    cases = [cell_case(name, R, beta, 40, 12, 'positive') for name, R, beta in cells]
    control = cell_case(
        'control_3_2__0', Fraction(3, 2), Fraction(0), 40, 12, 'negative'
    )
    exhibit = exhibit_leg()

    report = {
        'scope': (
            'finite exact audit of three wedge-interior cells with '
            'R < 5/3, one sub-critical sign control, and the '
            'delta-deltahat floor identity; the asymptotic Stolz '
            'argument is on the lead page'
        ),
        'arithmetic': 'Python integers and fractions.Fraction only',
        'cells': cases,
        'control': control,
        'n1_prime_exhibit': exhibit,
        'checks': CHECKS,
        'failures': FAILURES,
    }
    out = HERE / 'output'
    out.mkdir(exist_ok=True)
    (out / 'wedge_interior_report.json').write_text(json.dumps(report, indent=2) + '\n')
    for case in cases:
        m = case['floor_log2_Phi_margins']
        gaps = [row['delta_minus_deltahat'] for row in case['delta_rows']]
        print(
            f'{case["name"]}: floor_log2_Phi {m[0]} -> {m[-1]} over '
            f'{len(m) - 1} blocks, max delta-deltahat {max(gaps)}'
        )
    cm = control['floor_log2_Phi_margins']
    print(f'control_3_2__0: floor_log2_Phi {cm[0]} -> {cm[-1]} (falls)')
    print(f'CHECKS={CHECKS} FAILURES={FAILURES}')
    return 0 if FAILURES == 0 else 1


if __name__ == '__main__':
    raise SystemExit(main())
