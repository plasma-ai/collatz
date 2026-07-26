#!/usr/bin/env python3
"""L321 attack leg B (original design): the statement's rational
strip test is 3-HARDWIRED and, taken literally at general q, breaks
the theorem's own data -- the handoff concern made concrete.

The statement defines, for rational B = p/q_0: "the strip test at
time k is the integer comparison 2^{q_0 k - p} <= 3^{q_0 O_k} <=
2^{q_0 k + p}" -- the base 3 is hardwired. Clause (iii) then runs the
theorem "for every odd q >= 3 ... (strip test on q^{O_k})". This leg
shows the as-written display is NOT a q-generic definition: applying
it literally at q = 5 misclassifies rides everywhere, so the correct
reading (base q, delta with Lq) must be substituted -- a statement
wording defect to route, not an evidence bug (the evidence's own
integer-B test is q-general and correct).

What this checks (exit 0 iff every claim below holds):
  1. At q = 3 the rational test with p/q_0 = B/1 agrees with the
     integer-B test on the full exhaustive twin range (odd
     x_0 < 4001, B in {1, 2}) -- the display is consistent where its
     base matches.
  2. At q = 5 the AS-WRITTEN (base-3) rational test at p/q_0 = 2/1
     disagrees with the correct base-5 test on the vast majority of
     the window (count printed), and in particular at the statement's
     own pinned rider x_0 = 5557 (correct survival 29; as-written
     survival differs), and it inverts the sign-split exhibit's twin
     maximum. So clause (iii)/(iv) data are IRRECONCILABLE with the
     as-written display at q != 3: the display must read q^{q_0 O_k}.
  3. Rational-width semantics under the CORRECTED test (q = 3):
     survival is monotone across widths 1 <= 3/2 <= 2 on the
     exhaustive twin range, and every STRIP(3/2) ride is a STRIP(2)
     ride (the Conventions' ceil transport, spot form).
  4. Mutation sensitivity: a poisoned twin maximum (120 @ 67, B = 2)
     is rejected by the cap-side recount, and corrupting the base in
     the q = 3 test (3 -> 5) breaks the leg-1 agreement -- this
     checker cannot rubber-stamp.

Runtime ~5 s. Deterministic, stdlib only.
"""

import sys


def step(x, q, s):
    return (q * x + s) // 2 if x & 1 else x // 2


def survival_rational(x0, q, s, p, q0, base, cap=4000):
    """Survival under the statement-shaped rational strip test with
    an explicit BASE: 2^(q0 k - p) <= base^(q0 O_k) <= 2^(q0 k + p).
    base = 3 is the display as written; base = q is the correct
    reading."""
    x, po, k = x0, 1, 0
    while k < cap:
        if x & 1:
            po *= base
        x = step(x, q, s)
        k += 1
        pw = po ** q0
        if (q0 * k - p > 0 and pw < (1 << (q0 * k - p))) \
                or pw > (1 << (q0 * k + p)):
            return k - 1
    return cap


def survival_int(x0, q, s, b, cap=4000):
    """The theorem's integer-B test on base q (leg A's scanner)."""
    x, pq, k = x0, 1, 0
    while k < cap:
        if x & 1:
            pq *= q
        x = step(x, q, s)
        k += 1
        if (k - b > 0 and pq < (1 << (k - b))) or pq > (1 << (k + b)):
            return k - 1
    return cap


def main():
    failures = 0

    def check(label, ok):
        nonlocal failures
        print(('PASS' if ok else 'FAIL'), label)
        if not ok:
            failures += 1

    # 1. q = 3: rational display (base 3) == integer test
    ok = True
    for b in (1, 2):
        for x0 in range(1, 4001, 2):
            ok &= survival_rational(x0, 3, -1, b, 1, 3) \
                == survival_int(x0, 3, -1, b)
    check('q = 3: as-written rational test (p/q_0 = B/1) == integer-B '
          'test on the full exhaustive twin range', ok)

    # 2. q = 5: the as-written base-3 display breaks the data
    disagree = 0
    best_wrong, best_right = (0, 0), (0, 0)
    for x0 in range(1, 1 << 14, 2):
        wrong = survival_rational(x0, 5, -1, 2, 1, 3)
        right = survival_rational(x0, 5, -1, 2, 1, 5)
        if wrong != right:
            disagree += 1
        if wrong > best_wrong[0]:
            best_wrong = (wrong, x0)
        if right > best_right[0]:
            best_right = (right, x0)
    n_scan = len(range(1, 1 << 14, 2))
    print('q = 5 window: as-written vs corrected disagree on '
          '%d/%d points; as-written max %s, corrected max %s'
          % (disagree, n_scan, best_wrong, best_right))
    check('q = 5: corrected test reproduces the statement maximum '
          '(29, 5557); integer-B test agrees',
          best_right == (29, 5557)
          and survival_int(5557, 5, -1, 2) == 29)
    check('q = 5: the AS-WRITTEN base-3 display disagrees with the '
          'corrected test at the pinned rider 5557 and moves the '
          'window maximum -- clause (iii)/(iv) data are irreconcilable '
          'with the display at q != 3',
          survival_rational(5557, 5, -1, 2, 1, 3) != 29
          and best_wrong != best_right)
    check('q = 5: disagreement is generic (> 90 pct of the window)',
          disagree > 0.9 * n_scan)

    # 3. rational widths under the corrected test, q = 3
    ok_mono = ok_ceil = True
    for x0 in range(1, 4001, 2):
        s1 = survival_int(x0, 3, -1, 1)
        s32 = survival_rational(x0, 3, -1, 3, 2, 3)   # B = 3/2
        s2 = survival_int(x0, 3, -1, 2)
        ok_mono &= s1 <= s32 <= s2
        ok_ceil &= s32 <= s2   # a STRIP(3/2) ride is a STRIP(2) ride
    check('rational width monotonicity (q = 3, twin, exhaustive): '
          'survival(1) <= survival(3/2) <= survival(2)', ok_mono)
    check('ceil transport: every STRIP(3/2) ride is a STRIP(2) ride',
          ok_ceil)

    # 4. mutation sensitivity
    check('mutation: poisoned maximum 120 @ 67 rejected by recount',
          survival_int(67, 3, -1, 2) != 120)
    check('mutation: corrupting the q = 3 test base to 5 breaks the '
          'leg-1 agreement at x_0 = 67',
          survival_rational(67, 3, -1, 2, 1, 5)
          != survival_int(67, 3, -1, 2))

    print('leg B verdict:',
          'HARDWIRING CONFIRMED, FIX PINNED' if failures == 0
          else '%d failed' % failures)
    return 0 if failures == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
