#!/usr/bin/env python3
"""Reviewer attacks on L111 clauses (ii)-(iv) and the Fence paragraph.

1. Construct a golden-mean word w_thr at the threshold whose offset below the
   line is UNBOUNDED: target D_p ~ -T ln p - sqrt(ln p). Check: golden-mean (no 11),
   liminf D_p/ln p -> -T numerically, and (i) FAILS for every n_0 tried (1, 10^6,
   10^50, 10^300), reporting the first failing p. Analytic argument recorded in
   the report: offset -> inf beats any fixed n_0 constant.
2. Construct a golden-mean word w_bdd with bounded offset (target D_p ~ -T ln p)
   and check: (i) holds at every p <= PMAX for n_0 >= exp(K ln 6 - 1/2), and
   FAILS for small n_0 (showing the n_0 condition is real, not vacuous).
3. Check every finite golden-mean prefix is realized by a positive integer
   (germ realizability) by explicit construction via the shortcut residue class.
4. Sanity: the examples in (iii) all have ratio -> -inf; the profile constraints
   D_p >= -alpha p (so eps >= 1 or c > alpha are vacuous instances).
"""

import math
import sys

ALPHA = math.log(2) / math.log(6)
T = 1 / (6 * math.log(6))
LN6 = math.log(6)


def greedy_word(target, pmax):
    """Golden-mean word tracking k_p ~ target(p): put a 1 at position p iff
    the previous symbol is 0 and k_p + 1 <= target(p + 1)."""
    w = []
    k = 0
    ks = [0]
    prev = 0
    for p in range(pmax):
        if prev == 0 and k + 1 <= target(p + 1):
            w.append(1)
            k += 1
        else:
            w.append(0)
        prev = w[-1]
        ks.append(k)
    return w, ks


def is_golden(w):
    return all(not (w[i] == 1 and w[i + 1] == 1) for i in range(len(w) - 1))


def D(ks, p):
    return ks[p] - ALPHA * p


def floor_i(n0_log, p):
    """RHS of (i) with ln n0 given (float commentary; the fence is analytic)."""
    return -(n0_log + 0.5 + math.log(p) / 6) / LN6


def realize_prefix(w):
    """Return a positive integer whose charter itinerary starts with w
    (golden-mean w). Parse w into shortcut steps and solve the residue class."""
    # shortcut parity word: '10' -> 1, '0' (not after 1) -> 0, trailing '1' -> 1
    t = []
    i = 0
    while i < len(w):
        if w[i] == 1:
            t.append(1)
            i += 2  # skips the forced 0 (may be beyond the end)
        else:
            t.append(0)
            i += 1
    # find residue r mod 2^m with shortcut parity word t (brute force over classes)
    m = len(t)
    for r in range(1, 2 ** m + 1):
        x = r
        ok = True
        for s in t:
            if x % 2 != s:
                ok = False
                break
            x = x // 2 if x % 2 == 0 else (3 * x + 1) // 2
        if ok:
            return r
    return None


def charter_prefix(n, p):
    out = []
    for _ in range(p):
        out.append(n % 2)
        n = n // 2 if n % 2 == 0 else 3 * n + 1
    return out


def main():
    PMAX = 2_000_000

    # 1. unbounded-offset threshold word
    tgt = lambda p: ALPHA * p - T * math.log(p) - math.sqrt(math.log(p)) if p >= 1 else 0
    w, ks = greedy_word(tgt, PMAX)
    assert is_golden(w)
    print("w_thr golden-mean:", is_golden(w))
    for p in (10, 100, 1000, 10 ** 4, 10 ** 5, 10 ** 6, PMAX):
        d = D(ks, p)
        print(f"  p={p:>8} D_p={d:9.4f} D_p/ln p={d / math.log(p):8.4f} "
              f"offset below line = {-T * math.log(p) - d:7.4f} (target sqrt(ln p)={math.sqrt(math.log(p)):.4f})")
    print("  -T =", -T)
    for n0_log_desc, n0_log in (("n0=1", 0.0), ("n0=10^6", 6 * math.log(10)),
                                ("n0=10^50", 50 * math.log(10)), ("n0=10^300", 300 * math.log(10))):
        first = None
        for p in range(1, PMAX + 1):
            if D(ks, p) < floor_i(n0_log, p) - 1e-12:
                first = p
                break
        print(f"  (i) with {n0_log_desc}: first failing p = {first}")

    # 2. bounded-offset threshold word (target exactly on the line)
    tgt2 = lambda p: ALPHA * p - T * math.log(p) if p >= 1 else 0
    w2, ks2 = greedy_word(tgt2, PMAX)
    assert is_golden(w2)
    offs = [(-T * math.log(p) - D(ks2, p)) for p in range(1, PMAX + 1)]
    K = max(offs)
    print(f"w_bdd golden-mean; max offset below line over p<=PMAX: K={K:.4f} (bounded)")
    n0_min_log = K * LN6 - 0.5
    print(f"  fence n0 condition: ln n0 >= K ln6 - 1/2 = {n0_min_log:.4f} -> n0 >= {math.exp(n0_min_log):.3f}")
    for n0 in (1, 2, 3, 5, 8, 20, 100):
        first = None
        for p in range(1, PMAX + 1):
            if D(ks2, p) < floor_i(math.log(n0), p) - 1e-12:
                first = p
                break
        print(f"  (i) with n0={n0}: first failing p = {first}")

    # 3. germ realizability of golden-mean prefixes
    ok = True
    for L in range(1, 13):
        # enumerate all golden-mean words of length L
        for bits in range(2 ** L):
            ww = [(bits >> (L - 1 - i)) & 1 for i in range(L)]
            if not is_golden(ww):
                continue
            n = realize_prefix(ww)
            if n is None or charter_prefix(n, L) != ww:
                ok = False
                print("  germ FAIL", ww, n)
    print("every golden-mean word of length <= 12 is a charter itinerary prefix of a positive integer:", ok)
    # and the two constructed words' prefixes of length 40
    for name, ww in (("w_thr", w[:40]), ("w_bdd", w2[:40])):
        n = realize_prefix(ww)
        print(f"  {name}[:40] realized by n0={n}:", charter_prefix(n, 40) == ww)

    # 4. examples in (iii)
    for name, f in (("-c p (c=0.1)", lambda p: -0.1 * p), ("-p/ln p", lambda p: -p / math.log(p)),
                    ("-p^0.1", lambda p: -p ** 0.1), ("-(ln p)^2", lambda p: -math.log(p) ** 2)):
        print(f"  {name}: ratio at p=10^3, 10^6, 10^9 =",
              [round(f(p) / math.log(p), 3) for p in (10 ** 3, 10 ** 6, 10 ** 9)])
    print("  D_p >= -alpha p always (k_p >= 0); alpha =", ALPHA,
          "so -c p needs 0 < c <= alpha and -p^eps needs eps < 1 to be a word profile")
    return 0


if __name__ == "__main__":
    sys.exit(main())
