---
name: research/models_computation/automatic_order_exploration/constructions/evidence
title: "Exact checks of automatic-order constructions"
desc: "Canonical-domain automaton emptiness checks, guarded comb graphs, cousin reconstructions and structural witnesses."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T23:10:52Z
---

# Exact checks of automatic-order constructions

[[research/models_computation/automatic_order_exploration/constructions/_index|..]]

[[research/models_computation/automatic_order_exploration/constructions/evidence/main.py|main.py]]: ...

***

Run the full evidence from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/automatic_order_exploration/constructions/evidence/main.py
```

The driver uses the standard library, exact integer and rational arithmetic,
and `tools.Checker`. It has no reduced mode, solver, network access, external
input, or generated-input dependency. It normally runs in a few seconds.
All guards remain active under `python -O`. Exceptions or failed named
checks give nonzero exit status. No output log is an input to a later run.

`util/relations.py` gives explicit transition rules for thirteen presented
relations, semantic checks, and the O1--O3 searches. It reuses the canonical
digit functions and L5451 comb implementation in the parent exploration's
`evidence/util/orders.py`. `util/structural.py` constructs finite instances
of the endpoint-window chain and the stated obstruction witnesses. These
are author checks; no independent verification is asserted.

## Exact O1--O3 searches

Intersect the supplied DFA with the language of minimal convolutions of
two canonical positive numerals. A track is nonempty, ends in one, and cannot
restart after padding. The pair never consumes a column of two padding symbols.
Missing transitions reject. Minimization completes with one rejecting state,
refines states by their right languages, and omits the dead class afterward.

O1 searches diagonal words ending in one. O2 searches a triple convolution
accepted by \(R(x,y)\) and \(R(y,z)\) but rejected by \(R(x,z)\).
Each of the three tracks has its own canonical-domain guard. When both
members of a pair finish before the third word, freeze that pair's automaton
state on \((\_,\_)\). This lifts the pair languages to triples without
requiring equal lengths or allowing padding followed by resumed digits.
All reached states are exhausted before an emptiness verdict. Every
reported triple is replayed on the three original minimal pair convolutions.

For O3, the equality \(\alpha x+\beta y+\gamma=0\) is recognized
with initial carry \(\gamma\) and transition

\[
k'=(k+\alpha x_i+\beta y_i)/2
\]

when its numerator is even. After \(\ell\) digits the carry is
\((\gamma+\alpha x_{<\ell}+\beta y_{<\ell})/2^\ell\).
Final carry zero therefore means exactly the equality. Its absolute value
is bounded by \(\max(|\gamma|,|\alpha|+|\beta|)\), giving a finite
automaton. Domain guards require positive canonical inputs. The first source
bit enforces the specified parity, and a source one above position zero
enforces \(x>1\).

The even and odd edge automata use \((\alpha,\beta,\gamma)=(1,-2,0)\)
and \((a,-2,b)\), respectively. Product reachability tests intersection
with the complement of \(R\), relative to the canonical domain. Every
counterexample is replayed arithmetically. Thus no numerical cutoff enters
O1, O2, or O3.

O4 uses the complete finite graph from
[[theory/models_computation/L5451_deterministic_comb_criterion/_index|L5451's author-recorded reduction]].
It runs only after both O1 and O2 pass; otherwise the output explicitly says
that the comb verdict is not counted. This restriction is essential for
finite cycles and singleton loops.

## Semantic and mutation controls

Independent arithmetic definitions are compared with the explicit DFAs on:

- All pairs \(1\le x,y\le79\), for offsets \(d=0,1,2\), before
  and after minimization.
- All pairs \(1\le x,y\le149\), for the two-centre order.
- All pairs \(1\le x,y\le119\), for discordance gluing, length parity,
  the target affine block, all three rational-centre reconstructions, and
  all three maps' even/odd edge automata.

These finite comparisons test implementation fidelity, not the universal
theorems. The proof of each transition invariant is in the construction
page or above. All arithmetic counterexamples are separately replayed.

The unequal-length triples \((1,2,256)\), \((256,1,2)\), and
\((1,256,2)\) test each position of the long word. A known valuation
order must pass transitivity, detecting an erroneous track restart. A raw
universal DFA, after domain restriction, rejects empty words, zero numerals,
initial padding, extra all-padding columns and resumed digits. Singleton
loops and each exact cousin cycle test the algebraic guards.

Every candidate is also checked on all inputs for \(3n-1\) and \(5n+1\),
as well as on the four cycles through 5, 17, 13 and 17. The finite-centre
and affine constructions themselves are rebuilt with the cousin coefficients.
Expected success and failure obligations are enforced by explicit guards,
not merely printed for inspection.

## Constructive diagnostics and scope

The endpoint-window construction runs for 240 target-map cases: complete
one-track DFAs with one through six states, ten deterministic random choices
at each size (seed 7600), and radii zero through three. Six more cases use
the two cousin maps, radii zero through two, and a DFA recording whether an
initial zero has occurred. Each instance constructs six consecutive pairs
and checks exact equality of their window data to the forced orbit pair.
This is a diagnostic family, not a state-bounded exclusion theorem.

The scope counterexamples to \(R_d\in W_c^D\) use radii zero through
seven and offsets one through four. The two-centre failure count is computed
on exactly \(2\le n\le65536\); its forced three-step pairs are checked
for \(6\le M\le30\). Exact affine chains are checked for
\(2\le k\le30\). The gluing relation's three-cycle is checked directly
and by its finite transitive closure. Periodic-point density is exercised on
every binary prefix of lengths zero through seven for the target and both
cousins: 765 cases.

The universal arguments are
[[theory/models_computation/L7600_expanding_periodic_local_order/_index|L7600's local obstruction]]
and
[[theory/models_computation/L7601_endpoint_window_order_obstruction/_index|L7601's endpoint-window construction]].
Neither proof consumes these finite diagnostic loops. No computed result
here asserts a certificate for the Collatz conjecture.
