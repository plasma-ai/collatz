---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/construction_tests
desc: Exact finite witnesses, the greedy split counterexample and the scope of lattice and reverse-search heuristics.
tags: []
sources: []
created: 2026-10-27T23:44:25Z
updated: 2026-10-27T23:44:25Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/construction_tests

***

All means below refer to generalized cycles, not actual orbit cycles.
The evidence retains the full integer edge lists and checks closure,
positivity, natural coprimalities, exponent floors and exact margins.

| Period | Minimum exponent | Sum K | Sum D | Strict lower bound for mean |
| --- | --- | --- | --- | --- |
| 5 | 3 | 46 | 29 | 34/5 |
| 7 | 10 | 485 | 306 | 44/5 |
| 17 | 2 | 1790 | 1129 | 109/10 |
| 3 | 9 | 485 | 306 | 29/2 |
| 34 | 4 | 7863 | 4961 | 1569/100 |
| 41 | 19 | 11025 | 6956 | 1567/100 |
| 61 | 100 | 18403 | 11611 | 1437/100 |

These are attainable means, not exhaustive maxima. The period-three
case is [[theory/g1_tower/L8480_paid_three_edge_cycle/_index|the paid-entry witness]]
whose first toll exceeds its least binary residue.
The larger-period rows arise from keeping a finite beam of paths and
closing each retained prefix to $1$; their selected witnesses can be
verified without reproducing the nonexhaustive search.

## Greedy splitting already loses a small optimum

For $2^8=3^4+175$, an immediate product-minimizing split gives
$$
2^2\cdot7=3^2+19,\qquad 2^6=3^2\cdot7+1.
$$
Neither edge admits another positive split with all exponents at least
one. But four copies of $4=3+1$ have the same total exponents and
product $1$. The greedy two-edge mean is below $1.836036244$,
whereas the four-edge mean is $1.98$. The minima at periods
$1,2,3,4$ are respectively $175,19,5,1$, as the complete small
recursion checks.

A complete recursion can take a proposed first edge $(d,k,m\to n)$
and enumerate every natural-unit bank in
$$
\left\lfloor\frac{q^dm}{2^k}\right\rfloor+1
 \le n\le
\left\lfloor\frac{2^{K-k}-1}{q^{D-d}}\right\rfloor,
$$
then recurse on the remaining totals. This removes a greedy error
but has no period-uniform product estimate. Keeping all binary tree
shapes while still pruning each split to endpoints also fails:
[[theory/g1_tower/L8481_endpoint_tree_completeness/_index|L8481 gives an exact fixed-exponent counterexample]].
The repair that optimizes a fixed whole interior word is
[[theory/g1_tower/L8482_two_boundary_word_minimum/_index|L8482's complete bank-shift parametrization]].

## Other finite attempts and their exact failure points

For fixed exponents, tolls are a cyclic bidiagonal integral function
of banks: changing bank $j$ by one changes toll $j$ by $-q^{D_j}$
and toll $j-1$ by $2^{K_{j-1}}$. The determinant has magnitude
$|2^N-q^D|$. Along a lattice direction on a bounded positive segment,
the logarithm of the toll product is concave; its minimum in a
natural-unit residue class is at an endpoint. Lattice-reduced
directions can propose exact pivots, but do not guarantee a global
minimum or relate successive periods. Finite tests of retained
cycles and nonhomogeneous exponent tuples do not repair that gap.

Power lifting followed by greedy splitting changes both period and
toll product, so the fixed-power inequality does not rule it out.
The tested scalar and near-critical roots produce useful finite
witnesses, including the period-three example, but no recursive
scaling law. Small globally exhaustive refinements repair the local
greedy failure without supplying such a law.

Reverse construction chooses a small positive residue
$C\equiv s2^Kn\pmod{q^D}$ and an integral predecessor
$m=(2^Kn-sC)/q^D$, then closes a reverse word by paying its entry
toll from $1$. This includes paid entries omitted by a forward
least-residue beam. A bounded beam still omits most interior words,
and no law guaranteeing a favorable sequence of residues follows.
The terminating radix family makes one such reverse choice
deterministic and exposes its exact compression requirement.

No finite plateau from any of these attempts establishes a bound.
The next arithmetic selection must vary complete words or exponent
data, and charge the actual closing exponent and full toll product.
