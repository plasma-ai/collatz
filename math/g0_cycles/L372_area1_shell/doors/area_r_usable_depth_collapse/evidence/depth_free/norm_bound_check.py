#!/usr/bin/env python3
"""Checker for the norm-bound threshold theorem (RESOLVE 2.10 new work).

Certifies, with integers only:
  [T1] sqrt2 + sqrt5 + sqrt10 < 7  (so phi(1+sqrt2) < 4);
  [T2] lambda(M(w)) <= (1+sqrt2)^a phi^(t-a) word-by-word for all t <= 14;
  [T3] no {1,2}-word with 2-density <= 1/2 survives (G), exhaustively t <= 18
       under the exact Perron criterion (f(2^t) sign, trace/det integers);
  [T4] 0.5296 < sigma* < 0.5297  (integer-bracket powers, scale 10^40);
  [T5] the crossover's upper side: at (13,7) exactly 13 survivors, all
       rotations of 2^7 1^6; at (18,11) zero failing words.

Controls (--control, each must exit 1):
  cert_break  -- tighten [T1]'s bound to 6.8 (false: the sum is 6.81256..);
  k_proxy     -- classify (13,7) by the continuant entry K <= 2^t instead of
                 the Perron root (the defect found in the first sweep engine).
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from fractions import Fraction
from itertools import combinations
from pathlib import Path

FAILURES: list[str] = []


def check(label, ok, detail=""):
    print(f"[{label}] {'PASS' if ok else 'FAIL'} {detail}")
    if not ok:
        FAILURES.append(label)


def word_matrix(word):
    m11, m12, m21, m22 = 1, 0, 0, 1
    for a in reversed(word):
        m11, m12, m21, m22 = a * m11 + m21, a * m12 + m22, m11, m12
    return m11, m12, m21, m22


def survives(word):
    """Exact Perron criterion: lambda(M(w)) > 2^t  <=>  f(2^t) < 0."""
    m11, m12, m21, m22 = word_matrix(word)
    tr, det = m11 + m22, m11 * m22 - m12 * m21
    x = 1 << len(word)
    return x * x - tr * x + det < 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--bound-len", type=int, default=14)
    ap.add_argument("--sweep-len", type=int, default=18)
    ap.add_argument("--control", choices=["cert_break", "k_proxy"], default=None)
    args = ap.parse_args()

    # [T1] the integer certificate
    S = 10 ** 6
    ups = []
    for n in (2, 5, 10):
        lo = math.isqrt(n * S * S)
        assert lo * lo != n * S * S
        ups.append(lo + 1)                      # upper bracket: sqrt(n) < up/S
    bound = 7 * S if args.control != "cert_break" else 68 * S // 10
    check("T1", sum(ups) < bound,
          f"sqrt2+sqrt5+sqrt10 <= {sum(ups)/S:.6f} < {bound/S}")

    # [T2] the bound word-by-word (rational upper brackets for phi, 1+sqrt2)
    phi_up = Fraction(S + ups[1], 2 * S)
    sil_up = 1 + Fraction(ups[0], S)
    ok2, count2 = True, 0
    for t in range(1, args.bound_len + 1):
        for bits in range(1 << t):
            w = [2 if (bits >> i) & 1 else 1 for i in range(t)]
            a = sum(1 for x in w if x == 2)
            m11, m12, m21, m22 = word_matrix(w)
            tr, det = m11 + m22, m11 * m22 - m12 * m21
            B = sil_up ** a * phi_up ** (t - a)
            if not (B * B - tr * B + det >= 0 and 2 * B >= tr):
                ok2 = False
            count2 += 1
    check("T2", ok2, f"lambda <= (1+sqrt2)^a phi^(t-a) on all {count2} words, "
          f"t <= {args.bound_len}")

    # [T3] the theorem's conclusion, exhaustively within the sweep box
    ok3 = True
    for t in range(1, args.sweep_len + 1):
        for bits in range(1 << t):
            w = [2 if (bits >> i) & 1 else 1 for i in range(t)]
            if 2 * sum(1 for x in w if x == 2) <= t and survives(w):
                ok3 = False
    check("T3", ok3, f"no survivor at 2-density <= 1/2, t <= {args.sweep_len}")

    # [T4] sigma* brackets
    def mixed_lt(s_num, s_den):
        SC = 10 ** 40
        lo2 = math.isqrt(2 * SC * SC)
        lo5 = math.isqrt(5 * SC * SC)
        sil = (Fraction(SC + lo2, SC), Fraction(SC + lo2 + 1, SC))
        phi = (Fraction(SC + lo5, 2 * SC), Fraction(SC + lo5 + 1, 2 * SC))
        two = Fraction(2) ** s_den
        if sil[1] ** s_num * phi[1] ** (s_den - s_num) < two:
            return True
        if sil[0] ** s_num * phi[0] ** (s_den - s_num) > two:
            return False
        raise AssertionError("brackets too coarse")
    check("T4", mixed_lt(5296, 10000) and not mixed_lt(5297, 10000),
          "0.5296 < sigma* < 0.5297")

    # [T5] the two-sided crossover localization witnesses
    surv13 = []
    for pos in combinations(range(13), 7):
        w = [2 if i in pos else 1 for i in range(13)]
        if args.control == "k_proxy":
            if word_matrix(w)[0] > (1 << 13):
                surv13.append(w)
        elif survives(w):
            surv13.append(w)
    blocked = [2] * 7 + [1] * 6
    rots = {tuple(blocked[i:] + blocked[:i]) for i in range(13)}
    check("T5a", len(surv13) == 13 and {tuple(w) for w in surv13} == rots,
          f"(13,7): exactly 13 survivors = rotations of 2^7 1^6 "
          f"(found {len(surv13)})")
    fails18 = sum(1 for pos in combinations(range(18), 11)
                  if not survives([2 if i in pos else 1 for i in range(18)]))
    check("T5b", fails18 == 0, f"(18,11): {fails18} failing words of 31824")

    Path(args.out).write_text(json.dumps(
        {"control": args.control, "failures": FAILURES,
         "status": "pass" if not FAILURES else "fail"}, indent=1) + "\n")
    print(json.dumps({"status": "pass" if not FAILURES else "fail"}))
    return 0 if not FAILURES else 1


if __name__ == "__main__":
    sys.exit(main())
