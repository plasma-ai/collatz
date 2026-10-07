#!/usr/bin/env python3
"""Grader's check for the second L20 refutation review (D_k exactly regular).

Self-contained: imports nothing from the repository and nothing from the
author evidence or the reviewer leg. Exact integer arithmetic, deterministic.

Legs
----
G1. The per-class collapse checked on integers, not on class
    representatives. For every k = 1..18 the threshold N_c of each class
    mod 2^k is computed from the parity bits of the representative
    c + 2^k by the proof's rho recursion; then every n <= 2^15 and 3000
    pseudo-random n below 2^256 (a fixed linear congruential stream) are
    tested: the orbit oracle says n in D_k iff the class of n has a dip
    level and n >= N_c. M_c = max(0, ceil((N_c - c)/2^k)) is checked to
    lie in {0, 1} at every even k <= 18 (odd k reported only).
G2. The minimal complete-DFA sizes by a third minimisation primitive:
    bottom-up hash-consing (acyclic minimisation) of the depth-k trie on
    top of a tail of residual-threshold states (t, last) minimised by
    pairwise table filling. Each state's class is its signature
    (accepting, class of 0-successor, class of 1-successor); the tail's
    classes are registered first, so a trie node equivalent to a tail
    state reuses that class. The count of classes reachable from the start
    must equal 5, 7, 10, 25, 38, 75, 118, 352, 645 at k = 2..18 even.
G3. Falsifiability controls: (i) the non-strict threshold
    N = floor(rho/d) in place of floor(rho/d) + 1 must make G1 disagree
    with the oracle; (ii) dropping canonicity (accepting trailing zeros
    on the tail) must change the k = 4 count, and raising one top-bit
    class's M_c from 0 to 1 must change the k = 8 count; (iii) the k = 2 language,
    computed by hand as 0(0|1)*1 union 10(0|1)*1, must agree with the
    oracle on every word of length <= 12.

Rerun from the repository root:
    uv run --no-sync python \
      wiki/theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_2/grader_check.py
Exit 0 iff all checks pass.
"""

import sys
from itertools import product

TABLE = {2: 5, 4: 7, 6: 10, 8: 25, 10: 38, 12: 75, 14: 118, 16: 352,
         18: 645}
FAILS = []


def check(name, ok):
    print(f"  [{'ok' if ok else 'FAIL'}] {name}", flush=True)
    if not ok:
        FAILS.append(name)


def step(n):
    return (3 * n + 1) // 2 if n & 1 else n // 2


def in_dk(n, k):
    x = n
    for _ in range(k):
        x = step(x)
        if x < n:
            return True
    return False


def class_thresholds(k, strict=True):
    """N_c per class mod 2^k (None without a dip level)."""
    size = 1 << k
    out = [None] * size
    for c in range(size):
        x, a, rho, best = c + size, 0, 0, None
        for i in range(k):
            v = x & 1
            if v:
                a += 1
                rho = 3 * rho + (1 << i)
            x = step(x)
            d = (1 << (i + 1)) - 3 ** a
            if d > 0:
                n_min = rho // d + 1 if strict else rho // d
                best = n_min if best is None else min(best, n_min)
        out[c] = best
    return out


def lcg_stream(count, bits):
    state = 0x2545F4914F6CDD1D
    for _ in range(count):
        value = 0
        for _ in range(bits // 64):
            state = (state * 6364136223846793005 + 1442695040888963407) \
                % (1 << 64)
            value = (value << 64) | state
        yield value % (1 << bits) + 1


def collapse_agrees(k, thresholds, numbers):
    size = 1 << k
    for n in numbers:
        N = thresholds[n % size]
        if in_dk(n, k) != (N is not None and n >= N):
            return False
    return True


def minimal_size(k, canonical=True, bump=None):
    """Minimal complete-DFA size by tail table filling plus trie
    hash-consing; ``bump`` raises one class's M_c by 1 (control only)."""
    size = 1 << k
    N = class_thresholds(k)
    M = [None if N[c] is None else max(0, -((c - N[c]) // size))
         for c in range(size)]
    if bump is not None:
        M[bump] += 1
    # tail: residual threshold t (high part m must be >= t) and last letter
    tmax = max(m for m in M if m is not None)
    tail = [(t, last) for t in range(tmax + 1) for last in (0, 1)]
    tail.append("dead")
    index = {s: i for i, s in enumerate(tail)}

    def tail_next(s, b):
        if s == "dead":
            return "dead"
        t = s[0]
        return (max(0, -((b - t) // 2)), b)

    def tail_acc(s):
        if s == "dead":
            return False
        return s[0] == 0 and (s[1] == 1 or not canonical)

    # pairwise table filling on the tail
    n_tail = len(tail)
    dist = [[tail_acc(tail[i]) != tail_acc(tail[j]) for j in range(n_tail)]
            for i in range(n_tail)]
    changed = True
    while changed:
        changed = False
        for i in range(n_tail):
            for j in range(n_tail):
                if dist[i][j]:
                    continue
                for b in (0, 1):
                    p = index[tail_next(tail[i], b)]
                    q = index[tail_next(tail[j], b)]
                    if dist[p][q]:
                        dist[i][j] = True
                        changed = True
                        break
    rep = []
    for i in range(n_tail):
        rep.append(next(j for j in range(i + 1) if not dist[i][j]))
    cls = {}
    sig_to_cls = {}
    for i, s in enumerate(tail):
        if rep[i] != i:
            continue
        cls[i] = len(sig_to_cls)
        sig_to_cls[("tail", i)] = cls[i]
    tail_cls = [cls[rep[i]] for i in range(n_tail)]
    succ = {}
    for i, s in enumerate(tail):
        key = (tail_acc(s), tail_cls[index[tail_next(s, 0)]],
               tail_cls[index[tail_next(s, 1)]])
        sig_to_cls[key] = tail_cls[i]
        succ[tail_cls[i]] = key[1:]

    def leaf(c, b):
        # after the k-th letter b the class c is known
        if M[c] is None:
            return tail_cls[index["dead"]]
        return tail_cls[index[(M[c], b)]]

    # trie nodes (ell, x): ell letters read with value x, ell < k
    level = {}
    for x in range(1 << (k - 1)):
        ell = k - 1
        acc = (x >> (ell - 1)) == 1 and in_dk(x, k) if ell >= 1 else False
        key = (acc, leaf(x, 0), leaf(x + (1 << ell), 1))
        if key not in sig_to_cls:
            sig_to_cls[key] = len(succ)
            succ[sig_to_cls[key]] = key[1:]
        level[x] = sig_to_cls[key]
    for ell in range(k - 2, -1, -1):
        upper = level
        level = {}
        for x in range(1 << ell):
            acc = ell >= 1 and (x >> (ell - 1)) == 1 and in_dk(x, k)
            key = (acc, upper[x], upper[x + (1 << ell)])
            if key not in sig_to_cls:
                sig_to_cls[key] = len(succ)
                succ[sig_to_cls[key]] = key[1:]
            level[x] = sig_to_cls[key]
    start = level[0]
    seen, stack = {start}, [start]
    while stack:
        s = stack.pop()
        for t in succ[s]:
            if t not in seen:
                seen.add(t)
                stack.append(t)
    return len(seen)


def main():
    print("G1: per-class collapse on integers")
    numbers = list(range(1, (1 << 15) + 1)) + list(lcg_stream(3000, 256))
    for k in range(1, 19):
        N = class_thresholds(k)
        size = 1 << k
        ms = sorted({max(0, -((c - N[c]) // size))
                     for c in range(size) if N[c] is not None})
        ok = collapse_agrees(k, N, numbers)
        check(f"k={k}: oracle == (dip level and n >= N_c) on n <= 2^15 "
              f"and 3000 n < 2^256", ok)
        if k % 2 == 0:
            check(f"k={k}: distinct M_c = {ms} within {{0, 1}}",
                  set(ms) <= {0, 1})
        else:
            print(f"  [info] k={k}: distinct M_c = {ms} (odd k, not "
                  f"asserted)")

    print("G2: minimal sizes by tail table filling and trie hash-consing")
    for k in sorted(TABLE):
        got = minimal_size(k)
        check(f"k={k}: minimal size {got} == asserted {TABLE[k]}",
              got == TABLE[k])

    print("G3: falsifiability controls")
    caught = any(not collapse_agrees(k, class_thresholds(k, strict=False),
                                     range(1, (1 << 12) + 1))
                 for k in (2, 4, 6))
    check("non-strict threshold floor(rho/d) disagrees with the oracle",
          caught)
    loose = minimal_size(4, canonical=False)
    check(f"dropping canonicity changes the k=4 count ({loose} != 7)",
          loose != 7)
    k = 8
    N = class_thresholds(k)
    c = next(c for c in range(1 << (k - 1), 1 << k)
             if N[c] is not None and N[c] <= c)
    bumped = minimal_size(k, bump=c)
    check(f"raising M_c 0 -> 1 at class {c} changes the k=8 count "
          f"({bumped} != 25)", bumped != 25)

    def hand_k2(w):
        if not w or w[-1] != 1:
            return False
        return w[0] == 0 or (len(w) >= 3 and w[:2] == (1, 0))

    ok = all(hand_k2(w) == (w[-1] == 1 and in_dk(
        sum(b << i for i, b in enumerate(w)), 2))
             for L in range(1, 13) for w in product((0, 1), repeat=L))
    check("hand k=2 language 0(0|1)*1 + 10(0|1)*1 == oracle, |w| <= 12",
          ok)

    if FAILS:
        print(f"FAILED: {len(FAILS)} check(s)")
        sys.exit(1)
    print("ALL CHECKS PASS")


if __name__ == "__main__":
    main()
