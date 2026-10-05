#!/usr/bin/env python3
"""Evidence for L24 (windowed descent schema).

What this checks
----------------
1. Finite-model search: enumerate abstract systems (S, F, t, W, Phi, m)
   -- S = {0..N-1} with target t = 0 (relabeling loses no generality),
   all maps F : S -> S, ALL strict partial orders < on W = {0..w-1},
   all potentials Phi : S \\ {t} -> W, all window lengths
   m : S \\ {t} -> {1..M}. For every system satisfying the L24
   hypothesis ((a) or (b) at each n != t), verify the conclusion:
   every orbit reaches t. Any hypothesis-true/conclusion-false system
   refutes L24. Ranges: N <= 3 (quick), N <= 4 plus N = 5 over the
   chain order with M = 2 (full).
2. Zero-cost weakenings (_proof.md Remarks 1 and 4): the same search
   over ALL acyclic (well-founded, possibly non-transitive) relations,
   and over posets with (b) accepting descent anywhere in the window,
   also finds no counterexample. Ranges: N = 3 (quick), N <= 4 (full).
3. Mutation falsifiability: the same search MUST find counterexamples
   when (b)'s strict decrease is weakened to non-strict, and when W's
   order is replaced by a cyclic (non-well-founded) relation --
   proving the harness can detect a false schema.
4. Converse witness (non-vacuity): on {1..1000} under the charter map
   C (n/2 if even, 3n+1 if odd; target 1), the steps-to-target
   potential with m = 1 satisfies the hypothesis pointwise.

Exact arithmetic only (small ints). Deterministic. Built on the shared
``tools`` harness (Checker transcript, standard --quick flag); the
finite-model legs are abstract-system searches with no tools
counterpart and stay self-contained. Exit 0 iff all checks pass.

Runtime: ~0.2 s (--quick), ~4 s (default = full).
"""

import sys
from itertools import product

from tools import Checker, collatz_c, evidence_parser, hitting_time


def strict_partial_orders(w):
    """All strict partial orders on {0..w-1}, each as a frozenset of
    pairs (x, y) meaning x < y: irreflexive by construction,
    asymmetric, transitive."""
    pairs = [(x, y) for x in range(w) for y in range(w) if x != y]
    orders = []
    for bits in product((0, 1), repeat=len(pairs)):
        rel = frozenset(p for p, b in zip(pairs, bits) if b)
        if any((y, x) in rel for (x, y) in rel):
            continue  # asymmetry
        if any((x, z) not in rel
               for (x, y) in rel for (y2, z) in rel
               if y2 == y and x != z):
            continue  # transitivity
        orders.append(rel)
    return orders


def chain_order(w):
    """The linear order 0 < 1 < ... < w-1."""
    return frozenset((x, y) for x in range(w) for y in range(w) if x < y)


def acyclic_relations(w):
    """All irreflexive acyclic relations on {0..w-1}: well-founded on a
    finite carrier, possibly non-transitive; the strict partial orders
    are exactly the transitive ones (_proof.md Remark 1)."""
    pairs = [(x, y) for x in range(w) for y in range(w) if x != y]
    rels = []
    for bits in product((0, 1), repeat=len(pairs)):
        rel = frozenset(p for p, b in zip(pairs, bits) if b)
        succ = {x: {y for (a, y) in rel if a == x} for x in range(w)}
        cyclic = False
        for s in range(w):
            seen, frontier = set(), succ[s]
            while frontier and not cyclic:
                if s in frontier:
                    cyclic = True
                    break
                seen |= frontier
                frontier = {v for u in frontier for v in succ[u]} - seen
            if cyclic:
                break
        if not cyclic:
            rels.append(rel)
    return rels


def cyclic_relation(w):
    """0 < 1 < ... < w-1 < 0: NOT well-founded (mutation B)."""
    return frozenset((i, (i + 1) % w) for i in range(w))


def hypothesis_holds(N, F, rel, Phi, m, weak=False, anywhere=False):
    """The L24 hypothesis at every n in S \\ {t}, t = 0. With anywhere,
    (b) accepts a strict Phi-drop at any iterate inside the window,
    not only at its endpoint (_proof.md Remark 4)."""
    for n in range(1, N):
        w_n = m[n]
        x, hit, drop = n, False, False
        for _ in range(w_n):
            x = F[x]
            if x == 0:
                hit = True
                break
            if anywhere and (Phi[x], Phi[n]) in rel:
                drop = True
                break
        if hit:
            continue  # (a)
        if drop:
            continue  # (b), anywhere in the window
        # x = F^{m(n)}(n) != t here
        if (Phi[x], Phi[n]) in rel or (weak and Phi[x] == Phi[n]):
            continue  # (b)
        return False
    return True


def conclusion_holds(N, F):
    """Every orbit reaches t = 0 (within N steps: |S| = N states)."""
    for n in range(N):
        x = n
        for _ in range(N):
            if x == 0:
                break
            x = F[x]
        else:
            if x != 0:
                return False
    return True


def search(N, orders, M, weak=False, anywhere=False):
    """Count hypothesis-true/conclusion-false systems."""
    bad = 0
    funcs = list(product(range(N), repeat=N))       # F as a tuple
    for rel, w in orders:
        phis = list(product(range(w), repeat=N - 1))
        ms = list(product(range(1, M + 1), repeat=N - 1))
        for F in funcs:
            if conclusion_holds(N, F):
                continue  # only conclusion-false systems can refute
            for phi_t in phis:
                Phi = {n: phi_t[n - 1] for n in range(1, N)}
                for m_t in ms:
                    m = {n: m_t[n - 1] for n in range(1, N)}
                    if hypothesis_holds(N, F, rel, Phi, m,
                                        weak=weak, anywhere=anywhere):
                        bad += 1
    return bad


def check_schema_search(checker, full):
    posets3 = [(rel, 3) for rel in strict_partial_orders(3)]
    sizes = [2, 3] + ([4] if full else [])
    for N in sizes:
        bad = search(N, posets3, 3)
        checker.check(
            f"finite-model search N={N} w=3 posets={len(posets3)} M<=3: "
            f"0 counterexamples", bad == 0, detail=f"found {bad}")
    if full:
        bad = search(5, [(chain_order(3), 3)], 2)
        checker.check(
            f"finite-model search N=5 chain w=3 M<=2: 0 counterexamples",
            bad == 0, detail=f"found {bad}")


def check_weakenings(checker, full):
    """The _proof.md Remark 1 / Remark 4 zero-cost weakenings admit no
    small counterexample either: < any acyclic (well-founded, possibly
    non-transitive) relation, and (b) as descent anywhere in the
    window."""
    acyclics3 = [(rel, 3) for rel in acyclic_relations(3)]
    posets3 = [(rel, 3) for rel in strict_partial_orders(3)]
    sizes = [3] + ([4] if full else [])
    for N in sizes:
        bad = search(N, acyclics3, 3)
        checker.check(
            f"acyclic-relation weakening N={N} w=3 "
            f"relations={len(acyclics3)} M<=3: 0 counterexamples",
            bad == 0, detail=f"found {bad}")
        bad = search(N, posets3, 3, anywhere=True)
        checker.check(
            f"anywhere-in-window weakening N={N} w=3 M<=3: "
            f"0 counterexamples", bad == 0, detail=f"found {bad}")


def check_mutations(checker):
    posets3 = [(rel, 3) for rel in strict_partial_orders(3)]
    bad = search(3, posets3, 3, weak=True)
    checker.check(
        "mutation A (non-strict decrease) N=3 finds counterexamples",
        bad > 0)
    # A descending Phi-cycle needs three non-target states: N = 4.
    bad = search(4, [(cyclic_relation(3), 3)], 3)
    checker.check(
        "mutation B (cyclic, non-well-founded W) N=4 finds counterexamples",
        bad > 0)


def check_converse_witness(checker):
    """Steps-to-1 potential under C on {1..1000}: hypothesis with
    m = 1 holds pointwise ((a) or (b))."""
    limit, horizon = 1000, 100000
    steps = {}
    for n in range(1, limit + 1):
        k = hitting_time(n, 1, step=collatz_c, max_steps=horizon)
        if k is None:
            checker.check(
                f"converse witness: {{1..{limit}}} reach 1 under C",
                False, detail=f"{n} did not reach 1 within {horizon} steps")
            return
        steps[n] = k
    for n in range(2, limit + 1):
        nxt = collatz_c(n)
        if nxt == 1:
            continue  # (a)
        # (b): Phi drops by exactly one C-step; nxt may exceed limit,
        # so compute its step count directly.
        if nxt in steps:
            drop = steps[nxt] < steps[n]
        else:
            k = hitting_time(nxt, 1, step=collatz_c, max_steps=horizon)
            drop = k is not None and k < steps[n]
        if not drop:
            checker.check(
                f"converse witness: potential drops on {{1..{limit}}}",
                False, detail=f"fails to drop at {n}")
            return
    checker.check(
        f"converse witness: steps-to-1 potential valid on {{1..{limit}}} "
        f"under C", True)


def main():
    arguments = evidence_parser(
        'Verify L24 (windowed descent schema): finite-model search, '
        'mutation falsifiability, converse witness.').parse_args()
    checker = Checker()
    check_schema_search(checker, full=not arguments.quick)
    check_weakenings(checker, full=not arguments.quick)
    check_mutations(checker)
    check_converse_witness(checker)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
