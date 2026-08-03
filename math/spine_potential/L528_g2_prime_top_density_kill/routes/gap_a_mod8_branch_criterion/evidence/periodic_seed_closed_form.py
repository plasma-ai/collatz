#!/usr/bin/env python3
"""Closed form for the canonical 2-adic seed of an eventually periodic
B=1 event word.

Built on (SEED-T) (verified in event_clock_readout.py):

    m_inf = -(61 + 64 S)/9   in Z_2 ,
    S     = (1/3) sum_{j>=0} (8/9)^{H_{j+1}} (4/3)^j ,   H_{j+1} = h_0+...+h_j .

For a PERIODIC word the series is geometric, so S is a rational number and
m_inf is a rational 2-adic integer.  For the constant word h_i = h:

    S_h    = 8^h / (3*9^h - 4*8^h) ,
    m_inf  = (61*9^h - 60*8^h) / (3*(4*8^h - 3*9^h)) .            (PER)

The denominator's sign is the criticality sign: 4*8^h - 3*9^h > 0 exactly for
h <= 2 (the subcritical face, lambda_h < 1) and < 0 for h >= 3.  Hence

  * h <= 2 : m_inf is a POSITIVE non-integer rational (23/5 at h=1,
             367/13 at h=2);
  * h >= 3 : m_inf is NEGATIVE (numerator 61*9^h - 60*8^h > 0 always).

Either way m_inf is never a positive integer, so no constant-h event word has a
positive realizer.  That is Theorem B's conclusion on this face, obtained by a
DIFFERENT instrument -- direct evaluation of the canonical seed -- rather than
by the cycle inequality 3^D < 2^N.  Free corroboration, and it also explains
the observed exact periodicity of the jump stream: a rational 2-adic integer
with odd denominator has an eventually periodic binary expansion, and by
(DIGIT) that expansion IS the coefficient stream.

The general eventually-periodic case is checked too: prefix + repeated period.

Teeth: `pos_sign` (flip the numerator sign), `crit_shift` (use 3*8^h - 4*9^h),
`period_offset` (evaluate the geometric tail one index off).
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction

MUTATIONS = ("pos_sign", "crit_shift", "period_offset")


def tau_of(h: int) -> tuple[int, int]:
    q = 3 * h + 2
    return q, (pow(9, -1, 1 << q) * (5 * (1 << (3 * h - 1)) - 8)) % (1 << q)


def carrier_prefix(word):
    """(m_n, K_n) and the coefficient stream, from the verified carrier."""
    m, K, P, xi = 107, 7, 1, 8
    cs = []
    for h in word:
        q, tau = tau_of(h)
        c = (pow(P, -1, 1 << q) * (tau - (xi - 8) // 9)) % (1 << q)
        xi = (pow(3, 2 * h + 1) * (xi + 9 * P * c) + (1 << (3 * h - 1))) >> q
        cs.append(c)
        m, K, P = m + (c << K), K + q, pow(3, 2 * h + 1) * P
    return m, K, cs


def seed_closed_form(prefix, period, mut: str | None = None) -> Fraction:
    """m_inf for the word prefix + period^infinity, from (SEED-T)."""
    S = Fraction(0)
    H, j = 0, 0
    for h in prefix:                                   # the finite head
        H += h
        S += Fraction(1, 3) * Fraction(8, 9) ** H * Fraction(4, 3) ** j
        j += 1
    Hp = sum(period)
    ratio = Fraction(8, 9) ** Hp * Fraction(4, 3) ** len(period)
    assert ratio != 1, "degenerate period multiplier"
    off = 1 if mut == "period_offset" else 0
    tail = Fraction(0)
    for i, h in enumerate(period):                     # one period, then /(1-ratio)
        H += h
        tail += Fraction(1, 3) * Fraction(8, 9) ** H * Fraction(4, 3) ** (j + off)
        j += 1
    S += tail / (1 - ratio)
    return -(61 + 64 * S) / 9


def constant_h_formula(h: int, mut: str | None = None) -> Fraction:
    num = 61 * 9 ** h - 60 * 8 ** h
    den = 3 * (4 * 8 ** h - 3 * 9 ** h)
    if mut == "pos_sign":
        num = -num
    if mut == "crit_shift":
        den = 3 * (3 * 8 ** h - 4 * 9 ** h)
    return Fraction(num, den)


def main() -> int:
    mut = sys.argv[1] if len(sys.argv) > 1 else None
    assert mut is None or mut in MUTATIONS, f"unknown mutation {mut}"
    fails, report = [], {}

    def want(cond, msg):
        if not cond:
            fails.append(msg)

    # ---- constant-h words -------------------------------------------------
    rows = []
    for h in range(1, 9):
        closed = constant_h_formula(h, mut)
        series = seed_closed_form((), (h,), mut)
        want(closed == series, f"(PER) closed form != series at h={h}: "
                               f"{closed} vs {series}")
        want(closed.denominator != 1, f"(PER) m_inf is an integer at h={h}")
        want((closed > 0) == (h <= 2), f"(PER) sign law fails at h={h}: {closed}")
        # 2-adic congruence against the actual finite minima
        depth = 40 if h <= 3 else 12
        m, K, cs = carrier_prefix([h] * depth)
        want(0 not in cs, f"(PER) a constant-h={h} word has a zero coefficient")
        num, den = closed.numerator, closed.denominator
        want(den % 2 == 1, f"(PER) even denominator at h={h}")
        want((den * m - num) % (1 << K) == 0,
             f"(PER) m_{depth} does not agree with m_inf mod 2^{K} at h={h}")
        rows.append({"h": h, "m_inf": str(closed), "sign_positive": closed > 0,
                     "criticality_4x8h_minus_3x9h": 4 * 8 ** h - 3 * 9 ** h,
                     "coefficient_stream_head": cs[:8],
                     "checked_depth": depth, "pin_exponent": K})
    report["constant_h"] = rows

    # ---- general eventually periodic words --------------------------------
    gen = []
    cases = [((), (1, 2)), ((), (2, 1)), ((1,), (2, 3)), ((2, 1), (1, 1, 2)),
             ((), (3, 1, 1)), ((1, 2), (2, 2, 3, 1))]
    for prefix, period in cases:
        m_inf = seed_closed_form(prefix, period, mut)
        want(m_inf.denominator % 2 == 1, f"(PER-GEN) even denominator {prefix}{period}")
        want(m_inf.denominator != 1 or m_inf <= 0,
             f"(PER-GEN) positive integer seed at {prefix}{period}: {m_inf}")
        reps = 14 if sum(period) <= 4 else 7
        word = list(prefix) + list(period) * reps
        m, K, cs = carrier_prefix(word)
        want((m_inf.denominator * m - m_inf.numerator) % (1 << K) == 0,
             f"(PER-GEN) 2-adic congruence fails at {prefix}{period}")
        gen.append({"prefix": list(prefix), "period": list(period),
                    "m_inf": str(m_inf), "zero_coefficients": cs.count(0),
                    "pin_exponent": K})
    report["eventually_periodic"] = gen

    report["failures"] = fails
    if fails:
        if mut:
            print(f"MUTATION RED [{mut}]: {fails[0]}")
            return 1
        for f in fails[:10]:
            print("FAIL:", f)
        return 1
    if mut:
        print(f"MUTATION SURVIVED [{mut}]")
        return 0
    print(json.dumps(report, indent=2, sort_keys=True))
    print()
    vals = ", ".join(f"h={r['h']}: {r['m_inf']}" for r in rows[:5])
    print(f"PERIODIC SEED CLOSED FORM PASS: constant-h m_inf = {vals}, …; "
          f"sign law (positive iff h<=2) holds h=1..8; never an integer; "
          f"2-adic congruence against the literal minima at every h; "
          f"{len(gen)} eventually periodic words agree with the geometric-tail "
          f"closed form.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
