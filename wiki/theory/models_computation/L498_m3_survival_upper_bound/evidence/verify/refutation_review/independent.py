#!/usr/bin/env python3
"""Reviewer's independent reproduction leg for L498 (refutation charge).

Routes chosen to differ structurally from the author's evidence/main.py:

  * N3(k) by a state DP over (level, ones-count a) with the survival
    test 3^a > 2^i applied directly per state -- no excess coordinate,
    no nu3 shift bookkeeping, no L47(ii) matrices, no hard-coded prefix;
    cross-checked by raw enumeration of all 2^k words for k <= 20.
  * The three big-integer inequalities (I1, I2, the two isolating
    endpoints) by (1) native big-integer comparison written afresh and
    (2) high-precision decimal logarithms with an explicit error margin.
  * nu3(k) by float logarithm + exact integer correction (not the
    author's incremental power loop); the Beatty floor swept to 10^5
    and its minimum slack located.
  * The tilt minimizer checked by sign of the derivative and by
    sampling; the tilt inequality direction checked at t < 1 (where it
    must fail) as a control.
  * Chain (a), (b), the r3^k form and the consequence sentence checked
    exactly for k <= 600; the margin log(R^k / N3(k)^65) tracked.
  * The proof-page commentary sentence "any strict improvement of the
    rate bound must re-consume prefix structure" probed with the next
    convergent 306/485 of log_3 2.

Exact arithmetic only where a verdict is asserted; floats are used only
to pick candidates that are then confirmed exactly.
"""

import math
import sys
from decimal import Decimal, getcontext
from fractions import Fraction

R = Fraction(65**65, 24**24 * 41**41)
FAILS = []


def check(name, ok, detail=''):
    tag = 'ok' if ok else 'FAIL'
    print(f'  [{tag}] {name}' + (f' -- {detail}' if detail else ''))
    if not ok:
        FAILS.append(name)
    return ok


# ---------------------------------------------------------------------
# nu3 by an independent primitive: float log guess, exact correction.
def nu3_by_log(k):
    a = int(math.floor(k * math.log(2) / math.log(3))) + 1
    # exact correction in both directions
    while 3**a <= 2**k:
        a += 1
    while a > 0 and 3**(a - 1) > 2**k:
        a -= 1
    return a


# ---------------------------------------------------------------------
# N3(k) by state DP over (level i, ones-count a), survival test direct.
def n3_state_dp(kmax):
    counts = []
    pow2 = 1
    pow3 = [3**a for a in range(kmax + 2)]
    state = {0: 1}                       # level 0: empty word, a = 0
    for i in range(1, kmax + 1):
        pow2 *= 2
        new = {}
        for a, c in state.items():
            for v in (0, 1):
                a2 = a + v
                if pow3[a2] > pow2:      # survival at level i, directly
                    new[a2] = new.get(a2, 0) + c
        state = new
        counts.append(sum(state.values()))
    return counts


def n3_brute(k):
    pow2 = [2**i for i in range(k + 1)]
    pow3 = [3**a for a in range(k + 1)]
    n = 0
    for w in range(1 << k):
        a = 0
        ok = True
        for i in range(1, k + 1):
            a += (w >> (i - 1)) & 1
            if pow3[a] <= pow2[i]:
                ok = False
                break
        if ok:
            n += 1
    return n


def tail(k, A):
    return sum(math.comb(k, a) for a in range(A, k + 1))


def main():
    print('== Route 1: N3(k) by state DP vs raw enumeration (k <= 20) ==')
    KMAX = 600
    counts = n3_state_dp(KMAX)
    brute = [n3_brute(k) for k in range(1, 21)]
    check('state DP == raw enumeration for k = 1..20', counts[:20] == brute,
          f'dp={counts[:14]} brute={brute[:14]}')
    print('  N3(1..14) =', counts[:14])
    print('  N3(600)   has', len(str(counts[599])), 'decimal digits')

    print('== Route 2: nu3 by log+correction; Beatty floor ==')
    KSWEEP = 100_000
    nu = [nu3_by_log(k) for k in range(1, KSWEEP + 1)]
    slack = [65 * nu[k - 1] - 41 * k for k in range(1, KSWEEP + 1)]
    m = min(slack)
    argm = [k for k in range(1, KSWEEP + 1) if slack[k - 1] == m]
    check(f'65 nu3(k) >= 41 k + 1 for k <= {KSWEEP}', m >= 1,
          f'min slack {m} at k={argm[:5]}')
    print(f'  min of 65 nu3(k) - 41 k over k <= {KSWEEP}: {m} at k = {argm[:5]}'
          f' (nu3({argm[0]}) = {nu[argm[0]-1]})')
    # the "+1" is attained: 65*12 - 41*19 = 1 (consecutive convergents)
    check('floor attained with equality at k = 19 (nu3(19) = 12)',
          nu[18] == 12 and 65 * 12 - 41 * 19 == 1)
    # control: 42 in place of 41 fails
    bad42 = [k for k in range(1, KSWEEP + 1) if 65 * nu[k - 1] < 42 * k + 1]
    check('control: 42 in place of 41 FAILS', bool(bad42),
          f'first failing k = {bad42[:3]}')
    print('  first k with 65 nu3(k) < 42 k + 1:', bad42[:5])

    print('== Route 3: the integer inequalities, two primitives ==')
    # (i) native big ints, written afresh
    I1 = 3**41 < 2**65
    I2 = 65**65 < 2**65 * 24**24 * 41**41
    LO = 19319**65 * 24**24 * 41**41 < 65**65 * 10000**65
    HI = 65**65 * 1000**65 < 1932**65 * 24**24 * 41**41
    check('I1 3^41 < 2^65 (big int)', I1)
    check('I2 65^65 < 2^65 24^24 41^41 (big int)', I2)
    check('(19319/10000)^65 < R (big int)', LO)
    check('R < (1932/1000)^65 (big int)', HI)
    # controls on the sharpness of the 65th-power certificates
    check('control: 3^42 < 2^65 is FALSE', not (3**42 < 2**65))
    check('control: 3^41 < 2^64 is FALSE', not (3**41 < 2**64))
    check('control: (19320/10000)^65 < R is FALSE (interval is 4-digit sharp above)',
          not (19320**65 * 24**24 * 41**41 < 65**65 * 10000**65))
    check('control: R < (19319/10000)^65 is FALSE', not (65**65 * 10000**65 < 19319**65 * 24**24 * 41**41))
    # (ii) decimal logarithms at 120 digits with an explicit margin
    getcontext().prec = 120
    ln = lambda x: Decimal(x).ln()
    lnR = 65 * ln(65) - 24 * ln(24) - 41 * ln(41)
    margin = Decimal(10) ** -100
    d_I1 = 65 * ln(2) - 41 * ln(3)
    d_I2 = 65 * ln(2) - lnR
    d_LO = lnR - 65 * ln(Fraction(19319, 10000).numerator) + 65 * ln(10000)
    d_HI = 65 * ln(1932) - 65 * ln(1000) - lnR
    check('I1 by decimal logs: 65 ln2 - 41 ln3 > margin', d_I1 > margin, f'{d_I1:.12e}')
    check('I2 by decimal logs: 65 ln2 - lnR > margin', d_I2 > margin, f'{d_I2:.12e}')
    check('lower endpoint by decimal logs', d_LO > margin, f'{d_LO:.12e}')
    check('upper endpoint by decimal logs', d_HI > margin, f'{d_HI:.12e}')
    r3 = (lnR / 65).exp()
    print(f'  r3 = R^(1/65) ~ {str(r3)[:30]}')
    print(f'  r3/2 ~ {str(r3/2)[:30]}   (966/1000 - r3/2 ~ {str(Decimal("0.966") - r3/2)[:14]})')
    print(f'  log_3 2 - 41/65 ~ {str(ln(2)/ln(3) - Decimal(41)/Decimal(65))[:14]}')
    # entropy-floor comparison: r3 = 2^H(41/65); the endpoint mechanism's
    # limit is 2^H(log_3 2)
    def H2(p):
        return -(p * p.ln() + (1 - p) * (1 - p).ln()) / Decimal(2).ln()
    th = Decimal(41) / Decimal(65)
    r3_entropy = (H2(th) * Decimal(2).ln()).exp()
    floor_rate = (H2(ln(2) / ln(3)) * Decimal(2).ln()).exp()
    check('r3 == 2^H(41/65) (decimal, 1e-100)', abs(r3 - r3_entropy) < margin)
    print(f'  entropy floor 2^H(log_3 2) ~ {str(floor_rate)[:20]} < r3 ~ {str(r3)[:20]}')

    print('== Route 4: tilt identity, minimizer, direction control ==')
    t = Fraction(41, 24)
    check('(1+t)^65 / t^41 == R exactly', (1 + t)**65 / t**41 == R)
    # derivative of f(t) = (1+t) t^{-th} vanishes at t = th/(1-th) = 41/24
    check('41/24 == theta/(1-theta) for theta = 41/65',
          Fraction(41, 65) / (1 - Fraction(41, 65)) == t)
    f = lambda x: (1 + x) * x ** (-41 / 65)
    check('f(41/24) below f at +-1% (minimizer sanity)',
          f(41 / 24) < f(41 / 24 * 1.01) and f(41 / 24) < f(41 / 24 * 0.99))
    # tilt inequality direction: holds for t >= 1, and the proof's step
    # t^a >= t^A for a >= A fails for t < 1 -- exhibit a k where the
    # bound itself fails at t = 1/2
    k0, A0 = 19, 12
    T = tail(k0, A0)
    check('tilt bound at t = 41/24, k = 19, A = 12', Fraction(T) <= (1 + t)**k0 / t**A0)
    # the argument's key inequality (1+t)^k >= t^A * tail(k, A) at the
    # proof's t and A = nu3(k), for every k <= 600 (exact)
    check('(1+t)^k >= t^nu3(k) * tail(k) for k <= 600 at t = 41/24',
          all((1 + t)**k >= t**nu[k - 1] * tail(k, nu[k - 1]) for k in range(1, 601)))
    # for t < 1 the step t^a >= t^A (a >= A) reverses; the resulting
    # bound is not thereby false, only unproved by this argument:
    # f(t) = (1+t) t^{-theta} decreases on (0, 41/24), so f(t) > f(1) = 2
    # for t < 1 and the bound is weaker than the trivial 2^k.
    check('f(t) > 2 on t in {0.5, 0.9, 0.99} (t < 1 bound is weaker than 2^k)',
          all(f(x) > 2 for x in (0.5, 0.9, 0.99)))

    print('== Route 5: the chain for k <= 600, exactly ==')
    ok_a = all(counts[k - 1] <= tail(k, nu[k - 1]) for k in range(1, KMAX + 1))
    check(f'(a) N3(k) <= tail(k) for k <= {KMAX}', ok_a)
    ok_b = all(counts[k - 1] ** 65 <= R ** k for k in range(1, KMAX + 1))
    check(f'(b) N3(k)^65 <= R^k for k <= {KMAX}', ok_b)
    ok_b_strict = all(counts[k - 1] ** 65 < R ** k for k in range(1, KMAX + 1))
    check(f'(b) is strict for every k <= {KMAX}', ok_b_strict)
    # consequence: N3(k)/2^k < (966/1000)^k  <=>  N3(k) * 1000^k < 1932^k
    ok_c = all(counts[k - 1] * 1000**k < 1932**k for k in range(1, KMAX + 1))
    check(f'consequence N3(k)/2^k < (966/1000)^k for k <= {KMAX}', ok_c)
    # tail itself against R^{k/65}: tail(k)^65 <= R^k (the proof's Steps 2-4
    # imply this for every k, strictly)
    ok_t = all(Fraction(tail(k, nu[k - 1])) ** 65 < R ** k for k in range(1, KMAX + 1))
    check(f'tail(k)^65 < R^k for k <= {KMAX} (Steps 2-4 output)', ok_t)
    # equality/strictness of the relaxation
    eq = [k for k in range(1, KMAX + 1) if counts[k - 1] == tail(k, nu[k - 1])]
    print('  k with N3(k) == tail(k):', eq)
    # margin tracking: log10(R^k / N3(k)^65) at a few k, and per-step rate
    for k in (1, 19, 65, 100, 300, 600):
        marg = (Decimal(R.numerator) ** k / Decimal(R.denominator) ** k /
                Decimal(counts[k - 1]) ** 65).log10()
        rate = Decimal(counts[k - 1]).ln() / k
        print(f'  k={k:4d}: log10(R^k/N3^65) = {str(marg)[:10]},'
              f'  N3(k)^(1/k) ~ {str(rate.exp())[:10]},'
              f'  tail(k)^(1/k) ~ {str((Decimal(tail(k, nu[k-1])).ln()/k).exp())[:10]}')

    print('== Route 6: probe of the commentary sentence (improvement w/o prefix structure) ==')
    # next convergent of log_3 2 from below: 306/485
    p, q = 306, 485
    check(f'3^{p} < 2^{q} (I1-analog for the finer convergent)', 3**p < 2**q)
    slack2 = [q * nu[k - 1] - p * k for k in range(1, KSWEEP + 1)]
    check(f'{q} nu3(k) >= {p} k + 1 for k <= {KSWEEP}', min(slack2) >= 1,
          f'min slack {min(slack2)}')
    # by the same proof: q nu3(k) > q k log_3 2 > p k, both integers
    t2 = Fraction(p, q - p)
    R2 = (1 + t2) ** q / t2 ** p
    r2 = (Decimal(R2.numerator).ln() - Decimal(R2.denominator).ln()) / q
    r2 = r2.exp()
    check('r\' = R\'^(1/485) < r3 (strict improvement by the same mechanism)',
          r2 < r3, f"r'={str(r2)[:16]} r3={str(r3)[:16]}")
    print(f"  r' ~ {str(r2)[:16]}  r3 ~ {str(r3)[:16]}  floor ~ {str(floor_rate)[:16]}")
    ok_b2 = all(counts[k - 1] ** q <= R2 ** k for k in range(1, 200))
    check("N3(k)^485 <= R'^k for k < 200 (consistency)", ok_b2)

    print()
    if FAILS:
        print(f'FAILURES ({len(FAILS)}): ' + ', '.join(FAILS))
        return 1
    print('ALL REVIEWER CHECKS PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main())
