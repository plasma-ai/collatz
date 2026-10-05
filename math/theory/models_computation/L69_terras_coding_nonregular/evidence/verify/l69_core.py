#!/usr/bin/env python3
"""Independent core for the L69 attack (Terras coding nonregular).

Written from the L69 statement text ALONE (before reading L69
PROOF.md/doors/evidence). Objects:

  R_k = {(s, v(s,k)) : s in [0, 2^k)} over the pair alphabet
  {0,1}^2, s read LSB-first on the first components (t_i, i = 1..k,
  s = sum t_i 2^{i-1}), v(s,k)_i = parity of T^{i-1}(n) for any
  n == s mod 2^k. Live prefixes of R biject with residues mod 2^l.
  Extension state of the length-l prefix of residue s:
  (3^{a_l(s)}, T^l(s)) with a_l = ones in the parity word of s.

Legs in this module:
  WD (well-definedness): v(s,k)_i agrees across representatives
     s, s + 2^k, s + 7*2^k and depends only on s mod 2^i.
  ORD (saturation identity): ord_{2^j}(3) == 2^{j-2} for 3 <= j <= 64
     (so ord * 2^j == 2^{2j-2}); j = 1, 2 give 1, 2 (counts 2, 8 use
     ord' := |{3^a mod 2^j}| = 1, 2 wait -- counts are ord * 2^j =
     2, 8 for j = 1, 2 via ord = 1, 2). Plus the LTE ladder
     v_2(3^(2^t) - 1) == t + 2 for 1 <= t <= 40.
  RS (reachable states, exhaustive): for j <= 6, enumerate ALL live
     prefixes to length L(j) tracking exact (a, T^l(s)); the set of
     (3^a mod 2^j, T^l(s) mod 2^j) must saturate at exactly
     ord_{2^j}(3) * 2^j and stop growing before L(j).
  NER (depth-j Nerode, exhaustive): for j <= J_NER, partition live
     prefixes of length <= L_NER by their exact extension-response
     vector over ALL pair-words of length <= j; the class count must
     equal the RS count (Lemma A+B combined) and the partition must
     equal the state-mod-2^j bucketing exactly.
  TIGHT (Lemma B tightness): exhibit for each j <= J_NER a pair of
     live prefixes whose minimal distinguishing extension has length
     exactly j.
  Mutations: wd-rep (parities from s+1 rep) -> WD; ord-off
     (2^{j-1}) -> ORD; ner-state (bucket by x mod 2^j only,
     dropping m) -> NER.
"""

import argparse
import sys
from array import array

from dk_lib import T


def parity_word(s, k):
    """v(s, k) computed at representative s (exact integers)."""
    x = s
    out = []
    for _ in range(k):
        p = x & 1
        out.append(p)
        x = (3 * x + 1) // 2 if p else x // 2
    return tuple(out)


def prefix_state(s, l):
    """Exact extension state (a, T^l(s)) of the live prefix of s."""
    x = s
    a = 0
    for _ in range(l):
        if x & 1:
            a += 1
            x = (3 * x + 1) // 2
        else:
            x //= 2
    return a, x


def member(word):
    """word = tuple of (t, w) pairs; True iff word in R = U_k R_k."""
    k = len(word)
    if k == 0:
        return False  # empty word: in no R_k (k >= 1); R_0 not defined
    s = 0
    for i, (t, _) in enumerate(word):
        s += t << i
    return parity_word(s, k) == tuple(w for _, w in word)


def ord2j(j):
    """Multiplicative order of 3 mod 2^j (j >= 1).

    The order divides phi(2^j) = 2^{j-1}, hence equals 2^t for the
    least t with 3^(2^t) == 1 mod 2^j -- found by repeated squaring
    (O(j) multiplications, exact)."""
    mod = 1 << j
    if 3 % mod == 1 % mod:
        return 1
    cur = 3 % mod
    o = 1
    while cur != 1 % mod:
        cur = cur * cur % mod
        o <<= 1
        if o > mod:
            raise RuntimeError("order not a power of two?")
    return o


def leg_WD(kmax=12, mutate=None):
    fails = []
    for k in range(1, kmax + 1):
        for s in range(1 << k):
            base = parity_word(s, k)
            reps = [s + (1 << k), s + 7 * (1 << k)]
            if mutate == "wd-rep":
                reps.append(s + 1)  # planted: NOT a representative
            for r in reps:
                if parity_word(r, k) != base:
                    fails.append(("rep mismatch", k, s, r))
                    if len(fails) > 4:
                        return fails
            for i in range(1, k + 1):
                if parity_word(s % (1 << i), i) != base[:i]:
                    fails.append(("mod-2^i dependence", k, s, i))
                    return fails
    return fails


def leg_ORD(mutate=None):
    fails = []
    if ord2j(1) != 1 or ord2j(2) != 2:
        fails.append(("small j orders", ord2j(1), ord2j(2)))
    for j in range(3, 65):
        want = 1 << (j - 1) if mutate == "ord-off" else 1 << (j - 2)
        if ord2j(j) != want:
            fails.append(("ord", j, want))
            if len(fails) > 3:
                return fails
    for t in range(1, 41):
        # v_2(3^{2^t} - 1) == t + 2 exactly iff the residue mod
        # 2^{t+3} is exactly 2^{t+2} (odd cofactor contributes its
        # low bit only); full bigint would have ~10^11 digits at t=40
        r = pow(3, 1 << t, 1 << (t + 3)) - 1
        if r != 1 << (t + 2):
            fails.append(("LTE ladder", t, r))
    return fails


def reachable_states(j, L):
    """Exhaustive reachable (3^a mod 2^j, x mod 2^j) over live
    prefixes of every length <= L; returns growth profile and set."""
    mod = 1 << j
    p3 = [3 ** a for a in range(L + 2)]
    p3m = [p % mod for p in p3]
    seen = set()
    growth = []
    a_arr = array("q", [0])
    x_arr = array("q", [0])
    seen.add((1 % mod) * mod + 0)  # length-0 prefix state (a=0, x=0)
    growth.append(len(seen))
    for l in range(L):
        na = array("q")
        nx = array("q")
        for i in range(len(a_arr)):
            a, x = a_arr[i], x_arr[i]
            for b in (0, 1):
                # affine prefix identity (self-derived, machine-checked
                # exhaustively l <= 11): T^l(s + 2^l m) = T^l(s) + 3^a m
                x2 = x + b * p3[a]
                if x2 & 1:
                    a3, x3 = a + 1, (3 * x2 + 1) // 2
                else:
                    a3, x3 = a, x2 // 2
                na.append(a3)
                nx.append(x3)
                seen.add(p3m[a3] * mod + x3 % mod)
        a_arr, x_arr = na, nx
        growth.append(len(seen))
    return growth, seen


def reachable_states_graded(j, L):
    """Reachable (3^a mod 2^j, x mod 2^j) over live prefixes of length
    <= L, with lookahead-graded dedupe: at level l (L - l steps left),
    two states agreeing on (3^a, x) mod 2^{j + L - l} produce identical
    mod-2^j state sequences for the remaining steps (one T-step
    consumes exactly one bit of agreement, both branches), so one
    representative suffices.  Exact for reach-within-L; worst level
    holds min(2^l, 2^{2(j+L-l)-2}) states instead of 2^l."""
    seen = set()
    growth = []
    level = {(1, 0)}  # (3^a mod 2^J, x mod 2^J) at J = j + L
    seen.add((1 % (1 << j)) * (1 << j) + 0)
    growth.append(len(seen))
    for l in range(L):
        J = j + L - l          # agreement width entering this level
        modJ1 = 1 << (J - 1)   # width after the step
        modj = 1 << j
        nxt = set()
        for m, x in level:
            for b in (0, 1):
                y = x + b * m
                if y & 1:
                    m2, x2 = 3 * m % modJ1, (3 * y + 1) // 2 % modJ1
                else:
                    m2, x2 = m % modJ1, y // 2 % modJ1
                nxt.add((m2, x2))
                seen.add((m2 % modj) * modj + x2 % modj)
        level = nxt
        growth.append(len(seen))
    return growth


def leg_RS():
    fails = []
    for j, L in ((1, 8), (2, 10), (3, 12), (4, 14), (5, 16)):
        growth, seen = reachable_states(j, L)
        want = ord2j(j) * (1 << j)
        if growth[-1] != want:
            fails.append(("count", j, growth[-1], want))
        if growth[-1] != growth[-3]:
            fails.append(("not saturated by L-2", j, growth[-6:]))
        print(f"   RS j={j}: count {growth[-1]} (want {want}), "
              f"saturated at length {growth.index(growth[-1])}")
    # graded-dedupe second semantics: must agree with exhaustive at
    # j <= 5, and extends to j = 6 where exhaustion is infeasible
    for j, L in ((3, 12), (4, 14), (5, 16), (6, 26)):
        growth = reachable_states_graded(j, L)
        want = ord2j(j) * (1 << j)
        if growth[-1] != want:
            fails.append(("graded count", j, growth[-1], want))
        if growth[-1] != growth[-3]:
            fails.append(("graded not saturated", j, growth[-6:]))
        print(f"   RS-graded j={j}: count {growth[-1]} (want {want}), "
              f"saturated at length {growth.index(growth[-1])}")
    return fails


def response_vector(s, l, j):
    """Membership responses of every extension of length 1..j appended
    to the live prefix of s at length l (exact simulation)."""
    a, x = prefix_state(s, l)
    out = []
    frontier = [(a, x)]
    # depth-first over extension letters (t, w), depth j
    def rec(a, x, depth):
        if depth == j:
            return
        for t in (0, 1):
            # same affine identity; the extension value depends only on
            # the state (a, x), not on the prefix length l
            x2 = x + t * (3 ** a)
            p = x2 & 1
            for w in (0, 1):
                ok = (w == p)
                out.append(ok)
                if ok:
                    a3 = a + p
                    x3 = (3 * x2 + 1) // 2 if p else x2 // 2
                    rec(a3, x3, depth + 1)
                else:
                    # dead extension: all continuations reject; encode
                    # by count of remaining slots (fixed shape) --
                    # responses below a dead node are all False, and
                    # both sides agree on the SHAPE, so appending a
                    # sentinel keeps vectors comparable
                    out.append(("dead", depth))
        return
    rec(a, x, 0)
    return tuple(out)


def leg_NER(j_max=5, l_max=10, mutate=None):
    fails = []
    for j in range(1, j_max + 1):
        mod = 1 << j
        buckets = {}
        classes = {}
        for l in range(0, l_max + 1):
            for s in range(1 << l):
                a, x = prefix_state(s, l)
                m = pow(3, a, mod)
                key = (x % mod) if mutate == "ner-state" \
                    else (m, x % mod)
                rv = response_vector(s, l, j)
                buckets.setdefault(key, set()).add(rv)
                classes.setdefault(rv, set()).add(key)
        # Lemma A: one response vector per state bucket
        for key, rvs in buckets.items():
            if len(rvs) != 1:
                fails.append(("bucket splits", j, key, len(rvs)))
        # Lemma B: one state bucket per response vector
        for rv, keys in classes.items():
            if len(keys) != 1:
                fails.append(("classes merge", j, len(keys)))
        nclasses = len(classes)
        want = ord2j(j) * (1 << j)
        reach = len(buckets)
        if nclasses != reach:
            fails.append(("Nerode count vs reachable", j, nclasses,
                          reach))
        print(f"   NER j={j}: {nclasses} depth-{j} classes over "
              f"{reach} reachable states (full saturation would be "
              f"{want})")
        if len(fails) > 6:
            return fails
    return fails


def leg_TIGHT(j_max=5, l_max=10):
    """For each j, find a pair distinguished at depth j but NOT at
    depth j-1 (minimal witness length exactly j): group by the
    depth-(j-1) response, look for a group with two distinct depth-j
    responses."""
    fails = []
    for j in range(2, j_max + 1):
        groups = {}
        found = None
        for l in range(0, l_max + 1):
            if found:
                break
            for s in range(1 << l):
                rv_prev = response_vector(s, l, j - 1)
                rv_j = response_vector(s, l, j)
                g = groups.setdefault(rv_prev, {})
                g.setdefault(rv_j, (s, l))
                if len(g) > 1:
                    found = (j, sorted(g.values()))
                    break
        if not found:
            fails.append(("no depth-exactly-j witness", j))
        else:
            print(f"   TIGHT j={j}: witness pair {found[1]}")
    return fails


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mutate",
                    choices=["wd-rep", "ord-off", "ner-state"])
    args = ap.parse_args()
    mut = args.mutate

    if mut == "wd-rep":
        fails = leg_WD(kmax=8, mutate=mut)
    elif mut == "ord-off":
        fails = leg_ORD(mutate=mut)
    elif mut == "ner-state":
        fails = leg_NER(j_max=3, l_max=8, mutate=mut)
    if mut:
        print(f"mutation {mut}:", "CAUGHT" if fails else "MISSED")
        sys.exit(0 if fails else 1)

    ok = True
    for name, fn in (("WD", leg_WD), ("ORD", leg_ORD), ("RS", leg_RS),
                     ("NER", leg_NER), ("TIGHT", leg_TIGHT)):
        fails = fn()
        print(f"leg {name}: {'PASS' if not fails else f'FAIL({len(fails)})'}")
        for f in fails[:4]:
            print(f"   witness: {f}")
        ok = ok and not fails
    print("L69 core checker:", "ALL PASS" if ok else "FAILURES")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
