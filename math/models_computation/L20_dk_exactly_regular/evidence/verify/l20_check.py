#!/usr/bin/env python3
"""Independent adversarial checker for L20 (D_k exactly regular).

Written from the L20 statement text alone; frozen before opening any
author evidence code under L20/L21/L22/L69. Machinery: dk_lib.py
(own affine identity, own trie+comparator DFA, Moore minimization).

Legs:
  E (even-k table): minimal complete-DFA sizes (dead state counted)
    for even k = 2..18 must equal 5, 7, 10, 25, 38, 75, 118, 352, 645.
  O (odd-k extension, ORIGINAL -- never computed in old or new world):
    minimal sizes for odd k = 1..17, printed for the record.
  X (oracle cross-validation): dfa(enc(n)) == sigma_leq(n, k) for all
    n <= N_X at k <= 14; n <= N_X_HI for k = 15..18. Tests the
    EXACTLY clause: no finite correction can hide below N_X.
  S (threshold-straddling sweep, mine): for k in K_STRADDLE, EVERY
    class c mod 2^k: dipping classes at m in {M_c - 1, M_c, M_c + 1},
    no-dip classes at m in {0, 1, 2}: oracle sigma_leq must equal
    (hasdip and m >= M_c) -- the per-class collapse clause -- and the
    DFA must agree on the encodings.
  M (M_c in {0,1}): max M_c over classes per even k <= 18 is <= 1;
    odd-k maxima printed (extension).
  H (hand count, k = 2): D_2 = evens U {n == 1 mod 4, n >= 5}; the
    5-state minimal machine derived by hand (start, odd-1-read,
    lastbit-0, lastbit-1-accept, dead) -- machine size must be 5 and
    spot words agree: reject 1, 3, 7, 11; accept 2, 5, 13; reject
    non-canonical words 0, 10, 0110.
  Mutations: thresh (N off by one) -> S; cmp (strict comparator) -> S;
    enc (MSB-first oracle cross-check) -> X.
"""

import argparse
import sys
import time

from dk_lib import (T, build_dk_dfa, class_data, dfa_accept, enc,
                    jdip_table, moore_min_size, sigma_leq)

CLAIMED_EVEN = {2: 5, 4: 7, 6: 10, 8: 25, 10: 38, 12: 75, 14: 118,
                16: 352, 18: 645}
K_MAX = 18
N_X = 40000
N_X_HI = 20000
K_STRADDLE = [2, 3, 8, 12, 16, 17, 18]


def build_all(kmax, mutate=None):
    jdip = jdip_table(1 << (kmax - 1) if kmax > 1 else 2, kmax)
    dfas = {}
    for k in range(1, kmax + 1):
        t0, t1, acc = build_dk_dfa(k, jdip, mutate=mutate)
        dfas[k] = (t0, t1, acc)
    return dfas


def leg_E(dfas):
    fails = []
    sizes = {}
    for k, want in CLAIMED_EVEN.items():
        got = moore_min_size(*dfas[k])
        sizes[k] = got
        if got != want:
            fails.append((k, got, want))
    print(f"   even-k sizes: {sizes}")
    return fails


def leg_O(dfas):
    sizes = {k: moore_min_size(*dfas[k]) for k in range(1, K_MAX, 2)}
    print(f"   odd-k sizes (extension, no claim in statement): {sizes}")
    return []  # informational; no stated numbers to diff


def leg_X(dfas, msb=False):
    fails = []
    for k in range(1, K_MAX + 1):
        lim = N_X if k <= 14 else N_X_HI
        t0, t1, acc = dfas[k]
        for n in range(1, lim + 1):
            if dfa_accept(t0, t1, acc, enc(n, msb_first=msb)) \
                    != sigma_leq(n, k):
                fails.append((k, n))
                if len(fails) > 5:
                    return fails
    return fails


def leg_S(dfas, mutate=None):
    fails = []
    for k in K_STRADDLE:
        two_k = 1 << k
        t0, t1, acc = dfas[k]
        for c in range(two_k):
            hasdip, N = class_data(k, c, mutate=mutate)
            if hasdip:
                M = max(0, -((c - N) // two_k))
                ms = {max(0, M - 1), M, M + 1}
            else:
                M = None
                ms = {0, 1, 2}
            for m in ms:
                n = c + m * two_k
                if n < 1:
                    continue
                want = hasdip and m >= M
                if sigma_leq(n, k) != want:
                    fails.append((k, c, m, "oracle vs collapse"))
                elif dfa_accept(t0, t1, acc, enc(n)) != want:
                    fails.append((k, c, m, "dfa vs collapse"))
                if len(fails) > 5:
                    return fails
    return fails


def leg_M(dfas):
    fails = []
    maxima = {}
    for k in range(1, K_MAX + 1):
        two_k = 1 << k
        mx = 0
        for c in range(two_k):
            hasdip, N = class_data(k, c)
            if hasdip:
                mx = max(mx, max(0, -((c - N) // two_k)))
        maxima[k] = mx
        if k % 2 == 0 and mx > 1:
            fails.append((k, mx))
    print(f"   max M_c per k (statement claims <=1 for even k): {maxima}")
    return fails


def leg_H(dfas):
    fails = []
    size = moore_min_size(*dfas[2])
    if size != 5:
        fails.append(("k=2 size", size, 5))
    t0, t1, acc = dfas[2]
    spot = {1: False, 3: False, 7: False, 11: False,
            2: True, 5: True, 13: True, 4: True, 8: True}
    for n, want in spot.items():
        if dfa_accept(t0, t1, acc, enc(n)) != want:
            fails.append(("spot", n, want))
    for word in ([0], [1, 0], [0, 1, 1, 0]):  # non-canonical
        if dfa_accept(t0, t1, acc, word):
            fails.append(("non-canonical accepted", word))
    return fails


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mutate", choices=["thresh", "cmp", "enc"])
    args = ap.parse_args()

    if args.mutate == "enc":
        # unmutated automata, mutated oracle-encoding cross-check
        dfas = build_all(6)
        fails = leg_X({k: dfas[k] for k in range(1, 7)}, msb=True)
        print("mutation enc: leg X", "CAUGHT" if fails else "MISSED")
        sys.exit(0 if fails else 1)
    if args.mutate in ("thresh", "cmp"):
        dfas = build_all(8, mutate=args.mutate)
        global K_STRADDLE
        K_STRADDLE = [2, 3, 5, 8]
        fails = leg_S(dfas, mutate=None)  # honest class data vs mutated DFA
        print(f"mutation {args.mutate}: leg S",
              "CAUGHT" if fails else "MISSED")
        sys.exit(0 if fails else 1)

    t_start = time.time()
    print("building automata k = 1..18 ...")
    dfas = build_all(K_MAX)
    print(f"   built in {time.time() - t_start:.1f}s; raw sizes: "
          f"{ {k: len(dfas[k][0]) for k in (2, 10, 18)} }")

    legs = {"E": lambda: leg_E(dfas), "O": lambda: leg_O(dfas),
            "X": lambda: leg_X(dfas), "S": lambda: leg_S(dfas),
            "M": lambda: leg_M(dfas), "H": lambda: leg_H(dfas)}
    ok = True
    for name, fn in legs.items():
        t0 = time.time()
        fails = fn()
        tag = "PASS" if not fails else f"FAIL({len(fails)})"
        print(f"leg {name}: {tag}  [{time.time() - t0:.1f}s]")
        for f in fails[:4]:
            print(f"   witness: {f}")
        ok = ok and not fails
    print("L20 independent checker:", "ALL PASS" if ok else "FAILURES")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
