"""Check the automatic-order calibrations and all four exact control cycles.

Full scope: compare four explicit DFAs with their arithmetic specifications
for all positive pairs at most 128; test invalid encodings; compute their
entire finite comb graphs; replay the odd-run family for 2 <= k <= 128;
check expanding same-residue odd blocks for 1 <= m <= 16, 1 <= h <= 8,
and 0 <= t <= 15;
check the exact order failures and four finite-cycle transitivity controls.
Standard-library exact integers and tools.Checker only. No search or solver,
no external files, no reduced mode. Expected runtime: under one second.

From the repository root:
uv run --no-sync python wiki/research/models_computation/automatic_order_exploration/evidence/main.py

The mathematical reduction is L5451. Finite arithmetic comparisons do not
prove that reduction or establish an all-edge Collatz order.
"""

from __future__ import annotations

from itertools import product

from tools import Checker, evidence_parser
from util.orders import (
    PAD,
    accepts,
    accepts_word,
    convolution,
    finite_relation_dfa,
    infinite_clique,
    order_dfa,
    valuation,
)

CONTROLS = (
    (3, -1, (5, 7, 10)),
    (3, -1, (17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34)),
    (5, 1, (13, 33, 83, 208, 104, 52, 26)),
    (5, 1, (17, 43, 108, 54, 27, 68, 34)),
)


def shortcut(n, multiplier=3, offset=1):
    """Use the same shortcut convention for the target and cousin maps."""
    return (multiplier * n + offset) // 2 if n % 2 else n // 2


def transitive_closure(edges):
    """Compute the positive-length closure of a finite relation exactly."""
    closure = set(edges)
    while True:
        extended = closure | {
            (a, d) for a, b in closure for c, d in closure if b == c
        }
        if extended == closure:
            return closure
        closure = extended


def order_calibrations(checker):
    """Finite arithmetic checks plus full finite-graph checks of four orders."""
    orders = {}
    for kind in ("numeric_gt", "numeric_lt", "valuation_gt", "valuation_lt"):
        dfa = order_dfa(kind)
        orders[kind] = dfa
        mismatch = []
        for x, y in product(range(1, 129), repeat=2):
            left = (valuation(x), x) if kind.startswith("valuation") else x
            right = (valuation(y), y) if kind.startswith("valuation") else y
            expected = left > right if kind.endswith("gt") else left < right
            if accepts(dfa, x, y) != expected:
                mismatch.append((x, y))
        checker.check(f"{kind}: all 128 x 128 arithmetic comparisons",
                      not mismatch, str(mismatch[:5]))
        # Domain rejections are checked on every explicit automaton.
        malformed = (
            (),
            (("0", "0"),),
            ((PAD, "1"),),
            convolution(1, 2) + ((PAD, PAD),),
            (("1", "1"), (PAD, "0"), ("1", "1")),
        )
        checker.check(f"{kind}: noncanonical words rejected",
                      all(not accepts_word(dfa, word) for word in malformed))
        found, vertices, edges, _ = infinite_clique(dfa)
        print(f"{kind}: DFA states={dfa[3]}, comb vertices={vertices}, "
              f"edges={edges}, infinite_clique={found}")
        checker.check(f"{kind}: entire comb graph has expected verdict",
                      found == kind.endswith("lt"))
        checker.check(f"{kind}: retained graph dimensions",
                      dfa[3] == 42 and vertices == 35
                      and edges == (64 if found else 34))
    return orders


def odd_family(checker, orders):
    """Check the stated odd-run identities and the exact even failure."""
    problems = []
    for k in range(2, 129):
        path = [3**j * 2**(k-j) - 1 for j in range(k+1)]
        for j, (x, y) in enumerate(zip(path, path[1:])):
            if not (x > 1 and x % 2 == 1 and shortcut(x) == y and y > x
                    and valuation(x) == k-j and valuation(y) == k-j-1
                    and accepts(orders["valuation_gt"], x, y)):
                problems.append((k, j))
    checker.check("all odd-run identities and orientations for 2 <= k <= 128",
                  not problems, str(problems[:5]))
    problems = []
    for m, h, t in product(range(1, 17), range(1, 9), range(16)):
        s, r, z = 2**h-1, 2**m-1, 3**m-1
        x = s + 2**h * (r + 2**m * t)
        y = s + 2**h * (z + 3**m * t)
        current = x
        valid = True
        for _ in range(m):
            valid = valid and current > 1 and current % 2 == 1
            current = shortcut(current)
        if not (valid and current == y and y > x
                and x % 2**h == s and y % 2**h == s
                and valuation(x) - valuation(y) == m
                and accepts(orders["valuation_gt"], x, y)):
            problems.append((m, h, t))
    checker.check("expanding same-residue odd-block pairs and their order",
                  not problems, str(problems[:5]))
    checker.check("numerical descent fails the actual edge 3 -> 5",
                  shortcut(3) == 5 and not accepts(orders["numeric_gt"], 3, 5))
    checker.check("valuation descent fails the nonterminal edge 6 -> 3",
                  shortcut(6) == 3 and not accepts(orders["valuation_gt"], 6, 3))
    checker.check("adjoining 6 -> 3 to the valuation order creates a two-cycle",
                  accepts(orders["valuation_gt"], 3, 6) and shortcut(6) == 3)
    checker.check("valuation candidate orients exactly the claimed even classes",
                  all(accepts(orders["valuation_gt"], n, shortcut(n)) == (n % 4 == 0)
                      for n in range(2, 1025, 2)))


def control_cycles(checker, orders):
    """Test finite relations that fool a no-clique-only termination test."""
    for multiplier, offset, cycle in CONTROLS:
        label = f"{multiplier}n{offset:+d} cycle through {cycle[0]}"
        edges = set(zip(cycle, (*cycle[1:], cycle[0])))
        checker.check(f"{label}: exact nonterminal simple cycle",
                      min(cycle) > 1 and len(set(cycle)) == len(cycle)
                      and all(shortcut(x, multiplier, offset) == y for x, y in edges))
        for kind in ("numeric_gt", "valuation_gt"):
            checker.check(f"{label}: {kind} rejects at least one edge",
                          any(not accepts(orders[kind], x, y) for x, y in edges))
        dfa = finite_relation_dfa(edges)
        checker.check(f"{label}: trie agrees with its exact finite edge set",
                      all(accepts(dfa, x, y) == ((x, y) in edges)
                          for x, y in product((*cycle, 1, max(cycle)+1), repeat=2)))
        checker.check(f"{label}: finite-cycle relation has no infinite clique",
                      not infinite_clique(dfa)[0])
        checker.check(f"{label}: irreflexivity alone passes",
                      all((x, x) not in edges for x in cycle))
        checker.check(f"{label}: transitivity guard fails explicitly",
                      (cycle[0], cycle[1]) in edges
                      and (cycle[1], cycle[2]) in edges
                      and (cycle[0], cycle[2]) not in edges)
        closure = transitive_closure(edges)
        checker.check(f"{label}: transitive closure forces every reflexive pair",
                      all((x, x) in closure for x in cycle))


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    orders = order_calibrations(checker)
    odd_family(checker, orders)
    control_cycles(checker, orders)
    loop = {(1, 1)}
    checker.check("a singleton loop passes transitivity but fails irreflexivity",
                  transitive_closure(loop) == loop and (1, 1) in loop)
    checker.check("a singleton loop has no infinite clique despite repeating forever",
                  not infinite_clique(finite_relation_dfa(loop))[0])
    print("Scope: calibrated relations and exact failures; no Collatz certificate.")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
