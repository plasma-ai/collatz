---
name: research/models_computation/finite_binary_carry_surgery/global_height_seams
title: "Global-height integer seams and run bounds"
desc: "Removing seam order repairs a complete strict-graph failure; exact run bounds and boundary identities isolate the missing unit supplier."
tags: []
sources: []
created: 2026-10-27T13:30:00Z
updated: 2026-10-27T13:30:00Z
---

# Global-height integer seams and run bounds

***

The target remains exclusion of nonterminal positive integer cycles of
T(n)=n/2 for even n and (3n+1)/2 for odd n. The constructor below preserves
literal integer output and every phase bound; its universal supplier is open.

## Constructor and exact scope

For a source (n_i) of maximum M use every state (i,x), 1<=x<M.
A match follows both literal maps with equal parities and must end below M.
An insertion follows a balanced actual output path entirely below M. A
deletion follows a balanced source path while holding x fixed. Balance is
weight 2e-1 for 3x+1; the native controls use their separately specified weights.

[[theory/models_computation/L5208_balanced_integer_seam_graph/_index|L5208 gives finite endpoint enumeration and the closed-walk consumer]]
for this graph as well as the strict variant 1<=x<n_i. An SCC containing
a source-advancing edge emits an actual smaller cycle with excess qE.
For a hypothetical nonterminal unit source E>0, so its output is nonterminal.
The finite binary expansion and unchanged +1 follow from the literal
integer labels, not from a rational-to-integer transfer.

Conversely, the last-visit decomposition in L5208 matches any two supplied
positive-excess words after suitable repetitions: match the unmatched ones,
insert the target balanced gaps and delete the source balanced gaps. With
an actual smaller target every output phase satisfies this global cap.
Thus this graph encodes every smaller positive-excess integer cycle.
It does not supply the existence of such a target. Its universal unit
supplier, like the strict assertion
[[theory/models_computation/L5212_balanced_seam_supplier/_index|L5212]], is equivalent to cycle exclusion by minimality and vacuity.

## Complete strict failure and global-height repair

At offset 119, the source through 125 has period 25, odd count 14, excess 3
and maximum 2392. Its entire strict graph has 13,605 states and 75,891 edges
and no source-advancing SCC. The global-height graph has 59,775 states and
391,702 edges and emits the cycle through 161, of period 31, excess 5 and
maximum 1960, repeated three times while consuming five source copies.
The latter graph is constructed from the source and bound without a
target cycle as input.

The complete shortest matched-run calculation for this supplied pair has
395 equal-parity phase states and 7353 macro edges. Its minimum is six runs:

| Source phase | Target phase | Source label | Output label | Match | Insert | Delete |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 125 | 301 | 1 | 0 | 4 |
| 5 | 2 | 191 | 511 | 4 | 6 | 16 |
| 0 | 12 | 125 | 637 | 9 | 20 | 4 |
| 13 | 10 | 377 | 217 | 3 | 4 | 20 |
| 11 | 17 | 463 | 623 | 5 | 20 | 22 |
| 13 | 11 | 377 | 385 | 3 | 18 | 34 |

A macro edge consists of a nonempty matched run, one balanced insertion
and one balanced deletion, allowing zero length on either side. All balanced
endpoints over arbitrary windings are included. In the global-cap graph
insertions and deletions between matches commute since they act on separate
coordinates. Compressing each such gap loses no schedule. The shortest
directed cycle therefore gives the minimum number of matched runs.

At offset 283 the pair source 821 to target 53 also has no strict-order
schedule, but the complete global-cap phase-pair graph has 6497 states,
42,563 edges and a closed schedule. This second computation is pair-specific:
the target is supplied. It is not a target-free all-integer census.

## Run bounds and their necessary hypotheses

[[theory/models_computation/L5213_closed_seam_run_bounds/_index|L5213 bounds every matched run by H=floor(log_2(M-1))]]
and gives qE<=RH. For the unit nonterminal case it also bounds total
source and output lengths by R(H+B), B=2 log(M/3)/log(6/5).
These bounds make each specified R a finite search. They give no universal R.

For the source 821 at offset 283, E=17 and H=15. Hence one matched run
cannot produce any smaller closed positive-excess integer output, at any
winding. The target 53 has E_t=13, requiring at least 15 runs. For the
offset 13 pair 131 to 211 the exact minimum is two runs; for offset 35,
source 133 to target 161, it is one. A fixed one- or two-seam template
therefore cannot be silently treated as complete.

The threshold for balanced contraction at positive offset s is m>s,
where m bounds odd inputs below. The terminal path 1,2,1 refutes the
weaker threshold m>s/3. The paths 3,5,8,4,2 followed by arbitrary turns
of 1,2 are balanced with unbounded length and maximum 8. Thus the unit
length bound applies to closed nonterminal outputs, not every insertion
whose first label is nonterminal. At negative offset, arbitrary positive
starts need not remain positive: T_{-5}(5)=5 but T_{-5}(1)=-1, despite
v_2(5-1)=2. Closed positive cycles themselves have no such issue.

## Controls

| Map | Source minimum | Native (ell,kappa) | States | Edges | Advancing SCC |
| --- | --- | --- | --- | --- | --- |
| 3x-1 | 5 | (1,1) | 27 | 46 | no |
| 3x-1 | 17 | (1,1) | 1485 | 3447 | yes, four copies through 5 |
| 5x+1 | 13 | (5,2) | 1449 | 5428 | yes, three copies through 17 |
| 5x+1 | 17 | (5,2) | 749 | 2676 | no |

The offset 5 source 23 also has no global-cap advancing SCC, with 285 states
and 930 edges. Removing seam order therefore does not prove a false generic
offset descent theorem. Unit nonterminal balanced contraction and neutral
terminal excess are the special inputs; the 5x+1 multiplier and the
3x-1 injection do not satisfy both.

## Remaining input and verification

A source-dependent forcing argument must produce an advancing SCC from the
complete closed unit source. The
[[research/models_computation/finite_binary_carry_surgery/cyclic_returns|exact coupled congruence and all phase bounds]]
are retained together. Counting local candidates or short matched runs does
not constrain all arithmetic available to a source-dependent changed word.

The [common evidence entry point](evidence/main.py) rebuilds both complete
graphs, the pair graph, all native controls and the shortest-run calculations.
The general implications and bounds rest on their written author-recorded
proofs; none establishes the open supplier.
