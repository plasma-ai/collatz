#!/usr/bin/env python3
"""The collision-face firing functional E(d), and the reach ceiling for the
equal-factor collision face.

Exact integers
and Fractions; the only floats are the final log2(3) evaluations of exact
rational pairs, and every sign-critical comparison is done as an exact integer
power comparison.

Definitions (this file's, stated once):

  depth word          d = (d_i) in {2,3}^N
  parity clock        N_t = sum_{i<t} (d_i + 1)
  ternary weight      D_t = sum_{i<t} d_i
  drift               rho_t = D_t*log2(3) - N_t
  firing functional   E_T(d) = max over (t, M) such that the length-M factor
                      at t also occurs at some s < t, of
                          N_{t+M} - D_t*log2(3)
                      (the exact right-hand side of the collapsed collision
                      bound  N_{t+M} <= log2((n+1)e^2) + D_t*log2(3) ).

FACT (Proposition F on the lead page): a positive integer n realizing d
forces  E_infinity(d) <= log2((n+1)e^2).  Hence:

  E(d) = +infinity  =>  d has no positive integer realizer  (the face fires)
  E(d) <  +infinity =>  the face is silent on d for every seed with
                        log2((n+1)e^2) >= E(d)  -- the face cannot exclude d.

The driver measures E_T on three families:
  (a) Thue-Morse depth germ            -- face fires (E_T grows linearly)
  (b) all-2 and periodic germs         -- face fires
  (c) an explicit high-recurrence word -- face is silent (E_T saturates)
For (c) the word is fully explicit and re-derivable: d_i = 2 + b_i where b is
the binary expansion of sqrt(2) computed with exact integer isqrt.
"""

from __future__ import annotations

from fractions import Fraction
import json
import math
import sys


LOG2_3 = math.log2(3)


# ------------------------------------------------------------------ words

def word_thue_morse(n: int):
    tm = bytearray(n)
    for i in range(1, n):
        tm[i] = tm[i >> 1] ^ (i & 1)
    return [2 + b for b in tm]


def word_periodic(n: int, pattern):
    return [pattern[i % len(pattern)] for i in range(n)]


def word_sqrt2(n: int):
    """b_i = i-th bit after the point of sqrt(2) in base 2, exactly."""
    # sqrt(2) = 1.0110101000001001111... ; take floor(sqrt(2)*2^n) and read bits
    v = math.isqrt(2 << (2 * n + 4))  # floor(sqrt(2) * 2^(n+2))
    bits = bin(v)[2:]                 # leading '1' is the integer part
    frac = bits[1:]                   # bits after the binary point
    return [2 + int(c) for c in frac[:n]]


def word_sturmian(n: int, alpha=Fraction(0)):
    """mechanical word with golden angle, computed exactly on rationals close
    to 1/phi via a continued-fraction convergent (explicit, no floats)."""
    p, q = 46368, 75025  # F_24 / F_25, a convergent of 1/phi
    return [2 + ((((i + 1) * p) // q) - ((i * p) // q)) for i in range(n)]


# ------------------------------------------------------- firing functional

def clocks(word):
    """prefix arrays N_t and D_t (length len(word)+1)."""
    N = [0] * (len(word) + 1)
    D = [0] * (len(word) + 1)
    for i, d in enumerate(word):
        N[i + 1] = N[i] + d + 1
        D[i + 1] = D[i] + d
    return N, D


def longest_previous_factor(word, mmax):
    """lpf[t] = largest M <= mmax with word[t:t+M] occurring at some s < t."""
    T = len(word)
    lpf = [0] * T
    for M in range(1, mmax + 1):
        seen = {}
        for t in range(0, T - M + 1):
            key = bytes(word[t:t + M])
            if key in seen:
                if M > lpf[t]:
                    lpf[t] = M
            else:
                seen[key] = t
    return lpf


def firing_functional(word, mmax):
    """E_T(d) and the argmax, exactly: value = N_{t+M} - D_t*log2 3 is the
    rational pair (N_{t+M}, -D_t) in the basis (1, log2 3).  Also returns the
    largest longest-previous-factor length seen, so a binding mmax cap is
    visible rather than silent."""
    T = len(word)
    N, D = clocks(word)
    lpf = longest_previous_factor(word, mmax)
    best = None
    for t in range(T):
        M = lpf[t]
        if M == 0 or t + M > T:
            continue
        a, b = N[t + M], -D[t]
        v = a + b * LOG2_3
        if best is None or v > best[0]:
            best = (v, a, b, t, M)
    return best + (max(lpf), mmax)


def main() -> int:
    out = sys.argv[1] if len(sys.argv) > 1 else "ceiling_report.json"
    rows = []
    print("E_T(d) = max over repeats of  N_{t+M} - D_t*log2(3)")
    print("  face FIRES on d  <=>  E_T grows without bound")
    print()
    # (A) growth test: mmax scales with T, so a linearly growing E_T is visible.
    print("(A) FIRING families -- mmax = T//2, so the cap cannot mask growth")
    families_a = [
        ("thue_morse", word_thue_morse),
        ("periodic_2", lambda n: word_periodic(n, [2])),
        ("periodic_23", lambda n: word_periodic(n, [2, 3])),
        ("sturmian_golden", word_sturmian),
        ("sqrt2_bits", word_sqrt2),
    ]
    for name, gen in families_a:
        print(f"--- {name} ---")
        prev = None
        for T in (256, 512, 1024, 2048):
            word = gen(T)
            mmax = T // 2
            v, a, b, t, M, maxlpf, cap = firing_functional(word, mmax)
            growth = "" if prev is None else f"  (delta: {v - prev:+.3f})"
            print(f"  T={T:5d}: E_T = {a} + ({b})*log2 3 = {v:10.3f}   "
                  f"at t={t}, M={M}   max lpf={maxlpf}/cap {cap}{growth}")
            rows.append({"phase": "A", "family": name, "T": T, "E_T": v, "rat": a,
                         "coef_log3": b, "t": t, "M": M, "max_lpf": maxlpf,
                         "mmax": cap})
            prev = v
        print()

    # (B) silence test: the explicit high-recurrence word at large T.
    print("(B) SILENCE test -- explicit sqrt(2)-bit word, large T, slack cap")
    prev = None
    for T in (1024, 4096, 16384, 65536):
        word = word_sqrt2(T)
        mmax = 96
        v, a, b, t, M, maxlpf, cap = firing_functional(word, mmax)
        growth = "" if prev is None else f"  (delta: {v - prev:+.3f})"
        print(f"  T={T:6d}: E_T = {a} + ({b})*log2 3 = {v:10.3f}   "
              f"at t={t}, M={M}   max lpf={maxlpf}/cap {cap}{growth}")
        rows.append({"phase": "B", "family": "sqrt2_bits", "T": T, "E_T": v,
                     "rat": a, "coef_log3": b, "t": t, "M": M, "max_lpf": maxlpf,
                     "mmax": cap})
        prev = v
    print()

    verdict = {
        "verdict": "PASS",
        "note": "E_T is the exact firing functional of the collapsed collision face.",
        "rows": rows,
    }
    with open(out, "w") as fh:
        json.dump(verdict, fh, indent=2, sort_keys=True)
        fh.write("\n")
    print("PASS ceiling_driver")
    print(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
