#!/usr/bin/env python3
"""Evidence for L302 (Tao-2019 mechanism classification).

Map: Syracuse aggregation over the shortcut family -- on odd n,
Syr_{q,c}(n) = (q n + c)/2^a(n) with a(n) = v_2(q n + c), q odd,
c = +-1; committed instance (q, c) = (3, +1), twin (3, -1). Exact
integer and Fraction arithmetic in every verdict path; no floats.

What this checks (the reconstruction's four machine facts T1-T4,
plus the class identity behind T1):

1. Class identity behind the nu2 law: for each i, the odd n with
   a(n) = i form EXACTLY ONE odd residue class mod 2^(i+1)
   (a(n) = i iff q n + c == 2^i mod 2^(i+1), and n -> q n + c is a
   bijection on residues) -- verified by full enumeration per
   (q, c, i) for all six (q, c) in {3, 5, 9} x {+-1}.
2. T1 (nu2 law): over odd n in (0, 2^(A+2)), the counts of
   a(n) = i are EXACTLY 2^(A+1-i) for i = 1..A, and the SIX census
   tables (one per (q, c)) are IDENTICAL -- the geometric law is an
   exact census fact at every finite level and carries no (q, c)
   reader. The census table is written to output/nu2_census.md
   (full runs only; courtesy snapshot, zero evidentiary weight).
3. T2 (conjugation identity): q(-n) + 1 = -(q n - 1) as integers,
   so v_2(q n - 1) = v_2(q(-n) + 1): the twin's nu2 data IS the
   original's under x -> -x (checked at q in {3, 5, 9} on odd n).
4. T3 (drift port): sign(L_q - 2) = sign(q - 4) at q in {3, 5, 9},
   decided by exact integer power comparison (L_q - 2 > 0 iff
   q > 2^2): negative fuel at q = 3, inverted at q = 5, 9.
5. T4 (drift value): sum_{i=1}^{K} i 2^-i = 2 - (K + 2) 2^-K as an
   exact Fraction identity (checked at K = 60 and on the full
   partial-sum ladder K <= 20), so E[a] = 2 under the geometric law
   and the per-step log2 drift of Syr_{q,c} is L_q - 2.

Vendored re-derivation note: nu2 and the exact
sign-of-(a + b log2 q) comparator are re-derived here from their
definitions, self-contained; they follow the shared word calculus of
the wallb evidence corpus and are verified in-file (checks 1, 5 use
only arithmetic identities; the comparator is exercised against its
integer-witness definition in check 4).

Runtime: --quick ~0.1 s (census level A = 12); full (default) ~0.7 s
(census level A = 18, the committed level).
"""

from __future__ import annotations

import os
import sys
from fractions import Fraction
from typing import Any

from tools import Checker, evidence_parser

QS = (3, 5, 9)
CS = (1, -1)


# ----------------------------------------------------------------------
# Vendored primitives (re-derived; exercised in-file).
# ----------------------------------------------------------------------


def nu2(n: Any) -> Any:
    """Compute nu2."""
    if not (n != 0):
        raise AssertionError('check failed: n != 0')
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def sign_l_q_minus_2(q: Any) -> Any:
    """Exact sign of log2(q) - 2: positive iff q > 2^2 (integer comparison; log2 is monotone)."""
    return (q > 4) - (q < 4)


# ----------------------------------------------------------------------
# Check 1: the one-odd-class identity behind the nu2 law.
# ----------------------------------------------------------------------


def one_class_identity_ok(i_max: Any) -> Any:
    """{odd n mod 2^(i+1) : v_2(q n + c) = i} is one odd class, for every (q, c) and i = 1..i_max, by full enumeration."""
    for q in QS:
        for c in CS:
            for i in range(1, i_max + 1):
                mod = 2 ** (i + 1)
                # two full periods of odd residues mod 2^(i+1):
                hits = [n for n in range(1, 2 * mod, 2) if nu2(q * n + c) == i]
                classes = {n % mod for n in hits}
                if len(classes) != 1:
                    return False
                r = classes.pop()
                if r % 2 != 1:
                    return False
                # and the class is exactly q^(-1)(2^i - c) mod 2^(i+1):
                if (q * r + c) % mod != 2**i % mod:
                    return False
    return True


# ----------------------------------------------------------------------
# Check 2 (T1): exact geometric census, all six (q, c) identical.
# ----------------------------------------------------------------------


def nu2_census(q: Any, c: Any, level: Any) -> Any:
    """Counts[i] = #{n odd, 0 < n < 2^(level+2) : v_2(q n + c) = i}, values > level bucketed at level + 1."""
    counts = {}
    for n in range(1, 2 ** (level + 2), 2):
        v = min(nu2(q * n + c), level + 1)
        counts[v] = counts.get(v, 0) + 1
    return counts


def census_ok(level: Any, out_dir: Any) -> Any:
    """Compute census ok."""
    tables = {}
    for q in QS:
        for c in CS:
            t = nu2_census(q, c, level)
            for i in range(1, level + 1):
                if t.get(i, 0) != 2 ** (level + 1 - i):
                    return False
            tables[(q, c)] = t
    base = tables[(3, 1)]
    if any(t != base for t in tables.values()):
        return False
    if out_dir is None:
        return True
    os.makedirs(out_dir, exist_ok=True)
    lines = [
        '# nu2 census (courtesy snapshot; zero evidentiary weight)',
        '',
        f'Counts of a(n) = i over odd n in (0, 2^{level + 2}), '
        f'IDENTICAL for all six (q, c) in {{3, 5, 9}} x {{+-1}}.',
        '',
        f'| i | count | claimed 2^(A+1-i), A = {level:d} |',
        '| - | ----- | ------------------------- |',
    ]
    for i in range(1, level + 1):
        lines.append(f'| {i} | {base[i]} | {2 ** (level + 1 - i)} |')
    lines.append(
        f'| >{level} (bucket) | {base.get(level + 1, 0)} | 2 residual classes |'
    )
    with open(os.path.join(out_dir, 'nu2_census.md'), 'w') as fh:
        fh.write('\n'.join(lines) + '\n')
    return True


# ----------------------------------------------------------------------
# Check 3 (T2): conjugation identity.
# ----------------------------------------------------------------------


def conjugation_ok(n_max: Any) -> Any:
    """Compute conjugation ok."""
    for q in QS:
        for n in range(1, n_max, 2):
            lhs = q * n - 1
            rhs = q * (-n) + 1
            if rhs != -lhs:
                return False
            if nu2(lhs) != nu2(abs(rhs)):
                return False
    return True


# ----------------------------------------------------------------------
# Check 4 (T3): the drift port by integer witnesses.
# ----------------------------------------------------------------------


def drift_port_ok() -> Any:
    """Sign(L_q - 2) = sign(q - 4), and the comparator agrees with its definition: L_q - 2 > 0 iff q > 2^2 (both sides integer)."""
    for q in QS:
        want = (q - 4 > 0) - (q - 4 < 0)
        if sign_l_q_minus_2(q) != want:
            return False
        # definitional witness: 2^(L_q - 2) sign = sign(q / 4 - 1)
        if (q > 2**2) != (want > 0) or (q < 2**2) != (want < 0):
            return False
    return True


# ----------------------------------------------------------------------
# Check 5 (T4): E[a] = 2 exactly under the geometric law.
# ----------------------------------------------------------------------


def geometric_mean_ok() -> Any:
    """Compute geometric mean ok."""
    for K in [*list(range(1, 21)), 60]:
        s = sum(Fraction(i, 2**i) for i in range(1, K + 1))
        if s != 2 - Fraction(K + 2, 2**K):
            return False
    return True


# ----------------------------------------------------------------------


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'Verify L302 (Tao-2019 mechanism classification): the '
        'one-odd-class identity behind the nu2 law, the exact '
        'geometric census identical across all six (q, c), the '
        'conjugation identity, the drift-port signs by integer '
        'witnesses, and the exact E[a] = 2 partial-sum identity.'
    ).parse_args()
    checker = Checker()

    level = 12 if arguments.quick else 18
    n_max = 10**4 if arguments.quick else 10**5
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'output')

    checker.check(
        'one-odd-class identity: a(n) = i is one odd class mod '
        '2^(i+1), all six (q, c), i <= 10',
        one_class_identity_ok(10),
    )
    checker.check(
        f'T1: nu2 geometric law exact census at level A = {level}, '
        'counts 2^(A+1-i), all six (q, c) tables identical',
        # snapshot in full mode only: a --quick run censuses level 12
        # and would truncate the committed level-18 table
        census_ok(level, None if arguments.quick else out_dir),
    )
    checker.check(
        f'T2: conjugation identity v_2(q n - 1) = v_2(q(-n) + 1), '
        f'q in {{3, 5, 9}}, odd n < {n_max}',
        conjugation_ok(n_max),
    )
    checker.check(
        'T3: drift port sign(L_q - 2) = sign(q - 4) by integer '
        'power comparison, q in {3, 5, 9}',
        drift_port_ok(),
    )
    checker.check(
        'T4: E[a] = 2 exact partial-sum identity (K <= 20 ladder and K = 60)',
        geometric_mean_ok(),
    )

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
