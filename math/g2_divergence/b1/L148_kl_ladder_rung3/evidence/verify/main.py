#!/usr/bin/env python3
"""Verifier second-route harness for L148 (independent enclosure audit).

Independent of `evidence/main.py` by construction: term tables are
re-derived from REAL ray integers (not residue algebra), and every
weight lambda^{-t(s)} is enclosed TWO-SIDEDLY in rationals, so both
directions of the certificate are certified:

1. FEASIBILITY (the page's claim) with INF weights: sound
   under-estimates lo(s) <= lambda^{-t(s)}; all 18 margins
   sum cmin_{r9} lo(s) - c_m must be > 0. This reproduces the
   author's hypothesis-(b) check on an independent code path.
2. INFEASIBILITY of the frontier (the page's negative claims) with
   SUP weights: over-estimates hi(s) >= lambda^{-t(s)} give an upper
   bound on the TRUE rhs, so margin_hi < 0 certifies that NO sound
   weight family can rescue that exponent for this class vector --
   the one-sided evidence check (sound weights only) cannot certify
   this direction. Checks: theta = 150/256 fails in EVERY class;
   theta = 933/1600 fails in at least one class.
3. Enclosure sanity: hi - lo <= 2^-(prec-1) per weight, and the
   author's Step F / Step B integer certifications re-verified from
   the pinned c_3.
4. Adverse-side control (negative control on this harness itself):
   with SUP weights at 149/256 all margins must ALSO be positive
   (a sup-margin below zero at the certified exponent would refute
   feasibility outright); and bumping c_25 by 2x its inf-margin must
   flip its class check.

Exact integers/Fraction throughout; floats only as root seeds, always
followed by exact integer verification. Exit 0 iff all checks pass.
Runtime: ~8 s full, ~4 s --quick (drops the wide real-ray table sweep).
"""

import argparse
import sys
from fractions import Fraction

THETA_P, THETA_Q = 149, 256
DELTA_NUM, DELTA_DEN = 1, 32
SMAX = 18
C_3 = Fraction(1441224530791897, 46687012164942079588)

CLASS_VECTOR = {
    1: Fraction(186772303, 69688523),
    2: Fraction(318639941, 94039636),
    4: Fraction(84341457, 47720017),
    5: Fraction(51309577, 30352547),
    7: Fraction(115216036, 96333967),
    8: Fraction(78808249, 35353471),
    10: Fraction(252925309, 99949386),
    11: Fraction(288216156, 93692533),
    13: Fraction(220816134, 94862875),
    14: Fraction(129571727, 72371554),
    16: Fraction(92488383, 81901670),
    17: Fraction(336019966, 87743291),
    19: Fraction(211447388, 94359275),
    20: Fraction(270275159, 81995395),
    22: Fraction(169312403, 54090973),
    23: Fraction(104226034, 69625343),
    25: Fraction(1),
    26: Fraction(240076450, 83821133),
}
C_MAX = CLASS_VECTOR[17]
F27 = tuple(sorted(CLASS_VECTOR))
F9 = (1, 2, 4, 5, 7, 8)

PINNED_TABLES = {
    1: [(2, 1), (4, 5), (8, 4), (10, 8), (14, 7), (16, 2)],
    2: [(1, 1), (3, 5), (7, 4), (9, 8), (13, 7), (15, 2)],
    4: [(2, 5), (6, 4), (8, 8), (12, 7), (14, 2), (18, 1)],
    5: [(3, 4), (5, 8), (9, 7), (11, 2), (15, 1), (17, 5)],
    7: [(4, 1), (6, 5), (10, 4), (12, 8), (16, 7), (18, 2)],
    8: [(1, 5), (5, 4), (7, 8), (11, 7), (13, 2), (17, 1)],
    10: [(2, 4), (4, 8), (8, 7), (10, 2), (14, 1), (16, 5)],
    11: [(1, 7), (3, 2), (7, 1), (9, 5), (13, 4), (15, 8)],
    13: [(2, 8), (6, 7), (8, 2), (12, 1), (14, 5), (18, 4)],
    14: [(3, 1), (5, 5), (9, 4), (11, 8), (15, 7), (17, 2)],
    16: [(4, 4), (6, 8), (10, 7), (12, 2), (16, 1), (18, 5)],
    17: [(1, 2), (5, 1), (7, 5), (11, 4), (13, 8), (17, 7)],
    19: [(2, 7), (4, 2), (8, 1), (10, 5), (14, 4), (16, 8)],
    20: [(1, 4), (3, 8), (7, 7), (9, 2), (13, 1), (15, 5)],
    22: [(2, 2), (6, 1), (8, 5), (12, 4), (14, 8), (18, 7)],
    23: [(3, 7), (5, 2), (9, 1), (11, 5), (15, 4), (17, 8)],
    25: [(4, 7), (6, 2), (10, 1), (12, 5), (16, 4), (18, 8)],
    26: [(1, 8), (5, 7), (7, 2), (11, 1), (13, 5), (17, 4)],
}

FAILURES = []


def check(label, ok, detail=''):
    print(f'  [{"ok" if ok else "FAIL"}] {label}'
          + (f' ({detail})' if detail else ''))
    if not ok:
        FAILURES.append(label)


# ------------------------------------------------- real-ray term tables


def real_ray_tables(reps_per_class):
    """Derive each class's (s, r9) table from ACTUAL ray integers: for
    several odd fertile w in the class, walk z_i = 2^{k0+2i} w as real
    integers, take real children u = (z-1)//3, keep 3 nmid u. All
    representatives of a class must agree."""
    tables = {}
    consistent = True
    for m in F27:
        rows = []
        w = m if m % 2 == 1 else m + 27
        got = 0
        while got < reps_per_class:
            if w % 3 != 0:
                k0 = 2 if w % 3 == 1 else 1
                terms = []
                for i in range(9):
                    z = 2 ** (k0 + 2 * i) * w
                    assert z % 6 == 4, (w, z)
                    u, rem = divmod(z - 1, 3)
                    assert rem == 0
                    if u % 3 != 0:
                        s = k0 + 2 * i
                        terms.append((s, u % 9))
                rows.append(terms)
                got += 1
            w += 54  # stay in the class, stay odd
        if any(r != rows[0] for r in rows):
            consistent = False
        tables[m] = rows[0]
    return tables, consistent


# ------------------------------------------------ two-sided enclosures


def iroot(n, k):
    """floor(n^(1/k)) by Newton from a bit-length seed."""
    if n == 0:
        return 0
    x = 1 << ((n.bit_length() + k - 1) // k + 1)
    while True:
        y = ((k - 1) * x + n // x ** (k - 1)) // k
        if y >= x:
            return x
        x = y


def enclose_weight(s, p, q, prec=48):
    """Rational enclosure lo <= lambda^{-t(s)} <= hi at lambda = 2^{p/q},
    denominator 2^prec, width 2^-prec. Truncated terms (t = delta):
    target 2^{-p/(q*32)}, root order q*32 (float-seeded, integer
    verified). Untruncated (t = s - alpha): target 3^{p/q} 2^{-ps/q},
    root order q."""
    truncate = 3 ** DELTA_DEN >= 2 ** (DELTA_DEN * s - DELTA_NUM)
    if truncate:
        big_q = q * DELTA_DEN
        bound = 2 ** (big_q * prec - p * DELTA_NUM)
        a = int(2.0 ** (prec - p * DELTA_NUM / big_q))
        while (a + 1) ** big_q <= bound:
            a += 1
        while a ** big_q > bound:
            a -= 1
    else:
        a = iroot(3 ** p * 2 ** (q * prec - p * s), q)
    # a = floor(target * 2^prec): a <= target*2^prec < a+1
    return Fraction(a, 2 ** prec), Fraction(a + 1, 2 ** prec)


def enclosure_exact(s, lo, hi, p, q, prec=48):
    """Integer proof of the enclosure: with a = lo * 2^prec (exact int,
    Fraction may have reduced), a^Q <= target^Q * 2^{Q prec} < (a+1)^Q."""
    a = lo * 2 ** prec
    assert a.denominator == 1 and hi * 2 ** prec == a + 1
    a = a.numerator
    truncate = 3 ** DELTA_DEN >= 2 ** (DELTA_DEN * s - DELTA_NUM)
    if truncate:
        big_q = q * DELTA_DEN
        bound = 2 ** (big_q * prec - p * DELTA_NUM)
        return a ** big_q <= bound < (a + 1) ** big_q
    bound = 3 ** p * 2 ** (q * prec - p * s)
    return a ** q <= bound < (a + 1) ** q


def margins(vector, tables, weights):
    cmin = {g: min(vector[g], vector[g + 9], vector[g + 18]) for g in F9}
    return {m: sum(cmin[g] * weights[s] for s, g in terms) - vector[m]
            for m, terms in tables.items()}


# ----------------------------------------------------------------- main


def main():
    parser = argparse.ArgumentParser(
        description='L148 independent enclosure audit (verifier '
                    'second route).')
    parser.add_argument('--quick', action='store_true',
                        help='fewer ray representatives per class')
    args = parser.parse_args()
    reps = 2 if args.quick else 5

    # 1. term tables from real ray integers
    tables, consistent = real_ray_tables(reps)
    check(f'real-ray term tables: {reps} representatives per class '
          'all agree', consistent)
    check('real-ray term tables == pinned tables (18 rows)',
          tables == PINNED_TABLES)

    shifts = sorted({s for t in tables.values() for s, _ in t})

    # 2. two-sided weight enclosures at the certified exponent
    enc = {s: enclose_weight(s, THETA_P, THETA_Q) for s in shifts}
    check('weight enclosures integer-proved (lo^Q <= target^Q < hi^Q)',
          all(enclosure_exact(s, lo, hi, THETA_P, THETA_Q)
              for s, (lo, hi) in enc.items()))
    check('enclosure widths == 2^-48',
          all(hi - lo == Fraction(1, 2 ** 48)
              for lo, hi in enc.values()))

    lo_w = {s: lo for s, (lo, hi) in enc.items()}
    hi_w = {s: hi for s, (lo, hi) in enc.items()}
    m_lo = margins(CLASS_VECTOR, tables, lo_w)
    m_hi = margins(CLASS_VECTOR, tables, hi_w)

    # 3. feasibility, both directions
    check('FEASIBILITY at 149/256: all 18 inf-margins > 0 '
          '(independent reproduction of hypothesis (b))',
          all(v > 0 for v in m_lo.values()),
          'min %.3e at m=%d' % (float(min(m_lo.values())),
                                min(F27, key=lambda m: m_lo[m])))
    check('adverse-side control: all 18 sup-margins > 0 too '
          '(no hidden near-refutation within enclosure width)',
          all(v > 0 for v in m_hi.values()))
    check('enclosure separates: every |sup-inf| margin gap < 1e-13 '
          '(width * max 6-term weight mass)',
          all(m_hi[m] - m_lo[m] < Fraction(1, 10 ** 13) for m in F27))

    # 4. frontier infeasibility, CERTIFIED via sup weights
    for p, q, want_all, label in ((75, 128, True, '150/256'),
                                  (933, 1600, False, '933/1600')):
        e = {s: enclose_weight(s, p, q) for s in shifts}
        check(f'frontier {label}: enclosures integer-proved',
              all(enclosure_exact(s, lo, hi, p, q)
                  for s, (lo, hi) in e.items()))
        mh = margins(CLASS_VECTOR, tables,
                     {s: hi for s, (lo, hi) in e.items()})
        failing = [m for m, v in mh.items() if v < 0]
        ok = (len(failing) == len(F27)) if want_all else bool(failing)
        check(f'frontier {label}: sup-margins CERTIFY infeasibility '
              f'({"every class" if want_all else ">= 1 class"})',
              ok, f'{len(failing)}/18 classes fail with sup weights')

    # 5. the pinned constant, re-verified
    check('Step F: (c_3 c_max)^256 2^3576 <= 3^149',
          (C_3 * C_MAX) ** 256 * 2 ** 3576 <= 3 ** 149)
    check('Step F is tight: ((c_3 + 2^-64) c_max)^256 2^3576 > 3^149',
          ((C_3 + Fraction(1, 2 ** 64)) * C_MAX) ** 256
          * 2 ** 3576 > 3 ** 149)
    check('Step B: c_3^256 2^894 <= 3^149',
          C_3 ** 256 * 2 ** 894 <= 3 ** 149)

    # 6. teeth: mutations that MUST flip checks (scaled to slack)
    bumped = dict(CLASS_VECTOR)
    bumped[25] = CLASS_VECTOR[25] + 2 * m_lo[25]
    mb = margins(bumped, tables, lo_w)
    check('tooth: c_25 bumped by 2x its margin flips its class check',
          mb[25] < 0)
    # cmin coupling: c_25 is cmin for r9 = 7 -- the bump must also
    # WEAKEN no other class's rhs below zero spuriously
    check('tooth: the c_25 bump leaves the other 17 checks positive '
          '(cmin coupling is bounded)',
          all(v > 0 for m, v in mb.items() if m != 25))
    bad_c3 = C_3 * (1 + Fraction(1, 10 ** 13))
    check('tooth: c_3 * (1 + 1e-13) breaks Step F (slack ~5e-15)',
          (bad_c3 * C_MAX) ** 256 * 2 ** 3576 > 3 ** 149)

    n = len(FAILURES)
    print(f'{"ALL CHECKS PASS" if n == 0 else f"{n} FAILURES"}')
    return 1 if n else 0


if __name__ == '__main__':
    sys.exit(main())
