#!/usr/bin/env python3
"""Evidence for L43 (mod-2-refined affine measures UNSAT).

What this checks
----------------
1. Table validation: all 14 rows of the D and D' parameter tables
   word-stepped against the raw 2-tag simulators on a grid of cone
   points (4 x 4 quick, 8 x 8 full) — the tables are checked, not
   assumed.
2. (i) plain-affine D: the decrease system (11 decrease rows + 9
   nonneg = 20 constraints over 9 variables) is UNSAT; a Farkas
   dual is extracted and independently verified exactly.
3. (ii) mod-2 D: the decrease system (26 decrease rows + 18 nonneg
   = 44 constraints over 18 variables) is UNSAT with a verified
   Farkas dual; the pinned 7-constraint core (T1[i odd] corner,
   T3 v-slope, T6[i even] corner/u-slope/v-slope, T6[i odd] corner,
   T7[i odd] u-slope) is UNSAT, and dropping ANY single one of the
   seven makes it SAT with an exactly verified witness point
   (deletion-minimality). Full mode re-derives the core from the
   full system by the deletion filter and checks it equals the
   pinned seven.
4. (label-translation catch) the SEVEN constraints with the T1/T7
   sub-rows mistranslated to i EVEN are jointly SAT: a witness
   point is produced and verified exactly — the corrected core is
   the theorem, the mistranslated one is falsifiably NOT a core.
5. (iv) the soundness gate: D' is UNSAT for both classes (verified
   Farkas duals), REQUIRED since D' has immortal encoding orbits;
   and the plain-affine D' core is exactly {T2' corner, T5' corner}
   (UNSAT, and each singleton SAT), a DIFFERENT geometry from D's
   plain core, which lives on the odd-segment path (rows within
   {T1, T3, T6, T7}) — full mode re-derives both by the deletion
   filter.
6. Mutation falsifiability: (a) corrupting one nonzero coordinate
   of the verified mod-2 dual must fail verification; (b) mutating
   T6 to add 2 a's instead of 3 (a parity-stable growth row) must
   fail table validation against the simulator.

Exact Fraction/integer arithmetic only; deterministic. Built on the
shared ``tools`` harness; tables, encoding, simplex, and Farkas
machinery live in util/affine.py. Exit 0 iff all checks pass.

Runtime: ~0.13 s (--quick), ~0.22 s (default = full).
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))

from util.affine import (
    D_ROWS,
    ONE,
    build_system,
    farkas_dual,
    minimal_core,
    satisfies,
    solve,
    table_mismatches,
    verify_dual,
)

from tools import Checker, evidence_parser

# The corrected minimal core of the mod-2 D system, keyed by the
# constraint labels of util.affine.build_system (sub-rows labeled by
# the pre state's i-residue).
CORE_LABELS = [
    'T1: S1(i,j) i>=3 -> S1(i-2,j+1) [i%2=1] :: corner',
    'T3: S1(1,j) j>=1 -> S3(j,0) :: v-slope',
    'T6: S3(j,i) j>=1 -> S3(j-1,i+3) [i%2=0] :: corner',
    'T6: S3(j,i) j>=1 -> S3(j-1,i+3) [i%2=0] :: u-slope',
    'T6: S3(j,i) j>=1 -> S3(j-1,i+3) [i%2=0] :: v-slope',
    'T6: S3(j,i) j>=1 -> S3(j-1,i+3) [i%2=1] :: corner',
    'T7: S3(0,i) i>=1 -> S1(i+2,0) [i%2=1] :: u-slope',
]
# The same seven with the T1/T7 sub-rows mistranslated to i even —
# the pre-publication catch: this set is jointly SATISFIABLE.
MISTRANSLATED_LABELS = [
    'T1: S1(i,j) i>=3 -> S1(i-2,j+1) [i%2=0] :: corner',
    'T3: S1(1,j) j>=1 -> S3(j,0) :: v-slope',
    'T6: S3(j,i) j>=1 -> S3(j-1,i+3) [i%2=0] :: corner',
    'T6: S3(j,i) j>=1 -> S3(j-1,i+3) [i%2=0] :: u-slope',
    'T6: S3(j,i) j>=1 -> S3(j-1,i+3) [i%2=0] :: v-slope',
    'T6: S3(j,i) j>=1 -> S3(j-1,i+3) [i%2=1] :: corner',
    'T7: S3(0,i) i>=1 -> S1(i+2,0) [i%2=0] :: u-slope',
]
DP_CORE_LABELS = [
    "T2': S1(2,j) -> S2(j+1,0) :: corner",
    "T5': S2(1,i) -> S1(i+3,0) :: corner",
]


def select(cons: Any, labels: Any) -> Any:
    """Compute select."""
    by_label = {label: c for c in cons for label in (c[0],)}
    return [by_label[lab] for lab in labels]


def check_tables(checker: Checker, grid: Any) -> None:
    """Check tables."""
    for system in ('D', "D'"):
        checker.check(
            f'(tables) {system}: 7 rows x {grid * grid} cone points '
            'match the word simulator',
            table_mismatches(system, grid=grid) == [],
        )


def check_unsat(
    checker: Checker, system: Any, mod: Any, rows_want: Any, vars_want: Any, leg: Any
) -> Any:
    """Check unsat."""
    cons, names = build_system(system, mod)
    total = len(cons) + len(names)
    checker.check(
        f'{leg} {system} system shape: {len(cons)} decrease rows + '
        f'{len(names)} nonneg = {rows_want} constraints / '
        f'{vars_want} vars',
        total == rows_want and len(names) == vars_want,
    )
    sat, _ = solve(cons, len(names))
    dual = farkas_dual(cons, len(names))
    checker.check(
        f'{leg} {system} {"mod-2" if mod else "plain-affine"}: UNSAT '
        'with an independently verified Farkas dual',
        not sat and verify_dual(cons, dual),
    )
    return cons, names, dual


def check_core(checker: Checker, cons: Any, names: Any, full: Any) -> None:
    """Check core."""
    core = select(cons, CORE_LABELS)
    checker.check(
        '(ii) the corrected 7-constraint core is UNSAT', not solve(core, len(names))[0]
    )
    for k, lab in enumerate(CORE_LABELS):
        sub = core[:k] + core[k + 1 :]
        sat, x = solve(sub, len(names))
        checker.check(
            f'(ii) minimality: dropping [{lab.split(" :: ")[0]} :: '
            f'{lab.split(" :: ")[1]}] gives SAT (witness verified)',
            sat and satisfies(sub, x),
        )
    if full:
        derived = minimal_core(cons, len(names))
        checker.check(
            '(ii) full: deletion filter over all 26 decrease rows '
            're-derives exactly the pinned core',
            [c[0] for c in derived] == CORE_LABELS,
        )


def check_mistranslation(checker: Checker, cons: Any, names: Any) -> None:
    """Check mistranslation."""
    wrong = select(cons, MISTRANSLATED_LABELS)
    sat, x = solve(wrong, len(names))
    checker.check(
        '(catch) the mistranslated core (T1/T7 at i even) is jointly '
        'SAT — witness point verified exactly',
        sat and satisfies(wrong, x),
    )


def check_gate(checker: Checker, full: Any) -> None:
    """Check gate."""
    cons_p, names_p, _ = check_unsat(checker, "D'", None, 20, 9, '(iv)')
    check_unsat(checker, "D'", 2, 44, 18, '(iv)')
    core = select(cons_p, DP_CORE_LABELS)
    checker.check(
        "(iv) D' plain core {T2' corner, T5' corner}: UNSAT",
        not solve(core, len(names_p))[0],
    )
    for k, lab in enumerate(DP_CORE_LABELS):
        sat, _x = solve(core[:k] + core[k + 1 :], len(names_p))
        checker.check(
            f"(iv) D' core minimality: {lab.split(' :: ')[0]} alone dropped gives SAT",
            sat,
        )
    if full:
        cons_d, names_d = build_system('D', None)
        core_d = minimal_core(cons_d, len(names_d))
        rows_d = {c[0].split(':')[0] for c in core_d}
        core_dp = minimal_core(cons_p, len(names_p))
        checker.check(
            "(iv) full: D's plain core lives on the odd-segment path "
            "(rows within {T1, T3, T6, T7}); D''s is exactly "
            "{T2' corner, T5' corner} on the even branch",
            rows_d <= {'T1', 'T3', 'T6', 'T7'}
            and [c[0] for c in core_dp] == DP_CORE_LABELS,
        )


def check_mutations(checker: Checker) -> None:
    """Check mutations."""
    cons, names = build_system('D', 2)
    dual = farkas_dual(cons, len(names))
    if not (dual is not None):
        raise AssertionError('check failed: dual is not None')
    k = next(i for i, y in enumerate(dual) if y != 0)
    corrupted = list(dual)
    corrupted[k] = corrupted[k] + ONE
    checker.check(
        '(mutation) corrupting one dual coordinate fails verification',
        verify_dual(cons, dual) and not verify_dual(cons, corrupted),
    )
    rows = [
        (lab, pre, ('S3', (2, 1, 0), post[2]) if lab.startswith('T6') else post)
        for lab, pre, post in D_ROWS
    ]
    checker.check(
        "(mutation) T6 growing by 2 a's instead of 3 fails table validation",
        table_mismatches('D', rows=rows, grid=4) != [],
    )


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'Verify L43: mod-2-refined per-shape affine measures admit no '
        'R-relative termination certificate for D — exact UNSAT with '
        'verified Farkas duals, the corrected 7-constraint core, the '
        "label-translation catch, and the D' soundness gate."
    ).parse_args()
    full = not arguments.quick
    checker = Checker()
    check_tables(checker, 8 if full else 4)
    check_unsat(checker, 'D', None, 20, 9, '(i)')
    cons, names, _ = check_unsat(checker, 'D', 2, 44, 18, '(ii)')
    check_core(checker, cons, names, full)
    check_mistranslation(checker, cons, names)
    check_gate(checker, full)
    check_mutations(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
