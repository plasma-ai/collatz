"""RESOLVE 4.10 — independent check of C1 (exact digit extraction).

Written from DIGIT_EXTRACTION_LEMMA.md's STATEMENT alone; no attack or
converge driver code read or reused.  Checks, with exact integers only:

  A. TRUE-ORBIT ANCHORING: the (D,H,C) recursion is the real shortcut
     dynamics: 2^{H_N} m_N = 3^{D_N} m_0 + C_N on genuine positive orbits,
     and identities (3)/(4) hold with m_* replaced by the true seed m_0.
     Mutation: (4) with the sign of the 2^{H_N} shift dropped must fail.
  B. TELESCOPE (1) as exact Fractions, exhaustively at small (d,g).
  C. EXACT VALUATION (2): v_2(S_2 - S_N) = H_N exactly (bit H_N set,
     checked mod 2^{H_N+3}); identities (3),(4); cutoff sharpness (the
     finite rational and the seed differ by exactly 2^{H_N} mod 2^{H_N+1}).
  D. NAMED LONG WORDS: constant (d=2,g=1: S_2 = 1, m_* = -1), member c,
     all_P, PQ_alternating, QP_alternating — cross-stage cylinder
     coherence: (3) at stage N+1 restricted mod 2^{H_N+1} equals (4) at
     stage N (both compute m_* digits).
     Two-route S_2 consistency: term summation vs C_K 3^{-D_K} at depth K.

Usage: python r1_digit_extraction.py  (writes output/r1_digit_extraction.json)
"""

import itertools
import json
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from resolve_common import (
    inv_mod,
    least_pos,
    named_corner_words,
    orbit_word,
    s2_mod,
    v2,
    word_states,
)

OUT = Path(__file__).resolve().parent / "output" / "r1_digit_extraction.json"
report = {}
fails = []


def check(cond: bool, msg: str):
    if not cond:
        fails.append(msg)
        print(f"FAIL {msg}")


# ---- A. true-orbit anchoring -------------------------------------------
orbit_checks = 0
mutation_a = 0
HOPS = 7
for m0 in range(1, 6000, 2):
    for d0 in (1, 2, 3):
        d, g, m = orbit_word(m0, d0, HOPS)
        for N, D, H, C in word_states(d, g, HOPS):
            # hop identity
            check((1 << H) * m[N] == 3 ** D * m0 + C,
                  f"A hop identity m0={m0} d0={d0} N={N}")
            check(m[N] & 1 == 1, f"A mantissa odd m0={m0} N={N}")
            if N >= 1:
                check(C & 1 == 1, f"A C_N odd m0={m0} N={N}")
                mod = 1 << H
                # (3) with the true seed
                check(m0 % mod == (-C * inv_mod(3 ** D, mod)) % mod,
                      f"A (3) m0={m0} d0={d0} N={N}")
                # (4) with the true seed
                mod2 = mod << 1
                rhs = (((1 << H) - C) * inv_mod(3 ** D, mod2)) % mod2
                check(m0 % mod2 == rhs, f"A (4) m0={m0} d0={d0} N={N}")
                check(rhs & 1 == 1, f"A (4) odd m0={m0} d0={d0} N={N}")
                # mutation: (4) without the 2^{H_N} shift must fail somewhere
                if m0 % mod2 != (-C * inv_mod(3 ** D, mod2)) % mod2:
                    mutation_a += 1
            orbit_checks += 1
check(mutation_a > 0, "A mutation (shift dropped) never fired")
print(f"A PASS true-orbit anchoring: {orbit_checks} (m0,d0,N) states, "
      f"hop identity + (3) + (4) + oddness; shift-dropped mutation fired "
      f"{mutation_a} times")
report["A"] = {"states": orbit_checks, "mutation_fired": mutation_a}

# ---- B. telescope (1) exact, exhaustive small words ---------------------
tele = 0
LEN = 4
for dw in itertools.product((1, 2, 3), repeat=LEN + 1):
    for gw in itertools.product((1, 2, 3), repeat=LEN):
        S = Fraction(0)
        D = H = 0
        for k in range(LEN):
            Dk1 = D + dw[k]
            S += Fraction(2 ** H * (2 ** gw[k] - 1), 3 ** Dk1)
            D = Dk1
            H += gw[k] + dw[k + 1]
        for N, DN, HN, CN in word_states(dw, gw, LEN):
            pass
        check(S == Fraction(CN, 3 ** DN), f"B telescope d={dw} g={gw}")
        tele += 1
print(f"B PASS telescope (1) on {tele} exhaustive words "
      f"(len {LEN}, d,g in {{1,2,3}})")
report["B"] = {"words": tele}

# ---- C. exact valuation + identities + sharpness, exhaustive ------------
val_checks = 0
sharp_fired = 0
LEN2 = 3
EXT = 14  # extension letters so H reaches past the modulus
for dw in itertools.product((1, 2, 3), repeat=LEN2 + 1):
    for gw in itertools.product((1, 2, 3), repeat=LEN2):
        dfull = list(dw) + [1] * EXT
        gfull = list(gw) + [1] * EXT
        states = list(word_states(dfull, gfull, LEN2))
        for N, D, H, C in states[1:]:
            M = H + 3
            S2 = s2_mod(dfull, gfull, M)
            mod = 1 << M
            diff = (S2 - C * inv_mod(3 ** D, mod)) % mod
            # (2): v_2 exactly H_N
            check(diff != 0 and v2(diff) == H, f"C (2) d={dw} g={gw} N={N}")
            mstar = (-S2) % mod
            # (3)
            check(mstar % (1 << H) == (-C * inv_mod(3 ** D, 1 << H)) % (1 << H),
                  f"C (3) d={dw} g={gw} N={N}")
            # (4)
            mod1 = 1 << (H + 1)
            rhs = (((1 << H) - C) * inv_mod(3 ** D, mod1)) % mod1
            check(mstar % mod1 == rhs, f"C (4) d={dw} g={gw} N={N}")
            check(rhs & 1 == 1, f"C (4) oddness d={dw} g={gw} N={N}")
            # sharpness: finite rational differs from seed by exactly 2^H
            finite = (-C * inv_mod(3 ** D, mod1)) % mod1
            if (finite - mstar) % mod1 == (1 << H):
                sharp_fired += 1
            else:
                check(False, f"C sharpness d={dw} g={gw} N={N}")
            val_checks += 1
print(f"C PASS exact valuation (2), (3), (4), oddness on {val_checks} "
      f"(word,N) states (exhaustive len {LEN2} + gap-one tail); cutoff "
      f"sharpness fired {sharp_fired} times")
report["C"] = {"states": val_checks, "sharpness_fired": sharp_fired}

# ---- D. named long words ------------------------------------------------
words = named_corner_words(40)  # 40 macroblocks = 1000 parity letters
# the constant word d=2, g=1
words["constant_d2"] = ([2] * 400, [1] * 399)

named_results = {}
for name, (dw, gw) in words.items():
    n_hops = min(len(gw) - 1, len(dw) - 2, 300)
    states = list(word_states(dw, gw, n_hops))
    _, Dl, Hl, Cl = states[-1]
    # S_2 mod 2^{H_last} two ways: term summation vs C_last 3^{-D_last}
    M = Hl
    S2_terms = s2_mod(dw, gw, M)
    S2_deep = (Cl * inv_mod(3 ** Dl, 1 << M)) % (1 << M)
    check(S2_terms == S2_deep, f"D two-route S_2 {name}")
    coherence = 0
    for i in range(1, len(states) - 1):
        N, D, H, C = states[i]
        N1, D1, H1, C1 = states[i + 1]
        mod1 = 1 << (H + 1)
        odd_rep = (((1 << H) - C) * inv_mod(3 ** D, mod1)) % mod1
        via_next = (-C1 * inv_mod(3 ** D1, mod1)) % mod1
        check(odd_rep == via_next, f"D coherence {name} N={N}")
        coherence += 1
    if name == "constant_d2":
        # S_2 = 1, m_* = -1: check mod 2^{H+1} at every stage
        for N, D, H, C in states[1:]:
            mod1 = 1 << (H + 1)
            check((-1) % mod1
                  == (((1 << H) - C) * inv_mod(3 ** D, mod1)) % mod1,
                  f"D constant m_*=-1 N={N}")
        # exact Fraction: S_N = 1 - (8/9)^N
        SN = Fraction(Cl, 3 ** Dl)
        check(SN == 1 - Fraction(8, 9) ** (len(states) - 1),
              "D constant S_N closed form")
    named_results[name] = {"hops": n_hops, "coherence_checks": coherence,
                           "H_last": Hl}
    print(f"D PASS {name}: {n_hops} hops, two-route S_2 agreement at "
          f"H={Hl}, {coherence} cross-stage cylinder coherence checks")
report["D"] = named_results

report["fails"] = fails
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(report, indent=2) + "\n")
if fails:
    print(f"RESULT FAIL ({len(fails)} failures)")
    sys.exit(1)
print("RESULT ALL PASS r1 digit extraction (C1) — independent implementation")
