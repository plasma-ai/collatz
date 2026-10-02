#!/usr/bin/env python3
"""Reviewer's independent finite-model leg for L24 (structurally distinct
from evidence/main.py).

Route differences from the author's harness:
  * conclusion via REVERSE breadth-first closure from t (the set of
    states that reach t is the least fixed point of preimage closure),
    not forward iteration with a step cap;
  * the window length m(n) is chosen per state EXISTENTIALLY
    (the hypothesis is a conjunction over n of "some m(n) in {1..M}
    makes (a) or (b) true at n"), so systems are counted as
    (F, <, Phi) triples admitting SOME m, instead of enumerating the
    full product of m-tuples;
  * strict partial orders generated as deduplicated transitive
    closures of acyclic relations; acyclicity tested by Kahn's
    algorithm (in-degree peeling), not forward reachability;
  * no target relabeling assumption: t is enumerated over every
    element of S and results are checked to be independent of t.

Also runs the same search with the sign of (b) flipped (ascent) to
document that a finite carrier cannot distinguish descent from ascent
(both are well-founded on finite W), and the two sanity mutations
(non-strict, cyclic W) to confirm the leg can fail.
"""

import sys
from itertools import product


def transitive_closure(rel, w):
    rel = set(rel)
    changed = True
    while changed:
        changed = False
        for (a, b) in list(rel):
            for (c, d) in list(rel):
                if b == c and (a, d) not in rel:
                    rel.add((a, d))
                    changed = True
    return frozenset(rel)


def is_acyclic_kahn(rel, w):
    indeg = [0] * w
    succ = [[] for _ in range(w)]
    for (a, b) in rel:
        if a == b:
            return False
        indeg[b] += 1
        succ[a].append(b)
    stack = [v for v in range(w) if indeg[v] == 0]
    removed = 0
    while stack:
        v = stack.pop()
        removed += 1
        for u in succ[v]:
            indeg[u] -= 1
            if indeg[u] == 0:
                stack.append(u)
    return removed == w


def acyclic_relations(w):
    pairs = [(a, b) for a in range(w) for b in range(w) if a != b]
    out = []
    for bits in product((0, 1), repeat=len(pairs)):
        rel = frozenset(p for p, s in zip(pairs, bits) if s)
        if is_acyclic_kahn(rel, w):
            out.append(rel)
    return out


def strict_partial_orders(w):
    return sorted({transitive_closure(r, w) for r in acyclic_relations(w)},
                  key=lambda r: (len(r), sorted(r)))


def reach_set(N, F, t):
    """States whose forward orbit hits t: least fixed point of preimage
    closure starting from {t}."""
    pre = [[] for _ in range(N)]
    for x in range(N):
        pre[F[x]].append(x)
    seen = {t}
    frontier = [t]
    while frontier:
        y = frontier.pop()
        for x in pre[y]:
            if x not in seen:
                seen.add(x)
                frontier.append(x)
    return seen


def window_ok(N, F, t, rel, Phi, n, M, sign, strict, anywhere):
    """Exists m in {1..M} making (a) or (b) true at n."""
    x = n
    for j in range(1, M + 1):
        x = F[x]
        if x == t:
            return True  # (a) with m = j (and any larger m)
        a, b = (Phi[x], Phi[n]) if sign > 0 else (Phi[n], Phi[x])
        if (a, b) in rel or (not strict and Phi[x] == Phi[n]):
            return True  # (b) with m = j
        # anywhere-mode is subsumed: a drop at any j is a drop with m = j
    return False


def count_bad(N, rels, M, sign=+1, strict=True, anywhere=False, ts=None):
    """Return dict t -> number of (F, rel, Phi) with hypothesis satisfiable
    by some m and conclusion false."""
    ts = range(N) if ts is None else ts
    out = {}
    funcs = list(product(range(N), repeat=N))
    for t in ts:
        others = [n for n in range(N) if n != t]
        bad = 0
        for F in funcs:
            if len(reach_set(N, F, t)) == N:
                continue
            for rel, w in rels:
                for phi_t in product(range(w), repeat=N - 1):
                    Phi = dict(zip(others, phi_t))
                    if all(window_ok(N, F, t, rel, Phi, n, M, sign, strict,
                                     anywhere) for n in others):
                        bad += 1
        out[t] = bad
    return out


def main():
    fails = 0

    def check(name, ok, detail=''):
        nonlocal fails
        tag = 'ok' if ok else 'FAIL'
        print(f'  [{tag}] {name}' + (f' -- {detail}' if detail and not ok else ''))
        if not ok:
            fails += 1

    sp3 = strict_partial_orders(3)
    ac3 = acyclic_relations(3)
    sp4 = strict_partial_orders(4)
    check(f'poset count w=3 is 19 (got {len(sp3)})', len(sp3) == 19)
    check(f'acyclic count w=3 is 25 (got {len(ac3)})', len(ac3) == 25)
    check(f'poset count w=4 is 219 (got {len(sp4)})', len(sp4) == 219)

    # Main leg: all t, posets on 3 points, N <= 4, M <= 4 (m existential).
    for N in (2, 3, 4):
        r = count_bad(N, [(rel, 3) for rel in sp3], M=4)
        check(f'L24 search N={N} all t, w=3 posets, M<=4: 0 bad', all(v == 0 for v in r.values()), str(r))
    # Posets on 4 points with N = 4, M <= 3 (every Phi up to iso covered twice over).
    r = count_bad(4, [(rel, 4) for rel in sp4], M=3, ts=[0])
    check('L24 search N=4 t=0, w=4 posets(219), M<=3: 0 bad', all(v == 0 for v in r.values()), str(r))
    # N = 5 over all 19 posets on 3 points, M <= 4, t = 0 and t = 4.
    r = count_bad(5, [(rel, 3) for rel in sp3], M=4, ts=[0, 4])
    check('L24 search N=5 t in {0,4}, w=3 posets(19), M<=4: 0 bad', all(v == 0 for v in r.values()), str(r))
    # Acyclic (non-transitive) relations, N <= 4, M <= 4 (Remark 1 variant).
    for N in (3, 4):
        r = count_bad(N, [(rel, 3) for rel in ac3], M=4, ts=[0])
        check(f'Remark-1 variant N={N} w=3 acyclic(25), M<=4: 0 bad', all(v == 0 for v in r.values()), str(r))

    # Sanity: the leg must be able to fail.
    r = count_bad(3, [(rel, 3) for rel in sp3], M=3, strict=False, ts=[0])
    check(f'mutation non-strict N=3 finds bad ({r[0]})', r[0] > 0)
    cyc = frozenset({(0, 1), (1, 2), (2, 0)})
    r = count_bad(4, [(cyc, 3)], M=3, ts=[0])
    check(f'mutation cyclic-W N=4 finds bad ({r[0]})', r[0] > 0)

    # Direction blindness of finite carriers: ascent variant also has 0 bad.
    r = count_bad(4, [(rel, 3) for rel in sp3], M=3, sign=-1, ts=[0])
    print(f'  [info] ASCENT variant (b): Phi(F^m n) > Phi(n), N=4 w=3 M<=3 -> bad = {r[0]} '
          '(finite W is well-founded both ways; this variant is FALSE on infinite W)')

    print('INDEPENDENT LEG:', 'ALL PASS' if fails == 0 else f'{fails} FAILURES')
    return 0 if fails == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
