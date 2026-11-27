#!/usr/bin/env python3
"""Exact certificates for the clause-(6) feasibility theorem (the
antichain-packing characterization recorded on the parent card).

Setting (the tail card's own): the binary word tree of level-j residue tubes
(both refinements always exist), a nonnegative node content c with
    (SD-lambda)   sum_{v in Ch(u)} c(v) <= lambda * c(u)   at every node u,
    0 < c(root) < infinity,
and, for an ancestor-closed property family P (P_j at level j),
    (6)           m_j := min_{u in P_j} c(u) >= c(root) * (lambda/gamma)^j,
where gamma = 2^theta.  THEOREM R:  such a c exists for SOME lambda > 0
iff it exists for EVERY lambda > 0 iff

    (AC)   sum_{u in A} gamma^(-|u|) <= 1   for every finite antichain A of P.

The proof is prose (the parent card).  This script certifies, in exact rational
arithmetic (gamma rational throughout, every decision a Fraction comparison):

  T1  DP = brute force: the DP value S(root), with
        S(u) = max(1, (sum_{v in Ch_P(u)} S(v))/gamma),
      equals the exact antichain supremum sup_A sum gamma^(-|u|), on an
      exhaustive brute-force enumeration over random small trees.
  T2  Sufficiency is constructive: whenever S(root) <= 1, the content
      c(u) = (lambda/gamma)^|u| * S(u) satisfies (SD-lambda) and (6) EXACTLY,
      verified for lambda in {11/10, 3/2, 19/10}  (lambda-independence).
  T3  Infeasibility certificates: whenever S(root) > 1, the DP's argmax
      antichain is extracted and its sum certified > 1 (by Theorem R's
      necessity leg, this walls the (6)-route at that gamma for EVERY lambda).
  T4  The counting corollary on feasible trees: #P_j <= lambda^j/m_j <= gamma^j
      exactly (c(root) = 1).
  T5  Separation from N8(b): a caterpillar family that is content-feasible
      ((AC)-feasible) at gamma = 15/8 while the indicator-class condition
      prod_{i<j} K_i <= gamma^j FAILS, first at j = 11 and at every j through
      14 -- general contents strictly beat indicator contents.
  T6  Levels-vs-antichains strictness: a family with level counts exactly
      1, 1, 2, 3, 5, 6, each <= gamma^j, whose antichain supremum is exactly
      316/243 > 1, attained by the extracted antichain -- the (6)-route
      demands strictly more than the aggregate level counts.
  T7  The congruence PROXY family (v_2-style window read as a root congruence,
      Theta(j) = ceil(t*j); explicitly a PROXY, not the D4 target): the exact
      level counts 2^(j - Theta(j)), and at gamma = 3/2 infeasibility with
      S(root) = 5344744/4782969 attained by an extracted 46-node antichain.

Exits nonzero on any failed decision.
"""

import random
import sys
from fractions import Fraction


def require(condition, label):
    if not condition:
        raise RuntimeError(label)


# ---------- tree representation: node = tuple of bits (path from root) ----------


def children(node):
    return (node + (0,), node + (1,))


def close_ancestors(nodes):
    P = set()
    for u in nodes:
        for k in range(len(u) + 1):
            P.add(u[:k])
    return P


def ch_in(P, u):
    return [v for v in children(u) if v in P]


def levels(P):
    if not P:
        return {}
    out = {}
    for u in P:
        out.setdefault(len(u), []).append(u)
    return out


# ---------- the DP and the brute force ----------


def dp_S(P, gamma):
    """S(u) = max(1, sum_{v in Ch_P(u)} S(v) / gamma), bottom-up, exact."""
    order = sorted(P, key=len, reverse=True)
    S = {}
    for u in order:
        s = sum((S[v] for v in ch_in(P, u)), Fraction(0))
        S[u] = max(Fraction(1), s / gamma)
    return S


def dp_argmax_antichain(P, S, gamma):
    """Extract an antichain attaining S(root) (ties -> descend)."""
    out = []
    stack = [()]
    while stack:
        u = stack.pop()
        s = sum((S[v] for v in ch_in(P, u)), Fraction(0))
        if s / gamma >= S[u]:          # optimum descends through u
            stack.extend(ch_in(P, u))
        else:                          # optimum takes u itself
            out.append(u)
    return out


def antichain_sum(A, gamma):
    return sum((Fraction(1) / gamma ** len(u) for u in A), Fraction(0))


def brute_antichain_sup(P, gamma):
    """Exact sup over nonempty antichains by recursion on the tree:
    best(u) = max(gamma^-|u|-normalized): here compute best absolute value
    best(u) = max(gamma^(-|u|), sum over P-children best) -- same DP, but
    implemented as explicit enumeration for small trees to be a genuinely
    different computation path."""
    all_antichains = [[]]
    nodes = sorted(P, key=len)

    def is_ancestor(a, b):
        return len(a) <= len(b) and b[: len(a)] == a

    for u in nodes:
        extended = []
        for A in all_antichains:
            if all(not is_ancestor(a, u) and not is_ancestor(u, a) for a in A):
                extended.append(A + [u])
        all_antichains.extend(extended)
    best = Fraction(0)
    for A in all_antichains:
        if A:
            best = max(best, antichain_sum(A, gamma))
    return best


# ---------- feasibility construction and exact verification ----------


def verify_content(P, S, gamma, lam):
    """Build c(u) = (lam/gamma)^|u| S(u); verify (SD-lambda) and (6) exactly.
    Requires S(root) <= 1 (then S(root) = 1 = c(root))."""
    q = lam / gamma
    c = {u: q ** len(u) * S[u] for u in P}
    require(c[()] == 1, "constructed root content is normalized")
    ok = True
    for u in P:
        ok &= sum((c[v] for v in ch_in(P, u)), Fraction(0)) <= lam * c[u]
    for j, us in levels(P).items():
        m_j = min(c[u] for u in us)
        ok &= m_j >= q ** j
    return ok, c


def counting_corollary(P, c, gamma, lam):
    """#P_j <= lam^j * c(root)/m_j <= gamma^j, exact (c(root) = 1)."""
    ok = True
    for j, us in levels(P).items():
        m_j = min(c[u] for u in us)
        bound = lam ** j / m_j
        ok &= Fraction(len(us)) <= bound <= gamma ** j
    return ok


# ---------- test families ----------


def full_binary(depth):
    nodes = [()]
    frontier = [()]
    for _ in range(depth):
        frontier = [c for u in frontier for c in children(u)]
        nodes.extend(frontier)
    return set(nodes)


def ray(depth):
    u = ()
    nodes = [u]
    for _ in range(depth):
        u = u + (0,)
        nodes.append(u)
    return set(nodes)


def caterpillar(depth):
    """Spine 0^k; from spine depth 1 on, each spine node also has a leaf child
    (leaf at depth k+1)."""
    nodes = {(), (0,)}
    spine = (0,)
    for _ in range(1, depth):
        leaf = spine + (1,)
        spine = spine + (0,)
        nodes.add(leaf)
        nodes.add(spine)
    return nodes


def levels_witness():
    """Level counts 1,1,2,3,5,6 (all <= (3/2)^j) with an antichain sum > 1
    at gamma = 3/2.  Construction: root - chain - branchings as below."""
    r = ()
    a = (0,)                       # level 1: 1 node
    b0, b1 = a + (0,), a + (1,)    # level 2: 2 nodes
    # level 3: 3 nodes: b0 branches, b1 continues
    c0, c1, c2 = b0 + (0,), b0 + (1,), b1 + (0,)
    # level 4: 5 nodes: c0, c1 branch; c2 continues
    d = [c0 + (0,), c0 + (1,), c1 + (0,), c1 + (1,), c2 + (0,)]
    # level 5: 6 nodes: d[0] branches, rest continue
    e = [d[0] + (0,), d[0] + (1,)] + [x + (0,) for x in d[1:]]
    return {r, a, b0, b1, c0, c1, c2, *d, *e}


def congruence_proxy(depth, t_num=6637, t_den=10000):
    """PROXY (not the D4 target): P_j = level-j tubes whose residue r
    (r = sum bits_i 2^i, i.e. node bits little-endian) satisfies
    r == -1 mod 2^Theta(j), Theta(j) = ceil(t*j), t = t_num/t_den."""
    def theta(j):
        return -((-t_num * j) // t_den)  # ceil

    P = {()}
    frontier = [()]
    for j in range(1, depth + 1):
        th = theta(j)
        nxt = []
        for u in frontier:
            for v in children(u):
                r = sum(bit << i for i, bit in enumerate(v))
                if (r + 1) % (1 << min(th, j)) == 0:
                    nxt.append(v)
        P.update(nxt)
        frontier = nxt
    return P, theta


# ---------- the run ----------


def main() -> int:
    ok = True
    LAMS = [Fraction(11, 10), Fraction(3, 2), Fraction(19, 10)]

    print("T1  DP = brute-force antichain supremum (exact), random small trees")
    rng = random.Random(52)
    worst = None
    for trial in range(300):
        gamma = rng.choice([Fraction(3, 2), Fraction(15, 8), Fraction(5, 4)])
        nodes = set()
        frontier = [()]
        for _ in range(4):
            nf = []
            for u in frontier:
                for v in children(u):
                    if rng.random() < 0.6:
                        nf.append(v)
            frontier = nf
            nodes.update(frontier)
        P = close_ancestors(nodes | {()})
        S = dp_S(P, gamma)
        bf = brute_antichain_sup(P, gamma)
        agree = (S[()] == bf)
        ok &= agree
        if not agree and worst is None:
            worst = (P, gamma, S[()], bf)
    print(f"    300/300 exact agreements: {ok}")

    print("T2/T4  sufficiency construction + counting corollary, ray depth 30")
    P = ray(30)
    for gamma in [Fraction(3, 2), Fraction(15, 8)]:
        S = dp_S(P, gamma)
        feas = S[()] <= 1
        print(f"    gamma = {gamma}: S(root) = {S[()]} -> feasible: {feas}")
        ok &= feas
        for lam in LAMS:
            good, c = verify_content(P, S, gamma, lam)
            cnt = counting_corollary(P, c, gamma, lam)
            print(f"      lambda = {lam}: (SD)+(6) exact: {good}; "
                  f"counting corollary: {cnt}")
            ok &= good and cnt

    print("T3  full binary tree depth 8, gamma = 3/2: infeasible certificate")
    P = full_binary(8)
    S = dp_S(P, Fraction(3, 2))
    print(f"    S(root) = {S[()]} = {float(S[()]):.6f} > 1: {S[()] > 1}")
    ok &= S[()] > 1
    A = dp_argmax_antichain(P, S, Fraction(3, 2))
    sA = antichain_sum(A, Fraction(3, 2))
    print(f"    extracted antichain: {len(A)} nodes, all at depth "
          f"{sorted(set(len(u) for u in A))}, sum = {sA} > 1: {sA > 1}")
    ok &= sA > 1 and sA == S[()]

    print("T5  caterpillar depth 14, gamma = 15/8: feasible, indicator-dead")
    P = caterpillar(14)
    gamma = Fraction(15, 8)
    S = dp_S(P, gamma)
    feas = S[()] <= 1
    print(f"    S(root) = {S[()]} <= 1: {feas}")
    ok &= feas
    for lam in LAMS:
        good, c = verify_content(P, S, gamma, lam)
        print(f"      lambda = {lam}: (SD)+(6) exact: {good}")
        ok &= good
    # indicator condition prod_{i<j} K_i <= gamma^j: K_i = 2 at spine levels
    lv = levels(P)
    Ks = {}
    for j in sorted(lv):
        Ks[j] = max((len(ch_in(P, u)) for u in lv[j]), default=0)
    prod = Fraction(1)
    first_fail = None
    failing = []
    for j in sorted(lv):
        if j == 0:
            continue
        prod *= Ks[j - 1]
        if prod > gamma ** j:
            failing.append(j)
            if first_fail is None:
                first_fail = j
    print(f"    K_j by level: {Ks}")
    print(f"    indicator condition first fails at j = {first_fail} "
          f"(prod 2^(j-1) vs (15/8)^j), fails at j = {failing}  -> "
          f"separation from N8(b): {first_fail is not None}")
    ok &= first_fail == 11 and failing == list(range(11, 15))

    print("T6  levels-vs-antichains witness, gamma = 3/2")
    P = levels_witness()
    gamma = Fraction(3, 2)
    lv = levels(P)
    lc_ok = all(Fraction(len(lv[j])) <= gamma ** j for j in lv)
    print(f"    level counts {[len(lv[j]) for j in sorted(lv)]} all <= "
          f"(3/2)^j: {lc_ok}")
    ok &= lc_ok
    ok &= [len(lv[j]) for j in sorted(lv)] == [1, 1, 2, 3, 5, 6]
    S = dp_S(P, gamma)
    print(f"    S(root) = {S[()]} > 1: {S[()] > 1}   "
          f"(so the (6)-route is walled at gamma = 3/2 for EVERY lambda, "
          f"though every level count meets the target)")
    ok &= S[()] > 1
    ok &= S[()] == Fraction(316, 243)
    A = dp_argmax_antichain(P, S, gamma)
    sA = antichain_sum(A, gamma)
    depths = sorted(len(u) for u in A)
    print(f"    violating antichain: depths {depths}, sum = {sA} > 1: {sA > 1}")
    ok &= sA > 1 and sA == S[()]

    print("T7  congruence PROXY (Theta(j) = ceil(0.6637 j)), depth 14, gamma = 3/2")
    P, theta = congruence_proxy(14)
    lv = levels(P)
    counts = [len(lv[j]) for j in sorted(lv)]
    expect = [2 ** (j - theta(j)) for j in sorted(lv)]
    print(f"    #P_j = {counts}")
    print(f"    2^(j-Theta(j)) = {expect}  match: {counts == expect}")
    ok &= counts == expect
    S = dp_S(P, Fraction(3, 2))
    print(f"    S(root) = {S[()]} = {float(S[()]):.6f} -> proxy feasible at "
          f"gamma = 3/2: {S[()] <= 1}")
    A = dp_argmax_antichain(P, S, Fraction(3, 2))
    sA = antichain_sum(A, Fraction(3, 2))
    print(f"    violating antichain: {len(A)} nodes, depths "
          f"{sorted(len(u) for u in A)}, sum = {sA} > 1: {sA > 1}")
    ok &= (S[()] > 1 and S[()] == Fraction(5344744, 4782969)
           and len(A) == 46 and sA == S[()])
    # asserted exact facts: the count identity, the proxy's infeasibility,
    # S(root) = 5344744/4782969 and the extracted 46-node antichain
    # attaining it.

    print("ALL EXACT ASSERTIONS PASSED" if ok else "FAILURE")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
