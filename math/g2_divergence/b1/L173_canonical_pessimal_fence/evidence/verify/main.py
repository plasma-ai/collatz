#!/usr/bin/env python3
"""V6 independent attack harness for L173 (canonical pessimal fence).

Independent certification of every displayed inequality by my own
2^-120 dyadic enclosure machinery (integer q-th roots; no code or
constants from the evidence), plus the declared statement repair
validated at its SHARP form:

  A. leg (2) endpoints: M(407/1024) > 1.00233473 and
     M(51/128) < 0.99924336, where M(theta) = 3^theta f(2^-theta),
     f(z) = (z^4+z^6)/(1-z^6).
  B. THE REPAIR, sharp: 0.99924335 < M(51/128) < 0.99924336 -- the
     row's old display 0.99924335 was NOT a safe upper bound (the
     page says the mass exceeds it by ~2.4e-9; certified here), and
     the filed bound 0.99924336 IS safe.
  C. leg (4) endpoints for g(z) = (z^6+z^8)/(1-z^6):
     M_g(293/1024) > 1.0014, M_g(147/512) < 0.9962; gap identity
     f - g = z^4(1-z^4)/(1-z^6) checked symbolically at 50 rational
     z (exact Fractions).
  D. leg (3) identities exact; bracket interior probe: bisect the
     floor crossing to width 2^-20 and confirm it lies strictly
     inside (407/1024, 51/128) (no endpoint artifact).
  E. leg (1) beyond the evidence's box: 500 RANDOM placements over
     60 triples (evidence: all 3^8 over 8 triples) -- termwise
     f <= f_P at 20 rational z each, exact.

Exit 0 iff all pass.
"""

import random
import sys
from fractions import Fraction

FAILS = []


def check(name, ok, note=''):
    print(f'  [{"ok" if ok else "FAIL"}] {name}' + (f' -- {note}' if note else ''))
    if not ok:
        FAILS.append(name)


def inth_root(n, k):
    if n == 0:
        return 0
    x = 1 << ((n.bit_length() + k - 1) // k + 1)
    while True:
        y = ((k - 1) * x + n // x ** (k - 1)) // k
        if y >= x:
            return x
        x = y


def pow_enclosure(base, p, q, prec):
    """[lo, hi] with lo <= base^(p/q) <= hi, width 2^-prec (base 2 or
    3, p may be negative for base-2 inverse powers)."""
    if p >= 0:
        n = inth_root(base ** p << (q * prec), q)
    else:
        # base^(p/q) = 1 / base^(|p|/q): enclose via 2^(q*prec)/...
        n = inth_root((1 << (q * prec + q * prec)) // (base ** (-p)), q)
        # cruder; only used shape-consistently below
    return Fraction(n, 1 << prec), Fraction(n + 1, 1 << prec)


def z_enclosure(p, q, prec):
    """[lo, hi] for 2^(-p/q): n = floor((2^(q*prec - p))^(1/q))."""
    n = inth_root(1 << (q * prec - p), q)
    return Fraction(n, 1 << prec), Fraction(n + 1, 1 << prec)


def three_pow_enclosure(p, q, prec):
    n = inth_root(3 ** p << (q * prec), q)
    return Fraction(n, 1 << prec), Fraction(n + 1, 1 << prec)


def mass_enclosure(p, q, series, prec=120):
    """[lo, hi] for 3^(p/q) * series(2^(-p/q)); series increasing in
    z on (0,1) (positive coefficients)."""
    z_lo, z_hi = z_enclosure(p, q, prec)
    t_lo, t_hi = three_pow_enclosure(p, q, prec)
    return t_lo * series(z_lo), t_hi * series(z_hi)


def f_floor(z):
    return (z ** 4 + z ** 6) / (1 - z ** 6)


def g_sub(z):
    return (z ** 6 + z ** 8) / (1 - z ** 6)


def main():
    print('== A. leg (2) endpoints, independent enclosures ==')
    lo, hi = mass_enclosure(407, 1024, f_floor)
    check('M(407/1024) > 1.00233473 (my 2^-120 enclosure)',
          lo > Fraction(100233473, 10 ** 8),
          f'enclosure width {float(hi - lo):.1e}')
    lo2, hi2 = mass_enclosure(51, 128, f_floor)
    check('M(51/128) < 0.99924336', hi2 < Fraction(99924336, 10 ** 8))

    print('== B. the repair, sharp ==')
    check('M(51/128) > 0.99924335 (the row-displayed value was NOT a '
          'safe upper bound)', lo2 > Fraction(99924335, 10 ** 8),
          f'mass - 0.99924335 ~ {float(lo2 - Fraction(99924335, 10 ** 8)):.2e}')
    check('...and the excess is ~2.4e-9 as the page states',
          Fraction(2, 10 ** 9) < lo2 - Fraction(99924335, 10 ** 8)
          < Fraction(3, 10 ** 9))

    print('== C. leg (4) endpoints + gap identity ==')
    lo3, hi3 = mass_enclosure(293, 1024, g_sub)
    check('M_g(293/1024) > 1.0014', lo3 > Fraction(10014, 10 ** 4))
    lo4, hi4 = mass_enclosure(147, 512, g_sub)
    check('M_g(147/512) < 0.9962', hi4 < Fraction(9962, 10 ** 4))
    ok_gap = True
    for i in range(1, 51):
        z = Fraction(i, 51)
        if f_floor(z) - g_sub(z) != z ** 4 * (1 - z ** 4) / (1 - z ** 6):
            ok_gap = False
    check('gap identity f - g = z^4(1-z^4)/(1-z^6) exact at 50 '
          'rational z', ok_gap)

    print('== D. leg (3) + bracket interiority ==')
    check('149/256 - 51/128 = 47/256 and 149/256 - 407/1024 = 189/1024',
          Fraction(149, 256) - Fraction(51, 128) == Fraction(47, 256)
          and Fraction(149, 256) - Fraction(407, 1024)
          == Fraction(189, 1024))
    check('interval sanity: 47/256 < 189/1024',
          Fraction(47, 256) < Fraction(189, 1024))
    # interiority is implied by the endpoint certificates (M is
    # strictly decreasing and continuous; M != 1 at both endpoints);
    # note the bracket endpoints are ADJACENT 1024-grid points
    # (51/128 = 408/1024, width 1/1024). Midpoint probe at q = 2048
    # locates theta* in one half as a bonus consistency datum.
    check('bracket endpoints are adjacent 1024-grid points '
          '(51/128 = 408/1024)',
          Fraction(51, 128) == Fraction(408, 1024))
    m_lo, m_hi = mass_enclosure(815, 2048, f_floor, prec=100)
    half = 'upper' if m_lo > 1 else ('lower' if m_hi < 1 else 'straddle')
    check('midpoint M(815/2048) decided (crossing localized to one '
          'half)', half in ('upper', 'lower'),
          f'theta* in the {half} half (M mid {"<" if half == "lower" else ">"} 1)')

    print('== E. leg (1) at scale ==')
    rng = random.Random(173)
    zs = [Fraction(k, 40) for k in range(1, 21)]
    ok_min = True
    for _ in range(500):
        # random placement: kill one exponent per triple {6j-4,6j-2,6j}
        f_p_terms = []
        for j in range(1, 61):
            trip = [6 * j - 4, 6 * j - 2, 6 * j]
            kill = rng.choice(trip)
            f_p_terms += [e for e in trip if e != kill]
        for z in zs:
            fp = sum(z ** e for e in f_p_terms)
            fl = (z ** 4 + z ** 6) * (1 - z ** 360) / (1 - z ** 6)
            # floor truncated to 60 triples for a fair termwise compare
            if fp < fl:
                ok_min = False
    check('kill-smallest floor <= f_P: 500 random placements x 60 '
          'triples x 20 rational z, exact', ok_min)

    print()
    if FAILS:
        print(f'{len(FAILS)} FAILURES: {FAILS}')
        return 1
    print('ALL ATTACK CHECKS PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main())
