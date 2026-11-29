#!/usr/bin/env python3
"""Exhaustive counterexample search for L13487 at small depths.

1. A height cap. If the hypotheses hold at (d, word, rho, Delta, B), then
   with beta = beta_0 and the window J,
     (I)   B < d log2(3) beta - g (2 beta + 1) - Delta - ht(beta) - 1/50,
     (III) B < d log2(3) b - g (J + 2b + 1) - Delta - ht(b) - 1/50,
           b = floor((M - J - 5)/2)  (window J admissible),
     (II)  B >= 3 + beta d log2(3) + (beta/2) log2 beta + (beta + 1) Delta - g p,
   with p = J + floor((M - J)/2). Eliminating B between (I) and (II) gives
     g (p - 2 beta - 1) > 4 + 1/50 + beta log2 beta + (2 beta + 3) Delta.
   With 1 + f <= g <= 2 + f (f = d log2 3 - a - 2, rho in [0, 1]) and
   Delta >= 0 every pair (beta, J) that can occur satisfies
     (2 + f)(p - 2 beta - 1) > 4 + beta log2 beta,
   and then B <= floor of min((I), (III)) with g = 1 + f and Delta = 0.
   The cap is the maximum over all such pairs; it bounds B for every
   word, slope and spread at once. When M < 7 window 0 is never
   admissible and no B is possible.

2. A tree search over all plateau words at once. The integers whose
   T-orbit begins with the first k blocks of a word form one residue
   class r mod 2^(L_k), L_k = sum of (a + b_i); a node keeps r and
   x = T^(L_k)(r), and a child for the letter b is the unique lift
   r + t 2^(L_k) whose value x + t 3^(dk) has the parities 1^d 0^(G+b).
   A node with r >= 2^cap is dropped, since every integer of its class
   is at least r. A node that survives M blocks is an integer below
   2^cap that follows a whole plateau word; none can exist unless the
   claim is false or the height is outside the hypotheses.

3. Validation of the tree search against brute force: for d = 9 (and
   10), every y < 2^25 (2^27) with y = -1 mod 2^d is simulated directly,
   and the least follower of each two-block word found that way is
   compared with the tree search stopped after two blocks, with pruning
   active. At d = 9 the unpruned search over a whole plateau returns all
   256 words, and each least follower is simulated through its word.

Run with depths as arguments: "d" searches completely below the cap,
"d:h" only below 2^h (partial); "caps" prints the caps for d = 9..16.
"""

import sys
from fractions import Fraction as Fr
from math import floor

from exact import LOG2_3, add, const, mlogm_half, scale, self_test, sub


def a_of(d: int) -> int:
    """Return floor(d log2 3) - 2, exactly."""
    return (3**d).bit_length() - 1 - 2


def height_cap(d: int) -> int | None:
    """Return an integer bound on every B at which the hypotheses can hold."""
    big_m = 1 << (d - 6)
    if big_m < 7:
        return None
    a = a_of(d)
    lam = scale(d, LOG2_3)
    frac = sub(lam, const(a + 2))
    g_max = add(frac, const(2))
    g_min = add(frac, const(1))

    def bound(j: int, m: int):
        """Return an upper end of d log2(3) m - g_min (j + 2m + 1) - ht(m) - 1/50 at Delta = 0."""
        val = sub(scale(m, lam), scale(j + 2 * m + 1, g_min))
        return sub(val, add(const(1 + Fr(1, 50)), mlogm_half(m)))[1]

    top_beta = (big_m - 5) // 2
    ub_beta = {beta: bound(0, beta) for beta in range(1, top_beta + 1)}
    best = None
    for big_j in range(0, big_m - 6):
        low = (big_m - big_j - 5) // 2
        if low < 1:
            break
        ub_j = bound(big_j, low)
        if ub_j < 9:
            continue
        p = big_j + (big_m - big_j) // 2
        for beta in range(1, top_beta + 1):
            if p - 2 * beta - 1 <= 0:
                break
            need = add(const(4), scale(2, mlogm_half(beta)))
            if scale(p - 2 * beta - 1, g_max)[1] <= need[0]:
                continue  # (I) and (II) cannot both hold
            cap = floor(min(ub_beta[beta], ub_j))
            if best is None or cap > best:
                best = cap
    return best


def block_residues(d: int) -> list[int]:
    """Return X_b, the residue mod 2^(a+b) with T-parities 1^d 0^(G+b), b = 0, 1."""
    a = a_of(d)
    big_g = a - d
    out = []
    for b in (0, 1):
        mod = 1 << (big_g + b)
        k = pow(3, -d, mod)
        x = (k << d) - 1
        # check by direct simulation
        v = x
        for step in range(a + b):
            if (v % 2 == 1) != (step < d):
                raise AssertionError("block residue has the wrong parities")
            v = (3 * v + 1) // 2 if v % 2 else v // 2
        out.append(x)
    return out


def tree_search(d: int, cap: int, blocks: int | None = None) -> tuple[list, int, list]:
    """Return (followers below 2^cap, node count, nodes per level) over all words."""
    a = a_of(d)
    big_m = 1 << (d - 6) if blocks is None else blocks
    c = 3**d - 2**d
    xs = block_residues(d)
    full = 1 << (a + 1)
    inv = [pow(3, -d * k, full) for k in range(big_m)]
    pow3 = [3 ** (d * k) for k in range(big_m)]
    limit = 1 << cap
    stack = [(0, 0, 0, 0, ())]
    found, nodes = [], 0
    per_level = [0] * (big_m + 1)
    while stack:
        k, r, length, x, word = stack.pop()
        nodes += 1
        per_level[k] += 1
        if k == big_m:
            found.append((r, word))
            continue
        for b in (0, 1):
            w = a + b
            mod = 1 << w
            t = ((xs[b] - x) * inv[k]) % mod
            r2 = r + (t << length)
            if r2 >= limit:
                continue
            x2 = x + t * pow3[k]
            num = 3**d * x2 + c
            if num % mod:
                raise AssertionError("block identity (R) failed")
            stack.append((k + 1, r2, length + w, num >> w, word + (b,)))
    return found, nodes, per_level


def words_followed(y: int, d: int, blocks: int) -> set:
    """Return every word of the given length whose parity word begins y's T-orbit."""
    big_g = a_of(d) - d
    prefix = []
    v = y
    for i in range(blocks):
        for _ in range(d):
            if v % 2 == 0:
                return set()
            v = (3 * v + 1) // 2
        zeros = 0
        while v % 2 == 0:
            v //= 2
            zeros += 1
        if i < blocks - 1:
            # the next block begins with an odd step, so the gap is exact
            if zeros not in (big_g, big_g + 1):
                return set()
            prefix.append(zeros - big_g)
        else:
            # the word ends here: the orbit only needs G + b zeros
            if zeros < big_g:
                return set()
            out = {tuple(prefix + [0])}
            if zeros >= big_g + 1:
                out.add(tuple(prefix + [1]))
            return out
    return set()


def validate() -> bool:
    """Check the tree search against direct simulation."""
    ok = True
    # two blocks, every y below the cap, with pruning active
    for d, cap in ((9, 25), (10, 27)):
        least = {}
        for y in range((1 << d) - 1, 1 << cap, 1 << d):
            for w in words_followed(y, d, 2):
                least[w] = min(least.get(w, y), y)
        found, _, _ = tree_search(d, cap, blocks=2)
        same = {(y, w) for w, y in least.items()} == set(found)
        ok &= same and len(found) > 0
        print(
            f"  validation d={d}, two blocks, y < 2^{cap}: {len(found)} words have a"
            f" follower below the cap; tree search = direct simulation: {same}"
        )
    # a whole plateau at d = 9 without pruning: all 256 words, each least
    # residue simulated through its whole parity word
    d = 9
    found, _, _ = tree_search(d, 400)
    good = len(found) == 256
    for r, w in found:
        good &= w in words_followed(r, d, len(w))
        good &= r % (1 << d) == (1 << d) - 1
    ok &= good
    print(f"  validation d=9, whole plateau, no pruning: {len(found)} words, every least follower simulated: {good}")
    return ok


def main() -> int:
    """Run the caps and the searches."""
    self_test()
    if sys.argv[1:2] == ["caps"]:
        for d in range(9, 17):
            print(f"  d={d}: height cap {height_cap(d)}")
        return 0
    ok = validate()
    for d in (7, 8):
        print(f"  d={d}: M = {1 << (d - 6)} < 7, window 0 is never admissible; no height is possible")
        ok &= height_cap(d) is None
    # an argument d searches below 2^(cap + 1) with the full height cap; an
    # argument d:h searches only below 2^h (partial coverage)
    depths = sys.argv[1:] or ["9", "10", "11", "12", "13"]
    for arg in depths:
        d, _, partial = arg.partition(":")
        d = int(d)
        cap = height_cap(d)
        if cap is None or cap < 9:
            print(f"  d={d}: no pair (beta_0, J) satisfies the necessary conditions; the hypotheses hold at no height")
            continue
        bits = int(partial) if partial else cap + 1
        found, nodes, per_level = tree_search(d, bits)
        widest = max(per_level)
        scope = "complete" if bits > cap else f"PARTIAL, cap is {cap}"
        print(
            f"  d={d}: height cap {cap} (any word, rho, Delta); tree search below 2^{bits} ({scope}):"
            f" {nodes} nodes, widest level {widest} nodes at {per_level.index(widest)} blocks,"
            f" last nonempty level {max(k for k, n in enumerate(per_level) if n)} of {1 << (d - 6)};"
            f" integers following a whole plateau word: {len(found)}"
        )
        ok &= not found
    print("NO COUNTEREXAMPLE" if ok else "CHECK FAILED OR CANDIDATE FOUND")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
