#!/usr/bin/env python3
"""Reviewer leg for L585 clause 2d (Theorem R and its pinned finite facts).

Independent of the author's evidence/util/feasibility_check.py: no bottom-up
max(1, sum/gamma) recursion is trusted.  Antichain maxima come from subset
enumeration, explicit antichain enumeration, or a primal-dual certificate
(an antichain and a supermeasure whose values coincide), each checked by
direct inequality tests in exact Fraction arithmetic.

Checks (each raises on failure; the failing input is named in each block):
  A  levels witness: ancestor-closed, level counts 1,1,2,3,5,6 all <=
     (3/2)^j, and the maximum antichain mass over all 2^18 subsets is
     exactly 316/243.
  B  congruence proxy (Theta(j) = ceil(6637 j / 10000), depth 14), built
     directly from the residue predicate: counts 2^(j-Theta(j)); a 46-node
     antichain of mass 5344744/4782969 found by top-down enumeration of
     cut choices; and a dual supermeasure of the same root value, so the
     mass is also the maximum.
  C  infinite caterpillar at gamma = 15/8: an exact dual supermeasure with
     root value 1 (content-feasible for every lambda); indicator condition
     prod_{i<j} K_i = 2^(j-1) <= (15/8)^j holds at j = 10, fails at j = 11
     and for every larger j.
  D  Theorem R falsification search on random small trees: necessity
     (random contents satisfying sub-duplication; every antichain of every
     family meeting the floor, ancestor-closed or not, has mass <= 1) and
     sufficiency (brute-force S(u) as a sup over enumerated antichains; the
     content (lambda/gamma)^|u| S(u) meets sub-duplication and the floor
     exactly for three lambdas whenever all antichain masses are <= 1).

Rerun from the repository root:
  .venv/bin/python <this folder>/leg_antichains.py
Prints LEG ANTICHAINS PASSED and exits 0, or raises.
"""

from __future__ import annotations

import itertools
import random
from fractions import Fraction


def fail_unless(condition: bool, label: str) -> None:
    if not condition:
        raise RuntimeError(label)


def is_ancestor(a: tuple, b: tuple) -> bool:
    return len(a) < len(b) and b[: len(a)] == a


def is_antichain(nodes) -> bool:
    nodes = list(nodes)
    for a, b in itertools.combinations(nodes, 2):
        if a == b or is_ancestor(a, b) or is_ancestor(b, a):
            return False
    return True


def mass(nodes, gamma: Fraction) -> Fraction:
    return sum((gamma ** (-len(u)) for u in nodes), Fraction(0))


def ancestor_closed(family: set) -> bool:
    return all(u[:k] in family for u in family for k in range(len(u)))


def p_children(family: set, u: tuple) -> list:
    return [u + (b,) for b in (0, 1) if u + (b,) in family]


def all_antichains(family: set, root: tuple) -> list:
    """Every antichain of `family` whose members lie at or below `root`
    (including the empty one), by explicit enumeration of choices: either
    take `root` (if in the family) or combine antichains of the two child
    subtrees.  Non-ancestor-closed families are handled because the
    descent walks the full binary tree down to the family's maximum depth."""
    depth = max((len(u) for u in family), default=0)

    def rec(u: tuple) -> list:
        if len(u) > depth:
            return [()]
        below = [()]
        left = rec(u + (0,))
        right = rec(u + (1,))
        below = [a + b for a in left for b in right]
        if u in family:
            below.append((u,))
        return below

    return rec(root)


# ---------------------------------------------------------------- A
def levels_witness() -> set:
    # The family exhibited by the author's evidence for the statement's
    # "level counts 1,1,2,3,5,6"; rebuilt here from its description.
    r = ()
    a = (0,)
    b0, b1 = a + (0,), a + (1,)
    c0, c1, c2 = b0 + (0,), b0 + (1,), b1 + (0,)
    d = [c0 + (0,), c0 + (1,), c1 + (0,), c1 + (1,), c2 + (0,)]
    e = [d[0] + (0,), d[0] + (1,)] + [x + (0,) for x in d[1:]]
    return {r, a, b0, b1, c0, c1, c2, *d, *e}


def check_levels_witness() -> None:
    # Fails if: a count exceeds (3/2)^j, the family is not ancestor-closed,
    # or the true maximum antichain mass differs from 316/243.
    fam = levels_witness()
    gamma = Fraction(3, 2)
    fail_unless(ancestor_closed(fam), "A: witness ancestor-closed")
    counts = [sum(1 for u in fam if len(u) == j) for j in range(6)]
    fail_unless(counts == [1, 1, 2, 3, 5, 6], f"A: counts {counts}")
    fail_unless(all(Fraction(n) <= gamma ** j for j, n in enumerate(counts)),
                "A: counts within (3/2)^j")
    nodes = sorted(fam)
    best = Fraction(0)
    best_sets = []
    for bits in range(1, 1 << len(nodes)):
        chosen = [nodes[i] for i in range(len(nodes)) if bits >> i & 1]
        if not is_antichain(chosen):
            continue
        m = mass(chosen, gamma)
        if m > best:
            best, best_sets = m, [chosen]
        elif m == best:
            best_sets.append(chosen)
    fail_unless(best == Fraction(316, 243), f"A: max antichain mass {best}")
    print(f"A  levels witness: counts {counts}, all <= (3/2)^j; "
          f"max antichain mass over all 2^{len(nodes)} subsets = {best} "
          f"> 1; maximizers {len(best_sets)}, e.g. depths "
          f"{sorted(len(u) for u in best_sets[0])}")


# ---------------------------------------------------------------- B
def theta(j: int) -> int:
    return -((-6637 * j) // 10000)


def congruence_proxy(depth: int) -> set:
    """Words of length j (bit i = coefficient of 2^i) whose residue r
    satisfies r == -1 (mod 2^Theta(j)); built from the residues directly."""
    fam = set()
    for j in range(depth + 1):
        t = min(theta(j), j)
        for k in range(1 << (j - t)):
            r = ((1 << t) - 1) + (k << t)
            fam.add(tuple((r >> i) & 1 for i in range(j)))
    return fam


def best_cut(family: set, gamma: Fraction) -> tuple:
    """Top-down: a node either joins the antichain or is replaced by the
    best cuts of its family children; returns (mass, antichain) of the
    better choice, with ties broken toward taking the node.  Values are
    compared as absolute masses gamma^-|v| (not normalized)."""
    memo: dict = {}

    def rec(u: tuple):
        if u in memo:
            return memo[u]
        take = (gamma ** (-len(u)), [u])
        kids = p_children(family, u)
        if kids:
            parts = [rec(v) for v in kids]
            descend = (sum((p[0] for p in parts), Fraction(0)),
                       [x for p in parts for x in p[1]])
            result = descend if descend[0] > take[0] else take
        else:
            result = take
        memo[u] = result
        return result

    return rec(())


def check_proxy() -> None:
    # Fails if: counts differ from 2^(j-Theta(j)), the antichain is not an
    # antichain of the family, its size is not 46, its mass is not
    # 5344744/4782969, or no dual supermeasure matches its mass.
    gamma = Fraction(3, 2)
    fam = congruence_proxy(14)
    fail_unless(ancestor_closed(fam), "B: proxy ancestor-closed")
    counts = [sum(1 for u in fam if len(u) == j) for j in range(15)]
    fail_unless(counts == [2 ** (j - theta(j)) for j in range(15)],
                f"B: counts {counts}")
    value, chain = best_cut(fam, gamma)
    fail_unless(set(chain) <= fam, "B: antichain inside the family")
    fail_unless(is_antichain(chain), "B: antichain property")
    fail_unless(len(chain) == 46, f"B: size {len(chain)}")
    fail_unless(mass(chain, gamma) == value == Fraction(5344744, 4782969),
                f"B: mass {mass(chain, gamma)}")
    # Dual: m(u) = largest antichain mass at or below u; verify directly
    # that m >= gamma^-|u| on the family and sum_{children} m <= m(u).
    dual = {u: best_cut_sub(fam, gamma, u) for u in fam}
    for u in fam:
        fail_unless(dual[u] >= gamma ** (-len(u)), "B: dual floor")
        fail_unless(sum((dual[v] for v in p_children(fam, u)), Fraction(0))
                    <= dual[u], "B: dual supermeasure")
    fail_unless(dual[()] == value, "B: dual value equals primal value")
    print(f"B  proxy depth 14: counts {counts}; 46-node antichain, depths "
          f"{sorted(len(u) for u in chain)}, mass {value} = "
          f"{float(value):.6f}; dual supermeasure certifies it is maximal")


def best_cut_sub(family: set, gamma: Fraction, root: tuple) -> Fraction:
    sub = {u for u in family if u[: len(root)] == root}
    shifted = {u[len(root):] for u in sub}
    return best_cut(shifted, gamma)[0] * gamma ** (-len(root))


# ---------------------------------------------------------------- C
def check_caterpillar() -> None:
    # Infinite caterpillar: root -> spine_1 -> spine_2 -> ...; each spine_k
    # (k >= 1) also has a leaf child at depth k+1.  Dual supermeasure
    # m(root) = 1, m(spine_k) = (8/7) g^-k, m(leaf at depth d) = g^-d.
    # Fails if any of the finitely many exact identities below is false;
    # the per-k identities reduce to the k-free ones checked here because
    # every term carries the common factor g^-k.
    g = Fraction(15, 8)
    s = Fraction(8, 7)
    fail_unless(g ** -1 * s <= 1, "C: root inequality g^-1 * 8/7 <= 1")
    fail_unless(g ** -1 * (s + 1) == s, "C: spine identity (8/7 + 1)/g = 8/7")
    fail_unless(s >= 1, "C: spine floor")
    # Indicator condition: K_0 = 1, K_i = 2 (i >= 1), so the product over
    # i < j is 2^(j-1).  2^(j-1) > (15/8)^j  <=>  16^j > 2 * 15^j.
    fail_unless(16 ** 10 <= 2 * 15 ** 10, "C: indicator holds at j = 10")
    fail_unless(16 ** 11 > 2 * 15 ** 11, "C: indicator fails at j = 11")
    # monotone: the ratio 16^j / (2 * 15^j) increases with j
    fail_unless(Fraction(16, 15) > 1, "C: monotone ratio")
    # Finite truncations agree: depth-14 caterpillar maximum antichain mass
    fam = {(), (0,)}
    spine = (0,)
    for _ in range(1, 14):
        fam.add(spine + (1,))
        spine = spine + (0,)
        fam.add(spine)
    value, _ = best_cut(fam, g)
    fail_unless(value == 1, f"C: truncated max mass {value}")
    print("C  infinite caterpillar at gamma = 15/8: dual supermeasure with "
          "root value 1 (all antichain masses <= 1, feasible for every "
          "lambda); indicator product 2^(j-1) <= (15/8)^j at j = 10, "
          "> at j = 11 and beyond; depth-14 truncation max mass 1")


# ---------------------------------------------------------------- D
def full_tree(depth: int) -> list:
    out = [()]
    level = [()]
    for _ in range(depth):
        level = [u + (b,) for u in level for b in (0, 1)]
        out.extend(level)
    return out


def check_theorem_r(trials: int, seed: int) -> None:
    rng = random.Random(seed)
    gammas = [Fraction(5, 4), Fraction(3, 2), Fraction(15, 8), Fraction(2)]
    lams = [Fraction(1, 2), Fraction(6, 5), Fraction(19, 10)]
    nec_checked = suf_checked = infeasible = 0
    for _ in range(trials):
        depth = rng.choice([2, 3, 4])
        tree = full_tree(depth)
        gamma = rng.choice(gammas)
        lam = rng.choice(lams)
        # --- necessity: random content with sub-duplication at lambda.
        # Fails if some family meeting the floor has an antichain mass > 1.
        c = {(): Fraction(1)}
        for u in tree:
            if len(u) == depth:
                continue
            budget = lam * c[u] * Fraction(rng.randint(0, 10), 10)
            split = Fraction(rng.randint(0, 10), 10)
            c[u + (0,)] = budget * split
            c[u + (1,)] = budget * (1 - split)
        meets = {u for u in tree if c[u] >= (lam / gamma) ** len(u)}
        closed = {u for u in meets if all(u[:k] in meets for k in range(len(u)))}
        for fam in (meets, closed):
            if not fam:
                continue
            worst = max(mass(a, gamma) for a in all_antichains(fam, ()))
            fail_unless(worst <= 1, f"D: necessity violated {worst}")
            nec_checked += 1
        # --- sufficiency: random ancestor-closed family.
        keep = {()}
        for u in tree[1:]:
            if u[:-1] in keep and rng.random() < 0.7:
                keep.add(u)
        sup = {u: max(mass(a, gamma) for a in all_antichains(keep, u))
               * gamma ** len(u) for u in keep}
        if sup[()] > 1:
            infeasible += 1
            continue
        for lam2 in lams:
            q = lam2 / gamma
            cont = {u: q ** len(u) * sup[u] for u in keep}
            for u in tree:
                kids = sum((cont.get(u + (b,), Fraction(0)) for b in (0, 1)),
                           Fraction(0))
                fail_unless(kids <= lam2 * cont.get(u, Fraction(0)),
                            "D: constructed content sub-duplication")
            for u in keep:
                fail_unless(cont[u] >= cont[()] * q ** len(u),
                            "D: constructed content floor")
            fail_unless(cont[()] == 1, "D: root content 1")
        suf_checked += 1
    fail_unless(nec_checked > 0 and suf_checked > 0 and infeasible > 0,
                "D: both directions exercised")
    print(f"D  Theorem R falsification search ({trials} trials): necessity on "
          f"{nec_checked} families, sufficiency on {suf_checked} feasible "
          f"families x 3 lambdas, {infeasible} infeasible families skipped; "
          f"no violation")


def main() -> int:
    check_levels_witness()
    check_proxy()
    check_caterpillar()
    check_theorem_r(trials=200, seed=585)
    print("LEG ANTICHAINS PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
