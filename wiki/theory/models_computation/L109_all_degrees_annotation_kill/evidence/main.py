#!/usr/bin/env python3
"""Evidence for L109 (all-degrees annotation kill).

What this checks
----------------
1. Engine battery: the two-ones class closed form s = 2^{q-1} U(g)
   against an independent bit-lifting bijection for ALL
   1 <= q < j <= J (J = 24 quick / 40 full) on all three rigs, with
   orbit-simulation cross-checks riding every certificate witness.
2. Certificate grid: for every rig (m, b) in {(3,1), (3,-1), (5,1)}
   x modulus x degree in the job set (quick: 22 jobs with M <= 8,
   d <= 4; full: the complete 103-job grid, 3 rigs x 11 moduli x
   d in {1, 2, 3} plus d = 4 at M in {2, 3, 4, 8} on the Terras
   rig), the co-cell constant-k two-ones grid is built, every
   witness passes the per-witness engine assertions (defining
   congruence, rho closed form, dip positivity, identity (*),
   t = 0 bound, N_p = s_p by direct recomputation, orbit simulation
   at j <= 220), and an integer Fredholm vector y with y^T A = 0
   and y^T s != 0 is found and exactly verified — so NO polynomial
   L(x, y, z) of total degree <= d fits (j, a, val) -> s_p on the
   witness set, and (N_p = s_p there) none fits N_p either.
3. Prose grid: one instance re-run with the a-priori column count
   T = (d + 1)^2 in place of the machine bound
   T = max((n_mono + 3) // 2, d + 2) — both grids certify.
4. Verbatim-uniformity probes: full certificates on rigs BEYOND the
   statement's three ((5,-1), (7,1) quick; plus (7,-1), (9,1),
   (11,-1) full), supporting the "works verbatim for every odd
   m >= 3, b = +-1" clause.
5. Fixed-q positive control: on a fixed-q column the annotation IS
   exactly affine, s = alpha val + (beta - alpha) 2^{q-1} — the
   kill is a two-parameter phenomenon and the solver accepts the
   one-parameter family.
6. Mutation falsifiability: (a) a planted degree-2 polynomial's
   values on a real witness grid are reported FEASIBLE (the
   pipeline can accept); (b) a corrupted class value (u -> u + 1)
   fails the defining congruence; (c) a tampered Fredholm vector is
   REJECTED by the exact verifier; (d) an off-cell witness (j
   shifted by one) is caught by the co-cell/stratum assertions —
   the single-signature hypothesis has teeth.

Exact integer/Fraction arithmetic only; deterministic. Built on the
shared ``tools`` harness; the word/grid machinery lives in
util/annotation.py. Exit 0 iff all checks pass.

Runtime: ~0.2 s (--quick), ~0.9 s (default = full).
"""

from __future__ import annotations

import sys
from fractions import Fraction
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))

from util.annotation import (
    build_grid,
    class_by_lifting,
    fredholm_witness,
    least_threshold,
    monomial_row,
    monomials,
    parity_word,
    rho_of_word,
    stratum_k,
    two_ones_word,
    u_of_g,
    verify_fredholm,
)

from tools import Checker, evidence_parser

RIGS = [(3, 1), (3, -1), (5, 1)]
FULL_MODULI = [2, 3, 4, 5, 6, 8, 9, 12, 16, 24, 30]
QUICK_MODULI = [2, 3, 4, 8]


def _require(condition: bool, message: object = 'check failed') -> None:
    """Raise AssertionError when condition fails (active under python -O)."""
    if not condition:
        raise AssertionError(message)


def strict_witness_data(q: int, j: int, m: int, b: int, M: int) -> dict[str, Any]:
    """Compute and -O-safely verify all per-witness engine assertions."""
    g = j - q
    u = u_of_g(g, m, b)
    mod = 1 << (g + 1)
    _require(u % 2 == 1 and 0 < u < mod, 'U(g) not an odd residue')
    _require((m * u + b) % mod == (1 << g) % mod, 'defining congruence')
    s = (1 << (q - 1)) * u
    w = two_ones_word(q, j)
    rho = rho_of_word(w, m, b)
    _require(rho == b * (m * (1 << (q - 1)) + (1 << (j - 1))), 'rho closed form')
    dp = (1 << j) - m * m
    _require(dp > 0, 'not a dip word')
    val = (1 << (q - 1)) + (1 << (j - 1))
    num = m * u - ((1 << g) - b)
    den = 1 << (g + 1)
    _require(num % den == 0, 'stratum index not integral')
    k = stratum_k(g, m, b)
    _require(0 <= k < m, 'stratum index out of range')
    _require(m * s == (1 + 2 * k) * (1 << (j - 1)) - b * (1 << (q - 1)), '(*)')
    if b == 1:
        _require(m * (1 << (q - 1)) + m * m < (1 << (j - 1)), 't = 0 bound')
    else:
        _require(rho <= 0, 'b = -1 sign')
    _require(s * dp > rho, 'cut below the representative')
    _require(s >= 1 and dp > 0, 'least_threshold domain')
    _require(least_threshold(s, j, dp, rho) == s, 'N != s')
    if j <= 220:
        _require(tuple(parity_word(s, j, m, b)) == w, 'simulation mismatch')
    return {
        'q': q,
        'j': j,
        's': s,
        'val': val,
        'k': k,
        'sig': (j % M, 2 % M, val % M),
    }


def strict_build_certificate(
    m: int,
    b: int,
    M: int,
    d: int,
    pairs: list[tuple[int, int]] | None = None,
) -> dict[str, Any]:
    """Build and -O-safely verify one Fredholm infeasibility certificate."""
    if pairs is None:
        _, _, g0, _, pairs = build_grid(m, b, M, d)
        if b == -1:
            _require(stratum_k(g0, m, b) == m - 1, 'b = -1 stratum must be m - 1')
    wits = [strict_witness_data(q, j, m, b, M) for (q, j) in pairs]
    sig0, k0 = wits[0]['sig'], wits[0]['k']
    _require(all(wd['sig'] == sig0 for wd in wits), 'co-cell violation')
    _require(all(wd['k'] == k0 for wd in wits), 'stratum violation')
    if b == -1:
        _require(k0 != 0, 'b = -1 needs a k != 0 stratum')
    mono = monomials(d)
    rows = [monomial_row(wd['j'], 2, wd['val'], mono) for wd in wits]
    svec = [wd['s'] for wd in wits]
    y = fredholm_witness(rows, svec)
    _require(y is not None, f'system unexpectedly FEASIBLE {(m, b, M, d)}')
    _require(verify_fredholm(rows, svec, y), 'Fredholm vector fails')
    return {
        'rig': (m, b),
        'M': M,
        'degree': d,
        'k': k0,
        'alpha': Fraction(1 + 2 * k0, m),
        'beta': Fraction(-b, m),
        'witnesses': [(wd['q'], wd['j']) for wd in wits],
        'rows': rows,
        'svec': svec,
        'y': y,
    }


def jobs_for(full: Any) -> Any:
    """Compute jobs for."""
    if full:
        jobs = [(m, b, M, d) for (m, b) in RIGS for M in FULL_MODULI for d in (1, 2, 3)]
        jobs += [(3, 1, M, 4) for M in (2, 3, 4, 8)]
    else:
        jobs = [(m, b, M, d) for (m, b) in RIGS for M in QUICK_MODULI for d in (1, 2)]
        jobs += [(3, 1, 3, 3), (3, 1, 2, 4)]
    return jobs


def check_battery(checker: Checker, j_max: Any) -> None:
    """Check battery."""
    n_checked = 0
    for m, b in RIGS:
        for j in range(2, j_max + 1):
            for q in range(1, j):
                w = two_ones_word(q, j)
                s_closed = (1 << (q - 1)) * u_of_g(j - q, m, b)
                if class_by_lifting(w, m, b) != s_closed:
                    checker.check('(E1) closed form vs bit-lifting', False)
                    return
                n_checked += 1
    checker.check(
        f'(E1) closed form vs independent bit-lifting, all '
        f'1 <= q < j <= {j_max}, 3 rigs ({n_checked} words)',
        True,
    )


def check_certificates(checker: Checker, full: bool) -> None:
    """Verify Fredholm infeasibility certificates across the job grid."""
    jobs = jobs_for(full)
    strata = []
    for m, b, M, d in jobs:
        cert = strict_build_certificate(m, b, M, d)
        strata.append((m, b, cert['k']))
    checker.check(
        f'(i)/(ii) every grid infeasible with verified Fredholm '
        f'witness, N = s per witness ({len(jobs)} instances)',
        True,
    )
    checker.check(
        '(E2) b = -1 instances all sit on the k = m - 1 stratum',
        all(k == m - 1 for (m, b, k) in strata if b == -1),
    )


def check_prose_grid(checker: Checker) -> None:
    """Verify the a-priori prose grid T = (d + 1)^2 also certifies."""
    m, b, M, d = 3, 1, 3, 2
    big_d, q0, g0, t_machine, _ = build_grid(m, b, M, d)
    t_prose = (d + 1) ** 2
    j0 = q0 + g0
    pairs = [(q, j0 + big_d * t) for q in (q0, q0 + big_d) for t in range(t_prose + 1)]
    cert = strict_build_certificate(m, b, M, d, pairs=pairs)
    checker.check(
        f'(T) prose grid T = (d+1)^2 = {t_prose} also certifies '
        f'(machine grid uses T = {t_machine})',
        len(cert['witnesses']) == 2 * (t_prose + 1),
    )


def check_uniformity(checker: Checker, full: bool) -> None:
    """Verify certificates on rigs beyond the three in the statement."""
    probes = [(5, -1), (7, 1)]
    if full:
        probes += [(7, -1), (9, 1), (11, -1)]
    for m, b in probes:
        for d in (1, 2):
            strict_build_certificate(m, b, 3, d)
    checker.check(
        '(verbatim) certificates on rigs beyond the three: '
        + ', '.join(f'({m},{b:+d})' for (m, b) in probes),
        True,
    )


def check_fixed_q_column(checker: Checker) -> None:
    """Verify the positive control that fixed-q columns are affine in val."""
    m, b, M, d = 3, 1, 4, 1
    big_d, q0, g0, t_bound, _ = build_grid(m, b, M, d)
    j0 = q0 + g0
    pairs = [(q0, j0 + big_d * t) for t in range(t_bound + 1)]
    wits = [strict_witness_data(q, j, m, b, M) for (q, j) in pairs]
    k = wits[0]['k']
    # s = alpha val + (beta - alpha) 2^{q-1} with alpha = (1+2k)/m,
    # beta = -b/m, exactly, on the fixed-q column
    ok = all(
        m * wd['s'] == (1 + 2 * k) * wd['val'] + (-b - (1 + 2 * k)) * (1 << (q0 - 1))
        for wd in wits
    )
    checker.check(
        '(scope) fixed-q column IS affine in val (the kill is a '
        'two-parameter phenomenon)',
        ok,
    )


def check_mutations(checker: Checker) -> None:
    """Verify all four falsifiability mutation controls."""
    m, b, M, d = 3, 1, 4, 2
    _, _, _, _, pairs = build_grid(m, b, M, d)
    wits = [strict_witness_data(q, j, m, b, M) for (q, j) in pairs]
    mono = monomials(d)
    rows = [monomial_row(wd['j'], 2, wd['val'], mono) for wd in wits]
    planted = [3 + 2 * wd['j'] - wd['val'] + 5 * wd['val'] ** 2 for wd in wits]
    checker.check(
        '(mut-a) planted degree-2 polynomial reported FEASIBLE (no over-rejection)',
        fredholm_witness(rows, planted) is None,
    )
    u = u_of_g(10, 3, 1) + 1
    mod = 1 << 11
    checker.check(
        '(mut-b) corrupted class value u + 1 fails the defining congruence',
        not (u % 2 == 1 and (3 * u + 1) % mod == (1 << 10) % mod),
    )
    svec = [wd['s'] for wd in wits]
    y = fredholm_witness(rows, svec)
    _require(y is not None, 'expected Fredholm witness for unmutated grid')
    tampered = list(y)
    tampered[0] += 1
    checker.check(
        '(mut-c) tampered Fredholm vector rejected by the exact verifier',
        not verify_fredholm(rows, svec, tampered),
    )
    bad_pairs = list(pairs)
    q_last, j_last = bad_pairs[-1]
    bad_pairs[-1] = (q_last, j_last + 1)
    try:
        strict_build_certificate(m, b, M, d, pairs=bad_pairs)
        off_cell_caught = False
    except AssertionError:
        off_cell_caught = True
    checker.check(
        '(mut-d) off-cell witness caught by the co-cell/stratum assertions',
        off_cell_caught,
    )


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'Verify L109: no fixed-modulus per-residue '
        'polynomial family of any degree represents '
        'the annotation maps s_p / N_p on dip words '
        '— exact Fredholm certificates on co-cell '
        'two-ones grids, three rigs and beyond.'
    ).parse_args()
    full = not arguments.quick
    checker = Checker()
    check_battery(checker, 40 if full else 24)
    check_certificates(checker, full)
    check_prose_grid(checker)
    check_uniformity(checker, full)
    check_fixed_q_column(checker)
    check_mutations(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
