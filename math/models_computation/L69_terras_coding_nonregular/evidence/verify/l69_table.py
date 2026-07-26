#!/usr/bin/env python3
"""Third independent min-DFA(R_k) computation for L69, k <= 16.

Written from the L69 statement text alone (before reading L69
PROOF.md/doors/evidence).  Object: for each k, the minimal COMPLETE
DFA (dead state counted, per the cluster convention pinned by L20)
over the four-letter pair alphabet {0,1}^2 accepting exactly the
finite language R_k = {(s, v(s,k)) : s in [0, 2^k)}, residue s
LSB-first on first components, parities on second components.

Construction (different codepath from any author leg): the trie of
live prefixes — level i has exactly 2^i nodes, one per residue
s mod 2^i, carrying the exact extension state (a, x) = (odd steps,
T^i(s)); each node has exactly two live edges (for each residue bit
t, the unique parity w = parity(x + t*3^a) survives), the other two
edges die.  Level-k nodes accept; everything then dies (finite
language).  Minimization: alphabet-generic Moore partition
refinement (own code).

Legs:
  XCHK  (k <= 5): DFA acceptance == [len(word) == k and member(word)]
        for ALL words of length <= k+1 over the four letters.
  HAND  (k = 1): minimal count == 3, derived by hand in the docstring
        of hand_k1() — pins the complete-DFA/dead-state convention.
  TABLE (k = 1..16): raw and minimal state counts, checkpointed to
        l69_table_results.txt as each k lands.
  Mutation --mutate=flip-parity: the level-2 parity convention is
        flipped; XCHK must catch it.
"""

import argparse
import sys
import time


def moore_min(trans, acc):
    """Minimal-DFA state count by Moore partition refinement over an
    arbitrary alphabet.  trans = list of per-letter successor arrays;
    input must be complete and reachable; dead state counted."""
    n = len(acc)
    block = [1 if a else 0 for a in acc]
    nb = len(set(block))
    while True:
        sig2id = {}
        newblock = [0] * n
        for s in range(n):
            sig = (block[s],) + tuple(block[t[s]] for t in trans)
            b = sig2id.get(sig)
            if b is None:
                b = len(sig2id)
                sig2id[sig] = b
            newblock[s] = b
        if len(sig2id) == nb:
            return nb
        nb = len(sig2id)
        block = newblock


def build_rk_dfa(k, mutate=None):
    """Complete DFA for R_k.  Letter index = 2*t + w.  Returns
    (trans, acc); state ids: level i residue s -> (2^i - 1) + s,
    dead = 2^{k+1} - 1."""
    n = (1 << (k + 1))  # 2^{k+1} - 1 trie nodes + 1 dead
    dead = n - 1
    trans = [[dead] * n for _ in range(4)]
    acc = [False] * n
    a_lvl = [0]           # level-0 states: residue 0, (a, x) = (0, 0)
    x_lvl = [0]
    p3 = [3 ** i for i in range(k + 1)]
    for i in range(k):
        base, nbase = (1 << i) - 1, (1 << (i + 1)) - 1
        na = [0] * (1 << (i + 1))
        nx = [0] * (1 << (i + 1))
        for s in range(1 << i):
            a, x = a_lvl[s], x_lvl[s]
            for t in (0, 1):
                y = x + t * p3[a]
                p = y & 1
                if mutate == "flip-parity" and i == min(2, k - 1):
                    p ^= 1  # planted: wrong parity convention
                s2 = s + (t << i)
                trans[2 * t + p][base + s] = nbase + s2
                na[s2] = a + (y & 1)
                nx[s2] = (3 * y + 1) // 2 if y & 1 else y // 2
        a_lvl, x_lvl = na, nx
    for s in range(1 << k):
        acc[(1 << k) - 1 + s] = True
    return trans, acc


def dfa_accept(trans, acc, word):
    s = 0
    for t, w in word:
        s = trans[2 * t + w][s]
    return acc[s]


def leg_XCHK(mutate=None):
    import itertools
    from l69_core import member
    fails = []
    letters = ((0, 0), (0, 1), (1, 0), (1, 1))
    for k in range(1, 6):
        trans, acc = build_rk_dfa(k, mutate=mutate)
        for n in range(0, k + 2):
            for word in itertools.product(letters, repeat=n):
                want = (n == k) and member(word)
                if dfa_accept(trans, acc, word) != want:
                    fails.append(("acceptance", k, word))
                    if len(fails) > 3:
                        return fails
    return fails


def hand_k1():
    """Hand derivation, k = 1: R_1 = {((0,0)), ((1,1))} (v(0,1) = 0,
    v(1,1) = 1).  Minimal complete DFA: start (accepts nothing yet),
    one accept state (both accepted letters lead there; the two
    level-1 trie nodes are equivalent — accepting, all exits dead),
    one dead state.  Exactly 3 states, dead counted."""
    return 3


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mutate", choices=["flip-parity"])
    ap.add_argument("--kmax", type=int, default=16)
    args = ap.parse_args()

    if args.mutate:
        fails = leg_XCHK(mutate=args.mutate)
        print(f"mutation {args.mutate}:",
              "CAUGHT" if fails else "MISSED")
        sys.exit(0 if fails else 1)

    fails = leg_XCHK()
    print(f"leg XCHK: {'PASS' if not fails else 'FAIL'}")
    for f in fails[:4]:
        print("   witness:", f)
    if fails:
        sys.exit(1)

    out = open("l69_table_results.txt", "w")
    ok = True
    for k in range(1, args.kmax + 1):
        t0 = time.time()
        trans, acc = build_rk_dfa(k)
        raw = len(acc)
        mini = moore_min(trans, acc)
        line = (f"k={k:2d}  raw={raw:7d}  min_dfa={mini:7d}"
                f"  ({time.time()-t0:.1f}s)")
        print(line)
        out.write(line + "\n")
        out.flush()
        if k == 1 and mini != hand_k1():
            print("   HAND k=1 MISMATCH: got", mini, "want", hand_k1())
            ok = False
    out.close()
    print("leg HAND: PASS (k=1 minimal == 3, dead counted)"
          if ok else "leg HAND: FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
