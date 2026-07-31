#!/usr/bin/env python3
"""CONVERGE 4.4, new work: the intercept-uniform values-form kill.

Tests the three ingredients of the extension of ATTACK's Theorem C from
intercept 0 to EVERY intercept, in the values form:

  (A) OCCURRENCE.  For every gamma, the factor F_k = W[1:1+N) (N = h+h'-2,
      the plateau window Lemma P supplies) occurs in W_gamma at a position
      s <= N + h'' + h' - 1, the classical Sturmian recurrence bound already
      imported in-corpus at L346's lemma package sec. 6.
  (B) VALUE BOUND.  A positive integral T-orbit whose parity word is
      mechanical of slope beta = 1/log2 3 satisfies x_t <= 3 x_0 + t + 1 —
      so translating the test window costs essentially nothing in value.
      Checked on orbits built by 2-adic solve from the word itself.
  (C) COMPOSITION.  With (A)+(B), Theorem A at d = 0 fires: D x_s + c_max
      < 2^N whenever x_s <= 2^{B_safe}.  Checked end to end at real numbers.

beta is taken to 120 significant digits from the stdlib decimal module and
every floor comparison is guarded: the script asserts that no comparison
lands within 10^-60 of an integer, so no letter is decided by rounding.  The
digits are cross-checked against the certified convergents of the ladder.
"""

from __future__ import annotations

import decimal
from decimal import Decimal
from fractions import Fraction

decimal.getcontext().prec = 140
BETA = Decimal(2).ln() / Decimal(3).ln()
GUARD = Decimal(10) ** -60
FAIL = []


def check(name: str, ok: bool, detail: str = "") -> None:
    if not ok:
        FAIL.append(name)
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" — {detail}" if detail else ""))


# beta cross-check against the certified ladder: h/q < log2 3 < h'/q' means
# q'/h' < beta < q/h for the supercritical rung (h,q) and its successor.
for (h, q), (hp, qp) in (((1054, 665), (24727, 15601)),
                         ((176251, 111202), (301994, 190537))):
    lo, hi = Fraction(qp, hp), Fraction(q, h)
    check(f"beta bracketed by certified convergents {qp}/{hp} < beta < {q}/{h}",
          Decimal(lo.numerator) / Decimal(lo.denominator) < BETA
          < Decimal(hi.numerator) / Decimal(hi.denominator))


def mech_word(gamma: Decimal, length: int, start: int = 0) -> bytes:
    """W_gamma(n) = floor((n+1)beta+gamma) - floor(n beta+gamma), guarded."""
    out = bytearray(length)
    prev = None
    for n in range(start, start + length + 1):
        v = n * BETA + gamma
        f = v - int(v)                      # fractional part
        if f == 0:
            # exact integrality is possible only at n = 0 (n*beta is
            # irrational for n >= 1, so n*beta + gamma is never an exact
            # integer there for the rational/algebraic gammas used here)
            assert n == 0, f"unexpected exact integer at n={n}"
        else:
            assert min(f, 1 - f) > GUARD, f"ambiguous floor at n={n}"
        cur = int(v)
        if prev is not None:
            out[n - start - 1] = cur - prev
        prev = cur
    return bytes(out)


RUNGS = [                # (h, q, h', q', h'')  h'' = numerator two steps on
    (19, 12, 65, 41, 84),
    (84, 53, 485, 306, 1054),
    (1054, 665, 24727, 15601, 50508),
]

# ---------------------------------------------------------------- (A)
print("\n(A) OCCURRENCE of the plateau factor in W_gamma, over intercepts")
GAMMAS = {
    "0": Decimal(0),
    "1/2": Decimal("0.5"),
    "1/pi-ish": Decimal("0.3183098861837906715377675267450287240689"),
    "beta^2": (BETA * BETA) % 1,
    "1-1e-9": Decimal(1) - Decimal(10) ** -9,
    "0.7071067811865475244": Decimal("0.7071067811865475244008443621048490392848"),
}
for h, q, hp, qp, hpp in RUNGS:
    N = h + hp - 2
    bound = N + hpp + hp - 1                # Morse-Hedlund recurrence bound
    F = mech_word(Decimal(0), N + 1)[1:]     # W[1:1+N) — the plateau factor
    assert len(F) == N
    for name, g in GAMMAS.items():
        text = mech_word(g, bound + N + 2)
        s = text.find(F)
        check(f"({h},{q}) gamma={name}: factor occurs at s={s} <= {bound}",
              0 <= s <= bound, f"window needed {s + N} letters")

# ---------------------------------------------------------------- (B)
print("\n(B) VALUE BOUND x_t <= 3 x_0 + t + 1 along a mechanical word")


def solve_2adic(word: bytes) -> int:
    """Least nonnegative residue mod 2^len(word) whose T-orbit has this
    parity word (1 = odd).  Built one letter at a time; 3 is invertible
    mod every 2^i so each step has a unique choice."""
    r, mod = 0, 1
    for i, bit in enumerate(word):
        # x_i = (3^k x_0 + c)/2^i as an integer-valued affine function; test
        # both lifts of r mod 2^{i+1} and keep the one with the right parity.
        for cand in (r, r + mod):
            x = cand
            ok = True
            for j in range(i + 1):
                want = word[j]
                if (x % 2) != want:
                    ok = False
                    break
                x = (3 * x + 1) // 2 if x % 2 else x // 2
            if ok:
                r = cand
                break
        else:
            raise AssertionError(f"no lift at letter {i}")
        mod <<= 1
    return r


for gname, g in (("0", Decimal(0)), ("1/2", Decimal("0.5"))):
    word = mech_word(g, 260)
    r = solve_2adic(word)
    mod = 1 << len(word)
    for j in (0, 1, 7, 12345):
        x0 = r + j * mod
        if x0 < 1:
            continue
        x, worst = x0, 0
        for t, bit in enumerate(word):
            assert (x % 2) == bit, f"word mismatch at t={t}"
            x = (3 * x + 1) // 2 if x % 2 else x // 2
            worst = max(worst, x - (3 * x0 + t + 2))
        check(f"gamma={gname}, x0={x0} ({x0.bit_length()} bits): "
              f"x_t <= 3x_0+t+1 on {len(word)} letters", worst <= 0,
              f"max excess {worst}")

# ---------------------------------------------------------------- (C)
print("\n(C) COMPOSITION end to end: intercept-uniform kill at a real scale")
for h, q, hp, qp, hpp in RUNGS:
    N = h + hp - 2
    D = 3 ** q - (1 << h)
    c_ub = q * 3 ** q                       # L363 upper bound on c_max
    M = qp * ((1 << (hp - 2)) - 2 * q)
    B_safe = (M - 1).bit_length() - 1
    occ_bound = N + hpp + hp - 1
    # An enemy at value scale 2^b whose band-narrow stretch has length
    # >= occ_bound + N is killed whenever the translated entering value
    # 3*2^b + occ_bound + 1 still sits under the safe ceiling.
    b_max = 0
    while D * (3 * (1 << (b_max + 1)) + occ_bound + 1) + c_ub < (1 << N):
        b_max += 1
    fires = D * (3 * (1 << b_max) + occ_bound + 1) + c_ub < (1 << N)
    check(f"({h},{q}): intercept-uniform ceiling b={b_max} "
          f"(intercept-0 safe ceiling {B_safe}); stretch length needed "
          f"{occ_bound + N}", fires and b_max >= hp - 4,
          f"loss vs intercept-0: {B_safe - b_max} bits")

print("\n" + ("ALL PASS" if not FAIL else f"FAILURES: {FAIL}"))
raise SystemExit(0 if not FAIL else 1)
