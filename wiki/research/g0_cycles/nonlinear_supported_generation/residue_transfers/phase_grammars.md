---
name: research/g0_cycles/nonlinear_supported_generation/residue_transfers/phase_grammars
desc: "Exact winding potentials, predecessor-only chart components and the bounded source-excursion test."
tags: []
sources: []
created: 2026-10-28T09:28:51Z
updated: 2026-10-28T09:28:51Z
---

# research/g0_cycles/nonlinear_supported_generation/residue_transfers/phase_grammars

***

A U-covered positive ordinary unit source has boundaries n=55 modulo
256 and every internal state at least 47. Its r tiles satisfy
$2/5<\delta/r<1/2$, where $\delta=\sum(3-b)$, by the exact
cyclic product inequalities in
[[theory/g0_cycles/nonlinear_supported_generation/L9099_bounded_phase_winding_obstruction/_index|L9099]].
This interval is stronger than conductor positivity alone.

The canonical nonzero 59-residue graph, with one or two tiles b<=6,
has 148 decoded edges, 142 passing the uniform comparison at n>=7.
Every closed walk has delta=0. The only nonsingleton strongly connected
component is {48,96}, with potentials 0 and 1; all other cyclic components
also have zero total winding. On the binary alphabet {2,3}, allowing
up to six tiles gives 80 decoded edges, 79 compared, again with zero
winding on every closed walk.

The larger uniform shift interval -1924<=j<=846, j even and nonzero
modulo 59, has 1362 vertices. L9099 completes the one-tile tail for all
b and then checks all two-tile words with b,c<=6: the resulting 4284
edges have a single global potential proving delta<=0 on every closed
walk. It rules out that cyclic grammar without any comparison filter.
The interval is derived for every real n>=55. It is not exhaustive for
residue-conditioned integer bounds or for arbitrary source heights.

To remove the shared-59 conductor gate, the fixed-chart repairs use
$(2n+j)/3$, $(4n+j)/9$ and $(16n+j)/27$. The corresponding full
uniform intervals, complete single-tile tails, and joint lengths two and
three with b<=6 are classified by
[[theory/g0_cycles/nonlinear_supported_generation/L9100_ternary_chart_predecessor_obstruction/_index|L9100]].
Only predecessor components survive the necessary clock tests.
The exact graphs and comparison results are:

| Scale | Decoded edges | Eventually compared edges | Maximum sufficient incoming threshold |
| --- | --- | --- | --- |
| 2/3 | 481 | 379 | 117 |
| 4/9 | 1380 | 1267 | 546 |
| 16/27 | 5895 | 5268 | 935 |
| Changing among all three | 5060 | 4747 | 308 |

The mixed graph uses complete single-tile tails and joint length two,
not three. It has 609 vertices; removing all predecessor vertices leaves
4679 edges and no component compatible with the ordinary clock interval.
All 5060 affine identities are checked at two arguments. The local clock
changes telescope, so this is not a changed-global-conductor repair.

For each source affine state, the eventual comparison selects a target
state, allowing also the block endpoint, with a smaller slope or a smaller
constant at equal slope. Exact rational crossings give the thresholds in
the table. The endpoint belongs to the next target block on a cyclic cover.
Every ordinary U-source boundary below 1380 that is prime to 3 is among
55,311,823,1079; the other candidates 567,1335 are multiples of 3.
The four complete trajectories reach 1. Thus a nontrivial ordinary U-cycle
would lie above all displayed thresholds. None of this supplies its cover.

The least odd 16/27 rounding already gives only 8 decoded cases among
252 one-/two-tile cases on b<=6, and none of 4092 cases on {2,3}
through ten tiles. These smaller observations do not replace the stronger
fixed-chart classification or imply an all-length theorem.

## Source-selected excursions

A binary U2/U3 source has increasing U2 boundaries, and decreasing U3
boundaries above 19/5. Any ordinary cyclic such source must use both
letters and can therefore be partitioned at valleys into runs $2^a3^b$,
a,b>=1. Every boundary in such an excursion is at least the smaller
endpoint, and every internal state is at least $(27n+19)/32$ at its
own boundary. Comparing rounded values at both excursion endpoints can
therefore handle the global minimum without comparing just its first
boundary. This fixes that comparison issue within the binary language;
acceptance is still required.

The first exact test takes a,b<=30 and all 58 nonzero canonical residues:
52200 cases. Exactly 30 decode, all with a=1 and residue transition
48 to 96; all are concatenations of already accepted singleton tiles.
There is no positive-winding closed walk. The result does not cover all
run lengths or every source alphabet.

These are failures of specified repairs. In particular, neither graph
potentials nor the excursion test proves that an actual positive integer
cycle cannot force a different source-conditioned literal operation.
