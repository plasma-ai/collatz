"""Diff the attack's window_automata.json against an independently computed
EXACT per-height window relation.

Two independent objects are built here:

  R_k(realized)  the window transitions actually realized by integer orbits
                 (sampled seeds; a subset of any sound over-approximation)

  E_k(ell_0)     the EXACT window relation, unsampled: for each height ell and
                 each window u in W_k, the set of x with top-k window u at
                 height ell is exactly the interval R^{-(ell-k)}(u) intersected
                 with [n_ell, n_{ell+1}); the offset is 1 iff x >= 2 n_{ell-1}
                 (verified criterion V4).  Union over ell in [ell_0, ell_max].

E_k needs no freed carry and no sampling, so E_k subset (attack NFA) is the
soundness test with no slack, and (attack NFA) \\ E_k is the ghost surplus.
"""

import json
import os
import sys

# my own re-run's copy, verified byte-identical (sha256 f9fc20d9...) to the
# attack's and to the digest the report pins
ATTACK_JSON = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "..", "output", "window_automata.json")


def digits(n):
    out = []
    while n > 0:
        a = (2 * n) % 3
        out.append(a)
        n = (2 * n - a) // 3
    return out


def word(n):
    return "".join(str(d) for d in digits(n))


class Boundaries:
    """n_1 = 1, n_{k+1} = ceil(3 n_k / 2); grows on demand."""

    def __init__(self):
        self.b = [1]

    def upto(self, n):
        while self.b[-1] <= n:
            self.b.append(-((-3 * self.b[-1]) // 2))
        return self.b

    def n(self, k):                                  # n_k, 1-indexed
        while len(self.b) < k:
            self.b.append(-((-3 * self.b[-1]) // 2))
        return self.b[k - 1]

    def ell(self, n):
        self.upto(n)
        lo, hi = 0, len(self.b) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if self.b[mid] <= n:
                lo = mid
            else:
                hi = mid - 1
        return lo + 1


B = Boundaries()


def Wk(k):
    """Canonical words of length exactly k, with their integers."""
    return [(u, word(u)) for u in range(B.n(k), B.n(k + 1))]


def preimage(u, j):
    """R^{-j}({u}) = [lo, hi] : the x with R^j(x) = u.  R(m) = floor(2m/3)."""
    lo, hi = u, u
    for _ in range(j):
        lo = -((-3 * lo) // 2)                       # ceil(3*lo/2)
        hi = -((-3 * (hi + 1)) // 2) - 1             # ceil(3*(hi+1)/2) - 1
    return lo, hi


def topk(m, k):
    r = m
    for _ in range(B.ell(m) - k):
        r = (2 * r) // 3
    return word(r)


def exact_relation(k, ell_lo, ell_hi):
    """EXACT window relation at scale k, unioned over heights ell in range."""
    edges = set()
    per_height = {}
    for ell in range(ell_lo, ell_hi + 1):
        lo_c, hi_c = B.n(ell), B.n(ell + 1) - 1      # the height-ell class
        thresh = 2 * B.n(ell - 1)                    # offset 1 iff x >= thresh
        here = set()
        for u, w in Wk(k):
            plo, phi = preimage(u, ell - k)
            lo, hi = max(plo, lo_c), min(phi, hi_c)
            if lo > hi:
                continue
            for d in (1, 2):
                if d == 1:
                    xlo, xhi = max(lo, thresh), hi
                else:
                    xlo, xhi = lo, min(hi, thresh - 1)
                if xlo > xhi:
                    continue
                xlo += xlo % 2                        # even sources only
                xhi -= xhi % 2
                if xlo > xhi:
                    continue
                # EXACT output-window enumeration.  Over this sub-range the
                # output height ell-d is constant, so the output window is
                # <R^(ell-d-k)(x/2)>; R is monotone nondecreasing, so the
                # attained remainders are exactly the contiguous integer range
                # between its values at the two endpoints.
                j = (ell - d) - k
                rlo, rhi = xlo // 2, xhi // 2
                for _ in range(j):
                    rlo, rhi = (2 * rlo) // 3, (2 * rhi) // 3
                for u2 in range(rlo, rhi + 1):
                    here.add((w, d, word(u2)))
        per_height[ell] = here
        edges |= here
    return edges, per_height


def main():
    with open(ATTACK_JSON) as fh:
        art = json.load(fh)
    print(f"# artifact top-level keys: {sorted(art)[:12]}")
    ell_hi = int(sys.argv[1]) if len(sys.argv) > 1 else 400

    for k in range(3, 9):
        node = art.get(str(k)) or art.get(k)
        if node is None:
            print(f"K={k} ARTIFACT_NODE_MISSING")
            continue
        keys = sorted(node) if isinstance(node, dict) else type(node).__name__
        # locate the edge list under whatever key the artifact uses
        raw = None
        if isinstance(node, dict):
            for cand in ("nfa_edges", "edges", "nfa", "transitions"):
                if cand in node:
                    raw = node[cand]
                    break
        att = set()
        if isinstance(raw, list):
            for e in raw:
                if isinstance(e, dict):
                    src = e.get("from") or e.get("src") or e.get("source")
                    dst = e.get("to") or e.get("dst") or e.get("target")
                    lab = e.get("label") if e.get("label") is not None else e.get("delta")
                    att.add((str(src), int(lab), str(dst)))
                elif isinstance(e, (list, tuple)) and len(e) == 3:
                    att.add((str(e[0]), int(e[1]), str(e[2])))
        elif isinstance(raw, dict):
            for src, sub in raw.items():
                for lab, dsts in sub.items():
                    for dst in (dsts if isinstance(dsts, list) else [dsts]):
                        att.add((str(src), int(lab), str(dst)))

        ex, per = exact_relation(k, max(k + 2, 10), ell_hi)
        missing = ex - att                            # exact edge the NFA lacks
        ghost = att - ex                              # NFA edge no height realizes
        print(
            f"K={k} artifact_keys={keys} attack_edges={len(att)} "
            f"exact_edges={len(ex)} exact_not_in_attack={len(missing)} "
            f"attack_not_exact={len(ghost)} SOUND={'YES' if not missing else 'NO'}"
        )
        if missing:
            print(f"   SOUNDNESS_VIOLATIONS k={k}: {sorted(missing)[:8]}")
        if k <= 5:
            print(f"   exact k={k}: {sorted(ex)}")
            print(f"   ghost k={k}: {sorted(ghost)}")

        # does the exact relation stabilise in height?
        heights = sorted(per)
        tails = {}
        for h in heights:
            tails[h] = frozenset(per[h])
        distinct = sorted({tails[h] for h in heights}, key=lambda s: len(s))
        first_stable = None
        acc = set()
        for h in heights:
            acc |= per[h]
            if acc == ex and first_stable is None:
                first_stable = h
        print(f"   k={k} heights={heights[0]}..{heights[-1]} "
              f"distinct_per_height_relations={len(distinct)} "
              f"union_complete_by_height={first_stable}")

        # forbidden factors of the EXACT relation, by search over words
        forb = []
        for length in range(2, 6):
            for code in range(2 ** length):
                w = "".join("12"[(code >> i) & 1] for i in range(length))
                if any(w in f for f in forb):
                    continue
                # is w a path label in the exact relation?
                cur = {s for e in ex for s in (e[0], e[2])}
                for ch in w:
                    cur = {e[2] for e in ex if e[0] in cur and e[1] == int(ch)}
                    if not cur:
                        break
                if not cur:
                    forb.append(w)
        print(f"   k={k} EXACT_minimal_forbidden_factors(len<=5)={forb}")


if __name__ == "__main__":
    main()
