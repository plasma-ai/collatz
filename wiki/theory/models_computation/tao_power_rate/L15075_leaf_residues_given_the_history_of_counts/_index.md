---
name: theory/models_computation/tao_power_rate/L15075_leaf_residues_given_the_history_of_counts
desc: |
  One test using only odd inverse moves detects any
  leaf residue after translating the root at a fixed count.
tags: []
sources: []
id: L15075
statement: |
  Assume Bobčík's signed history estimate at block size
  B=2^60. From any y in Z_3 use all legal shortcut inverse
  words of length m with mass (3/4)^m each. Let V record
  the cumulative counts at m,m-B,... above zero and e
  be the endpoint. For every u modulo 3^d the sum over v
  of abs(3^d A(V=v,e=u mod 3^d)-A(V=v)) is at most
  C 4^d exp(-c ln^2(m+2)) uniformly in all parameters,
  where A denotes this mass. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-25T01:52:17Z
updated: 2026-12-25T01:52:17Z
---

# theory/models_computation/tao_power_rate/L15075_leaf_residues_given_the_history_of_counts

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15075_leaf_residues_given_the_history_of_counts/_proof|_proof]]: Append whole blocks of odd moves. Keep the histories
in the signed estimate and move the root before summing
over the possible totals.

***

**A count of all ones tests a residue, even without
observing the locations of earlier odd moves.**

## Statement

The two inverse steps are $z\mapsto2z$ and
$z\mapsto(2z-1)/3$. The second step requires $z\equiv2\bmod3$.
Set $B=2^{60}$, $p=1/4$, $q=3/4$. For $m\ge0$ let $A_m^y$
give mass $q^m$ to each legal length $m$ word from $y$.
No unit condition is imposed. Record the cumulative numbers
of odd inverse steps at all positive dates through $m$
congruent to $m$ modulo $B$, writing $V_m$ for this list.
Write $e$ for the site after $m$ moves. Assuming the signed
estimate in [[../library/bobcik_2026_uniform_exact_depth_limits/histories|Bobčík, Lemma 3.1]],
for all $y\in\mathbb Z_3$, integers $d\ge0$ and residues
$u$ modulo $3^d$,
$$
 \sum_v|3^d A_m^y(V_m=v,e\equiv u\bmod3^d)-A_m^y(V_m=v)|
       \le C4^d\exp(-c\ln^2(m+2))
$$
with absolute positive constants.

## Standing

Bobčík tests the leaf by appending a block and proves
the single trit comparison. Here the precision can grow.
One may keep any function of the history in the test.
The estimate is in sum norm over histories. It need not
give a small relative error on a particular rare history.

## How to verify

See `ph_grid_leaf` at the end of
`paper/parts/p04_backward_tree/prescribed_histories.tex`.
Check the extension of the block estimate to every root
before moving the root. Replacing the analytic input
by a two-sided bound on level sizes would lose the history.

## Roadmap

For a prescribed terminal word with $r$ odd moves and
$b$ leaf digits use the test at precision $d=b+r$.
