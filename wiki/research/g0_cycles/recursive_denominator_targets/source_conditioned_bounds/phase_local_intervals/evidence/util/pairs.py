"""Exact pruned all-pairs audit and paid-pair orbit repair.

The pruning bound is mathematical, not a floating search threshold. At binary
common future/past lengths f,p, the stripped divisor is <=2*4^(f+p).
Their concatenation repeats, so f+p is at most the longest repeated factor R.
Pairs of distance >=192*D*2*4^R consequently have U/(r_12*D)>=16.
"""

import bisect
import heapq
import math
import sys
from fractions import Fraction

from phases import phases, require, scan
from audit import strip23

sys.set_int_max_str_digits(0)


def longest_repeat(w):
    s = "".join(map(str, w)) * 2
    n = 1
    while True:
        keys = sorted((s[i:i+n], i) for i in range(len(w)))
        if all(a[0] != b[0] for a, b in zip(keys, keys[1:])):
            break
        n *= 2
        require(n <= 2 * len(w), "nonprimitive repeated word")
    best = 0
    for (a, _), (b, _) in zip(keys, keys[1:]):
        j = 0
        while j < n and a[j] == b[j]:
            j += 1
        best = max(best, j)
    return best


def audit_pairs(w, modulus=12):
    d, ns = phases(w)
    require(d > 0 and len(set(ns)) == len(w), "source not positive primitive")
    g = math.gcd(d, ns[0])
    require(all(n % g == 0 and (n // g) % 2 for n in ns), "native phase failure")
    r = longest_repeat(w)
    mask2 = (1 << (2*r + 2)) - 1
    power3 = 3**(r+1)
    low2 = [n & mask2 for n in ns]
    low3 = [n % power3 for n in ns]
    ids = sorted(range(len(w)), key=ns.__getitem__)
    threshold = 16 * modulus * d * (1 << (2*r+1))
    inverse = pow(d, -1, modulus)
    best = None
    best_size = None
    small = []
    checked = 0
    left = 0
    for jj, j in enumerate(ids):
        while left < jj and ns[j] - ns[ids[left]] >= threshold:
            left += 1
        for ii in range(left, jj):
            i = ids[ii]
            z2 = (low2[j] - low2[i]) & mask2
            require(z2 != 0, "future valuation exceeds proved factor bound")
            alpha = (z2 & -z2).bit_length() - 1
            z3 = (low3[j] - low3[i]) % power3
            require(z3 != 0, "past valuation exceeds proved factor bound")
            beta = 0
            while z3 % 3 == 0:
                z3 //= 3
                beta += 1
            u, rem = divmod((ns[j] - ns[i]) >> alpha, 3**beta)
            require(rem == 0 and u % 2 == 1 and u % 3, "unpaid complete quotient")
            residue = u * inverse % modulus or modulus
            if best is None or u * best[4] < best[0] * residue:
                best = (u, i, j, (alpha, beta), residue)
            if best_size is None or u < best_size[0]:
                best_size = (u, i, j, (alpha, beta))
            if len(small) < 256:
                heapq.heappush(small, (-u, i, j, alpha, beta))
            elif u < -small[0][0]:
                heapq.heapreplace(small, (-u, i, j, alpha, beta))
            checked += 1
    require(best[0] < 16 * d * best[4], "pruning does not certify the exact minimum")
    require(best_size[0] < 16 * modulus * d, "size minimum not covered by pruning")
    direct = scan(w, modulus)
    i, j, length, b, residue = direct["residue_witness"]
    tree_u = (ns[j] - ns[i]) >> (b+1)
    require(tree_u * best[4] == best[0] * residue, "independent minima disagree")
    require(best[0] >= d * best[4], "not an evader")
    require(strip23(ns[best[2]]-ns[best[1]]) == best[0], "minimum replay failed")
    seeds = sorted((-u, i, j, alpha, beta) for u, i, j, alpha, beta in small)
    return d, ns, g, {"R": r, "all_pairs": len(w)*(len(w)-1)//2,
                      "checked_pairs": checked, "omitted_ratio_floor": 16,
                      "minimum": best, "minimum_size": best_size,
                      "tree_summary": direct}, seeds


def near_prefix(w, d, g, seed):
    u, i, j, alpha, beta = seed
    require(u % g == 0, "seed lost whole gcd")
    c, y = d // g, u // g
    if y <= c:
        return None
    values, word, excess = [y], [], [0]
    ordered = [(y, 0)]
    source_e = sum(w) - len(w)
    for h in range(1, 257):
        z = 3*y + c
        e = (z & -z).bit_length()-1
        require(e >= 1, "nonodd orbit seed")
        y = z >> e
        word.append(e)
        excess.append(excess[-1] + e - 1)
        if y <= c or y > 1000000*c:
            return None
        pos = bisect.bisect_left(ordered, (y, -1))
        # More than the nearest neighbour is allowed; the target must have D_t>0.
        lo = bisect.bisect_right(ordered, (y-2*c, len(values)))
        hi = bisect.bisect_left(ordered, (y+2*c, -1))
        for old, start in ordered[lo:hi]:
            target = word[start:]
            kt, at = len(target), sum(target)
            et = at - kt
            dt, nt = phases(target)
            if not (0 < et < source_e and dt > 0 and kt >= 2):
                continue
            error = y-old
            require(error % 2 == 0 and abs(error) < 2*c, "invalid near return")
            require(dt*old == c*nt[0] - (error << at), "whole prefix seam failed")
            require(min(values[start:]+[y]) > c, "unit boundary entered")
            return {"seed_pair": [i,j], "seed_divisions": [alpha,beta],
                    "seed_U": u, "seed_Y": u//g, "path_word": word[:],
                    "prefix_start": start, "target_word": target,
                    "K": kt, "A": at, "E": et,
                    "b": sum(e>1 for e in target), "target_D": dt,
                    "target_N": nt[0], "return_start": old, "return_end": y,
                    "error": error, "minimum": min(values[start:]+[y]),
                    "source_E": source_e,
                    "error_over_c": str(Fraction(error,c)),
                    "minimum_over_c": str(Fraction(min(values[start:]+[y]),c))}
        values.append(y)
        ordered.insert(pos, (y,h))
    return None
