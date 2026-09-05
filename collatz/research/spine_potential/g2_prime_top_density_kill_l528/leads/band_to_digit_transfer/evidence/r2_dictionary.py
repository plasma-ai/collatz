"""RESOLVE 4.10 — independent check of C2 (lifted zero-run/coset bridge).

Written from ZERO_RUN_COSET_BRIDGE.md's STATEMENT alone; no attack or
converge driver code read or reused.

  A. LIFTED DIVISION: s_0 = C, eps_i = s_i mod 2, s_{i+1} = (s_i+eps_i P)/2:
     - eps stream = LSB-first binary digits of -C/P in Z_2 (computed
       independently as (-C * P^{-1}) mod 2^M);
     - (2): s_i == C 2^{-i} (mod P) at every i;
     - (3) BOTH DIRECTIONS: zero run of length l at i <=> s_i = 2^l s_{i+l};
     - maximality: run maximal on the right iff s_{i+l} odd;
     - canonical persistence: s_i < P => s_{i+1} < P, and then s_i = b_i;
     - (4): from canonical i, l zero digits <=> b_i = 2^l b_{i+l} and
       0 < b_{i+l}/P < 2^{-l}  (both directions).
  B. MUTATIONS:
     - wrong sign: the parity stream of [-C 2^{-i}]_P disagrees with the
       true digit stream for EVERY pair (fires each pair);
     - early reduction: positions with s_i >= P where parity(s_i mod P)
       differs from parity(s_i) — each is a digit-changing reduction.
  C. CORNER ENDPOINT (gap-one corner words): P_N = 3^{D_N}, Q_N = 2^{H_N},
     rbar_N = [-C_N P_N^{-1}]_{Q_N}, a_N = (P_N rbar_N + C_N)/Q_N:
     - a_N is a positive integer, a_N == C_N Q_N^{-1} (mod P_N);
     - a_N IS the lifted division state after H_N digits from s_0 = C_N;
     - digits eps_0..eps_{H_N-1} are the bits of rbar_N;
     - identity (6) as exact Fractions;
     - low lift a_N < P_N <=> a_N = [C_N Q_N^{-1}]_{P_N};
     - C_N is a unit mod 3 at gap one (C_N == 2^{H_{N-1}} mod 3).

Usage: python r2_dictionary.py  (writes output/r2_dictionary.json)
"""

import json
import math
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from resolve_common import inv_mod, least_pos, named_corner_words, word_states

OUT = Path(__file__).resolve().parent / "output" / "r2_dictionary.json"
report = {}
fails = []


def check(cond: bool, msg: str):
    if not cond:
        fails.append(msg)
        print(f"FAIL {msg}")


def division_states(C: int, P: int, M: int):
    """Lifted long-division states s_0..s_M and digits eps_0..eps_{M-1}."""
    s = [C]
    eps = []
    for _ in range(M):
        e = s[-1] & 1
        eps.append(e)
        s.append((s[-1] + e * P) // 2)
    return s, eps


# ---- A + B ---------------------------------------------------------------
pairs = 0
states_checked = 0
runs_checked = 0
sign_fired = 0
early_red_witnesses = 0
M = 34
for P in range(3, 140, 2):
    for C in range(1, 4 * P):
        if math.gcd(C, P) != 1 or math.gcd(C, 2) == 0 and False:
            continue
        if math.gcd(C, P) != 1:
            continue
        pairs += 1
        s, eps = division_states(C, P, M)
        # digits vs independent 2-adic expansion of -C/P
        mod = 1 << M
        x = (-C * inv_mod(P, mod)) % mod
        check(all(((x >> i) & 1) == eps[i] for i in range(M)),
              f"A digits C={C} P={P}")
        # (2)
        for i, si in enumerate(s):
            check(si % P == (C * inv_mod(pow(2, i, P), P)) % P,
                  f"A (2) C={C} P={P} i={i}")
            states_checked += 1
        # (3) both directions, all i, l in window
        for i in range(M - 10):
            for l in range(1, 10):
                zero_run = all(e == 0 for e in eps[i:i + l])
                halving = s[i] == (1 << l) * s[i + l]
                check(zero_run == halving,
                      f"A (3) C={C} P={P} i={i} l={l}")
                runs_checked += 1
                if zero_run:
                    maximal = (i + l == M) or eps[i + l] == 1
                    check(maximal == (s[i + l] & 1 == 1) or i + l == M,
                          f"A maximality C={C} P={P} i={i} l={l}")
        # canonical persistence + b_i equality + (4)
        entered = None
        for i, si in enumerate(s):
            if si < P:
                entered = i
                break
        check(entered is not None, f"A never canonical C={C} P={P}")
        if entered is None:
            continue
        b = [least_pos(C * inv_mod(pow(2, i, P), P), P) for i in range(M + 1)]
        for i in range(entered, M):
            check(s[i + 1] < P, f"A persistence C={C} P={P} i={i}")
            check(s[i] == b[i], f"A s=b C={C} P={P} i={i}")
        for i in range(entered, M - 10):
            for l in range(1, 10):
                zero_run = all(e == 0 for e in eps[i:i + l])
                hugging = (b[i] == (1 << l) * b[i + l]
                           and 0 < Fraction(b[i + l], P) < Fraction(1, 1 << l))
                check(zero_run == hugging, f"A (4) C={C} P={P} i={i} l={l}")
        # B: wrong-sign mutation — parity of [-C 2^{-i}]_P vs true digits
        wrong = [least_pos(-C * inv_mod(pow(2, i, P), P), P) & 1
                 for i in range(M)]
        if any(wrong[i] != eps[i] for i in range(M)):
            sign_fired += 1
        # B: early reduction — digit-changing mod-P reductions of high states
        for si in s:
            if si >= P and (si % P) & 1 != si & 1:
                early_red_witnesses += 1

check(sign_fired == pairs, f"B sign mutation fired {sign_fired}/{pairs}")
check(early_red_witnesses > 0, "B no early-reduction witness")
print(f"A PASS lifted division on {pairs} (C,P) pairs incl. C>P: digits = "
      f"2-adic expansion of -C/P, (2) on {states_checked} states, (3) both "
      f"directions on {runs_checked} (i,l) windows, canonical persistence, "
      f"(4) both directions")
print(f"B PASS mutations: wrong-sign fired {sign_fired}/{pairs} pairs; "
      f"{early_red_witnesses} digit-changing early reductions (integer lift "
      f"is load-bearing)")
report["A"] = {"pairs": pairs, "states": states_checked,
               "run_windows": runs_checked}
report["B"] = {"sign_fired": sign_fired,
               "early_reduction_witnesses": early_red_witnesses}

# ---- C. corner endpoint --------------------------------------------------
words = named_corner_words(30)
corner = {}
low_seen = high_seen = 0
for name, (dw, gw) in words.items():
    n_hops = min(len(gw) - 1, len(dw) - 2, 80)
    id6 = lift_eq = 0
    for N, D, H, C in word_states(dw, gw, n_hops):
        if N < 1:
            continue
        PN, QN = 3 ** D, 1 << H
        # gap-one unit fact: C_N == 2^{H_{N-1}} (mod 3), a unit
        check(C % 3 == pow(2, H - gw[N - 1] - dw[N], 3),
              f"C unit form {name} N={N}")
        check(C % 3 != 0, f"C unit C_N {name} N={N}")
        rbar = least_pos(-C * inv_mod(PN, QN), QN)
        aN, rem = divmod(PN * rbar + C, QN)
        check(rem == 0 and aN > 0, f"C a_N integer {name} N={N}")
        check(aN % PN == (C * inv_mod(QN % PN, PN)) % PN,
              f"C (7) {name} N={N}")
        # a_N = division state after H_N digits; digits = bits of rbar
        s, eps = division_states(C, PN, H)
        check(s[H] == aN, f"C lifted state {name} N={N}")
        check(sum(e << i for i, e in enumerate(eps)) == rbar % QN
              or rbar == QN and all(e == 0 for e in eps),
              f"C digits=rbar {name} N={N}")
        lift_eq += 1
        # (6) exact
        check(Fraction(-C, PN) == rbar - QN * Fraction(aN, PN),
              f"C (6) {name} N={N}")
        id6 += 1
        if aN < PN:
            low_seen += 1
            check(aN == least_pos(C * inv_mod(QN % PN, PN), PN),
                  f"C low-lift canonical {name} N={N}")
        else:
            high_seen += 1
    corner[name] = {"hops": n_hops, "identity6": id6, "lift_state": lift_eq}
    print(f"C PASS {name}: {n_hops} hops — a_N = division state at H_N, "
          f"digits = bits of rbar_N, (6) exact, low/high lift dichotomy")
report["C"] = corner
report["lift_census"] = {"low": low_seen, "high": high_seen}
print(f"C lift census across words: low={low_seen} high={high_seen}")

report["fails"] = fails
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(report, indent=2) + "\n")
if fails:
    print(f"RESULT FAIL ({len(fails)} failures)")
    sys.exit(1)
print("RESULT ALL PASS r2 dictionary (C2) — independent implementation")
