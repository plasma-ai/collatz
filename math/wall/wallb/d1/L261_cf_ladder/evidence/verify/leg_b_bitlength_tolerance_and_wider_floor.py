#!/usr/bin/env python3
"""L261 attack leg B (original design): the bit-length and
tolerance-slop concerns adjudicated exactly, plus a widened
independent attack on Theorem B.

CONCERN 2 (D(1054,665) ~ 2^1040 vs bit_length 1040). Computed exactly
here: D = 3^665 - 2^1054 has bit_length 1040, i.e. 2^1039 <= D <
2^1040, and the half-power compare D^2 vs 2^2079 places it on a
definite side of 2^1039.5. The page's own display convention at the
neighboring rung glosses bit_length 76 as "~2^75" (floor convention),
and the evidence check text itself writes "1040 bits (~2^1039)" — so
the statement's "~2^1040" contradicts its own page's convention and
its own evidence gloss. Display-only (no committed compare consumes
it), but a real intra-page inconsistency; fix routed.

CONCERN 3 (three-distance tolerance +4 slop vs stated factor 2). The
filed check implements predicted//2 <= observed <= 2*predicted + 4
while its label says "within a factor 2". This leg recomputes the
mechanical word independently (integer bracket, own loop) and the
(84,53) per-phase defect minima at every filed length INCLUDING the
full-mode lengths 18000 and 26000, then tests the STRICT factor-2
claim as exact rationals (predicted = L^2/(2*84*485):
2*observed >= predicted and observed <= 2*predicted, no slop, no
floor division). If strict factor-2 passes everywhere, the +4 is
dormant defensive slack (label-vs-code fidelity defect only); if it
fails somewhere, the label is false as filed. The verdict is printed
and asserted; a mutation leg (factor 1.05) must fail somewhere to
show the tolerance has content.

WIDENED THEOREM B ATTACK (independent machinery): sign law by
formula re-derived on the full p <= 12 census (filed: p <= 10) with
own affine/core code; the floor D x + c_w >= 2^{pR} and the
tightness-iff (both directions, POSITIVITY qualifier included) at
the minimal sustaining witness of every supercritical (word, R) with
p <= 7, pR <= 28 (filed: p <= 6, pR <= 24). Minimal witnesses found
by CRT word-class residue, verified by walking the actual T-orbit.

Deterministic, stdlib only. Runtime ~15 s (the p = 12 census and the
26000-letter defect scan dominate).
"""

import sys
from fractions import Fraction

checks = 0


def ok(label, cond):
    global checks
    if not cond:
        print(f"  [FAIL] {label}")
        sys.exit(1)
    checks += 1
    print(f"  [ok] {label}")


def t(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def affine(w):
    k, c, pw3 = sum(w), 0, 1
    for j in range(len(w) - 1, -1, -1):
        if w[j]:
            c += pw3 << j
            pw3 *= 3
    return k, c


def word_of(x, length):
    out = []
    for _ in range(length):
        out.append(x & 1)
        x = t(x)
    return tuple(out)


def word_class(w):
    p = len(w)
    k, c = affine(w)
    modulus = 1 << p
    return c * pow(((1 << p) - 3 ** k) % modulus, -1, modulus) % modulus


def christoffel(p, k):
    return tuple(((i + 1) * k) // p - (i * k) // p for i in range(p))


def main():
    # ---- CONCERN 2: exact D bit-lengths and the half-power side ----
    d84 = 3 ** 53 - (1 << 84)
    d1054 = 3 ** 665 - (1 << 1054)
    ok("D(84,53) bit_length 76 and D(1054,665) bit_length 1040 "
       "(exact recompute)",
       d84.bit_length() == 76 and d1054.bit_length() == 1040)
    below_half = d1054 * d1054 < 1 << 2079
    side = "below" if below_half else "above"
    ok(f"D(1054,665) sits {side} 2^1039.5 (exact square compare vs "
       "2^2079): nearest-power display is ~2^1040 (the statement's "
       "form), floor/bit-length display is ~2^1039 (the evidence "
       "text's form, and the convention of the page's own (84,53) "
       "gloss '76 bits (~2^75)') -- the page mixes conventions; "
       "neither number is wrong", not below_half)
    ok("statement-display adjudication: bit_length 1040 means "
       "2^1039 <= D < 2^1040, so '~2^1040' is not wrong by more than "
       "one bit -- defect is INTERNAL INCONSISTENCY of display "
       "conventions, not a committed-compare error",
       (1 << 1039) <= d1054 < (1 << 1040))

    # ---- CONCERN 3: strict factor-2 three-distance test ------------
    lengths = [2400, 4200, 12000, 18000, 26000]
    mech_l = max(lengths)
    mechanical = []
    e_prev, power3, power2 = 0, 1, 1
    for _ in range(mech_l):
        power2 *= 2
        e = e_prev
        while power3 * 3 <= power2:
            power3 *= 3
            e += 1
        mechanical.append(e - e_prev)
        e_prev = e
    profile = christoffel(84, 53)
    p = 84
    strict_ok, slack_needed, table = True, False, []
    tight_ratio = Fraction(0)
    for length in lengths:
        window = mechanical[:length]
        best = min(sum(1 for i in range(length)
                       if window[i] != profile[(i + phase) % p])
                   for phase in range(p))
        predicted = Fraction(length * length, 2 * 84 * 485)
        lo = 2 * best >= predicted
        hi = best <= 2 * predicted
        hi_slop = best <= 2 * (length * length // (2 * 84 * 485)) + 4
        strict_ok &= lo and hi
        slack_needed |= (not hi) and hi_slop
        ratio = Fraction(best) / predicted
        tight_ratio = max(tight_ratio, ratio, 1 / ratio)
        table.append((length, best, float(predicted), float(ratio)))
    print(f"  [data] (84,53) defect minima vs L^2/(2*84*485): {table}")
    ok("STRICT factor-2 (no +4 slop, exact rationals) holds at every "
       "filed length incl. full-mode 18000/26000: the +4 is DORMANT "
       "defensive slack -- label-vs-code fidelity defect only, the "
       "stated tolerance is true as labeled", strict_ok)
    ok("filed +4 slop never decides an outcome at any filed length",
       not slack_needed)
    ok(f"MUT bites: tightening to factor 1.05 fails somewhere "
       f"(worst two-sided ratio {float(tight_ratio):.3f})",
       tight_ratio > Fraction(105, 100))

    # ---- widened Theorem B attack -----------------------------------
    n_super, sign_ok = 0, True
    for p_len in range(1, 13):
        for m in range(1 << p_len):
            w = tuple((m >> i) & 1 for i in range(p_len))
            k = sum(w)
            d = 3 ** k - (1 << p_len)
            _, c = affine(w)
            if d > 0:
                n_super += 1
                sign_ok &= d % 2 == 1 and Fraction(c, -d) <= 0 \
                    and (c == 0) == (k == p_len and False)
                sign_ok &= Fraction(c, (1 << p_len) - 3 ** k) < 0 \
                    if c > 0 else True
            else:
                sign_ok &= Fraction(c, (1 << p_len) - 3 ** k) >= 0
    ok(f"B sign law by formula on the p <= 12 census (filed p <= 10): "
       f"{n_super} supercritical words, every supercritical core "
       "negative with odd D, every subcritical core >= 0",
       sign_ok and n_super > 411)

    floor_ok, iff_ok, n_cases, n_eq = True, True, 0, 0
    for p_len in range(2, 8):
        for m in range(1 << p_len):
            w = tuple((m >> i) & 1 for i in range(p_len))
            k = sum(w)
            d = 3 ** k - (1 << p_len)
            if d <= 0:
                continue
            _, c = affine(w)
            for repeat in (1, 2, 3, 4):
                length = p_len * repeat
                if length > 28:
                    continue
                modulus = 1 << length
                r = word_class(w * repeat)
                x_min = r if r > 0 else modulus
                n_cases += 1
                floor_ok &= d * x_min + c >= modulus
                floor_ok &= word_of(x_min, length) == w * repeat
                attains = d * x_min + c == modulus
                quotient_positive = (modulus - c) % d == 0 \
                    and modulus - c > 0
                iff_ok &= attains == quotient_positive
                n_eq += attains
    ok(f"B floor + tightness-iff on the WIDER fence p <= 7, pR <= 28 "
       f"({n_cases} cases, {n_eq} equalities; filed 114 cases at "
       "p <= 6): floor holds at every minimal witness, equality iff "
       "(2^pR - c)/D is a positive integer",
       floor_ok and iff_ok and n_cases > 114 and 0 < n_eq < n_cases)

    print(f"L261 leg B: ALL CHECKS PASS ({checks} checks)")


if __name__ == '__main__':
    main()
