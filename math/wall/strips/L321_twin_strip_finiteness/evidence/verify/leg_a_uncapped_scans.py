#!/usr/bin/env python3
"""L321 attack leg A: independent reproduction with UNCAPPED twin
scans -- the handoff concern was that clause (iv)'s survival maxima
ride on a step-cap-3000 fence disclosed only in the evidence
docstring. This leg removes the fence on the twin side entirely
(rides run to strip exit, guarded by the theorem's own horizon, so
the run simultaneously re-proves the cap pointwise) and stresses the
plus side at cap 10000 > 3000.

Own machinery throughout (map, strip test, ledger, cap test) --
nothing imported from the evidence estate.

What this checks (exit 0 iff all pass):
  1. Certificates: 3^53 > 2^84, 3^306 < 2^485, 5^59 < 2^137,
     9^153 < 2^485, 3^2 > 2^3, 3^7 > 2^11 (exact integers).
  2. Lambda ledger identity 2^k x_k = q^{O_k} x_0 + s c_k at every
     step of seeded random 40-bit orbits, q in {3, 5, 9}, both signs.
  3. UNCAPPED exhaustive twin scans (q = 3, odd x_0 < 4001,
     B in {1, 2}): every ride exits the strip (no fence), every exit
     obeys the integer cap test 102(k - B) < 485 2^B x_0, maxima
     exactly (15, 1223) and (119, 67) -- the statement's maxima are
     TRUE maxima, not fence artifacts.
  4. UNCAPPED twin window scans (odd x_0 < 2^14, (q, B) in
     {(3, 2), (5, 2), (9, 3)}): maxima exactly (119, 67),
     (29, 5557), (31, 13129), zero cap violations, with the general-q
     integer cap test den (k - B) < q num 2^B x_0 from the certified
     enclosures Lq < num/den.
  5. Plus window scans at cap 10000 (> the evidence's 3000): maxima
     exactly (52, 11691), (275, 27), (30, 15719) -- so the 3000
     fence never binds and the statement's plus maxima are true
     window maxima.
  6. Twin-cycle compliance: C5's word is (110)^inf; x_0 = 67 exits
     STRIP(2) at exactly k = 119 by an UPPER-side word test failure
     with the value alive; the 17-cycle drift margin certificate
     3^7 > 2^11 (and its per-period delta +7 L3 - 11 > 0).
  7. Vacuity: on T_+ the in-strip event Lambda_k > x_0 first occurs
     at (x_0, k) = (1, 5) with B = 2; on the twin the event
     Lambda_k >= x_0 never occurs in the uncapped exhaustive scan
     (positivity in action).

Runtime ~10 s. Deterministic (seeded), stdlib only.
"""

import random
import sys

CAP_ENCLOSURES = {3: (485, 306), 5: (137, 59), 9: (485, 153)}


def step(x, q, s):
    return (q * x + s) // 2 if x & 1 else x // 2


def ride(x0, q, s, b, cap=None):
    """(survival k, exit side): largest k with the word in STRIP(b)
    through time k, riding to strip exit when cap is None (twin side:
    the theorem horizon guards the loop -- an in-strip k at the
    horizon would refute L321 and raises)."""
    num, den = CAP_ENCLOSURES[q]
    x, pq, k = x0, 1, 0
    while True:
        if cap is not None and k >= cap:
            return k, 'cap'
        if cap is None:
            assert den * (k - b) < q * num * (1 << b) * x0, \
                'HORIZON BREACH: in-strip at k=%d for x0=%d (refutes ' \
                'the cap)' % (k, x0)
        if x & 1:
            pq *= q
        x = step(x, q, s)
        k += 1
        if k - b > 0 and pq < (1 << (k - b)):
            return k - 1, 'lower'
        if pq > (1 << (k + b)):
            return k - 1, 'upper'


def main():
    failures = 0

    def check(label, ok):
        nonlocal failures
        print(('PASS' if ok else 'FAIL'), label)
        if not ok:
            failures += 1

    # 1. certificates
    check('certificates: 3^53 > 2^84, 3^306 < 2^485, 5^59 < 2^137, '
          '9^153 < 2^485, 3^2 > 2^3, 3^7 > 2^11',
          3 ** 53 > 2 ** 84 and 3 ** 306 < 2 ** 485
          and 5 ** 59 < 2 ** 137 and 9 ** 153 < 2 ** 485
          and 3 ** 2 > 2 ** 3 and 3 ** 7 > 2 ** 11)

    # 2. ledger identity, own implementation
    rng = random.Random(1321)
    ok = True
    for q in (3, 5, 9):
        for s in (1, -1):
            for _ in range(25):
                x0 = rng.randrange(1, 1 << 40) | 1
                x, pq, c = x0, 1, 0
                for k in range(150):
                    if x & 1:
                        c = q * c + (1 << k)
                        pq *= q
                    x = step(x, q, s)
                    ok &= (x << (k + 1)) == pq * x0 + s * c
    check('Lambda ledger 2^k x_k = q^(O_k) x_0 + s c_k on 150 random '
          '40-bit orbits, q in {3, 5, 9}, both signs', ok)

    # 3. uncapped exhaustive twin scans
    for b, want in ((1, (15, 1223)), (2, (119, 67))):
        best, viol = (0, 0), 0
        num, den = CAP_ENCLOSURES[3]
        for x0 in range(1, 4001, 2):
            k, side = ride(x0, 3, -1, b)
            if k > best[0]:
                best = (k, x0)
            if not den * (k - b) < 3 * num * (1 << b) * x0:
                viol += 1
        check('UNCAPPED exhaustive twin scan B = %d: max exactly %s, '
              'every ride exits, zero cap violations' % (b, want),
              best == want and viol == 0)

    # 4 + 5. window scans
    expect = {(3, -1): (119, 67), (5, -1): (29, 5557),
              (9, -1): (31, 13129), (3, 1): (52, 11691),
              (5, 1): (275, 27), (9, 1): (30, 15719)}
    for q in (3, 5, 9):
        b = 3 if q == 9 else 2
        num, den = CAP_ENCLOSURES[q]
        for s in (-1, 1):
            best, viol, capped = (0, 0), 0, 0
            for x0 in range(1, 1 << 14, 2):
                if s == -1:
                    k, side = ride(x0, q, s, b)
                    if not den * (k - b) < q * num * (1 << b) * x0:
                        viol += 1
                else:
                    k, side = ride(x0, q, s, b, cap=10000)
                    if side == 'cap':
                        capped += 1
                if k > best[0]:
                    best = (k, x0)
            if s == -1:
                check('UNCAPPED twin window (q, B) = (%d, %d): max '
                      'exactly %s, zero violations' % (q, b, expect[(q, s)]),
                      best == expect[(q, s)] and viol == 0)
            else:
                check('plus window (q, B) = (%d, %d) at cap 10000 '
                      '(> the 3000 fence): max exactly %s, no ride '
                      'reaches the cap' % (q, b, expect[(q, s)]),
                      best == expect[(q, s)] and capped == 0)

    # 6. twin-cycle compliance
    x, word = 5, []
    for _ in range(90):
        word.append(x & 1)
        x = step(x, 3, -1)
    check('C5 word is (110)^inf from x = 5 (and returns to 5)',
          word == [1, 1, 0] * 30 and x == 5)
    k67, side67 = ride(67, 3, -1, 2)
    x = 67
    for _ in range(121):
        x = step(x, 3, -1)
    check('x_0 = 67 exits STRIP(2) at exactly k = 119 on the UPPER '
          'side (word-exit) with the value alive',
          (k67, side67) == (119, 'upper') and x >= 1)
    check('17-cycle drift certificate: +7 L3 - 11 > 0 by 3^7 > 2^11 '
          '(the razor-thin compliance margin 2187 > 2048)',
          3 ** 7 == 2187 > 2048 == 2 ** 11)

    # 7. vacuity
    first = None
    for x0 in range(1, 1 << 14, 2):
        x, pq, c = x0, 1, 0
        for k in range(1, 300):
            if x & 1:
                c = 3 * c + (1 << (k - 1))
                pq *= 3
            x = step(x, 3, 1)
            if (k - 2 > 0 and pq < (1 << (k - 2))) or pq > (1 << (k + 2)):
                break
            if c > x0 * pq:
                if first is None:
                    first = (x0, k)
                break
        if first:
            break
    check('plus vacuity witness: in-strip Lambda_k > x_0 first at '
          '(1, 5), B = 2', first == (1, 5))
    events = 0
    for x0 in range(1, 4001, 2):
        x, pq, c, k = x0, 1, 0, 0
        while True:
            if x & 1:
                c = 3 * c + (1 << k)
                pq *= 3
            x = step(x, 3, -1)
            k += 1
            if (k - 2 > 0 and pq < (1 << (k - 2))) or pq > (1 << (k + 2)):
                break
            if c >= x0 * pq:
                events += 1
                break
    check('twin: zero in-strip Lambda_k >= x_0 events, UNCAPPED '
          'exhaustive x_0 < 4001 at B = 2', events == 0)

    print('leg A verdict:',
          'MAXIMA TRUE, FENCE NEVER BINDS' if failures == 0
          else '%d failed' % failures)
    return 0 if failures == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
