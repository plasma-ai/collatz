---
name: research/spine_potential/g1_tower_kill_l527/separated_potentials
desc: Uniform separated carry cycle means remain open after exact failures of regular and finite-entry Bellman potentials.
tags: []
sources: []
created: 2026-10-27T18:33:15Z
updated: 2026-10-27T18:34:48Z
---

# research/spine_potential/g1_tower_kill_l527/separated_potentials

[[research/spine_potential/g1_tower_kill_l527/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/separated_potentials/evidence/_index|evidence/]]: Portable exact finite carry graphs, opposed arithmetic progressions, entry degeneracies and fixed-separation CRT checks.

***

## The remaining supplier

Fix an integer h>=1 and epsilon=1/100. Work on the positive integer
carry graph defined below. The open estimate is a finite uniform upper
bound for the mean weight of every cycle, with the bank, exponents and
cycle length all unrestricted. The question is an arithmetic supplier
for the [[theory/spine_potential/L527_g1_tower_kill/_index|tending-depth
problem]], not an assertion that generalized cycles are Collatz cycles.
No converse to that target or strict keystone classification is asserted.

All logarithms are base two, and a=log2(3). Vertices are positive
integers prime to six. A legal edge m -> n at integer separation h>=1 is

    2^K n=3^D m+C, D,K>=h, C>0, gcd(C,6)=1.

Its weight, for 0<epsilon<1, is

    w(m,n)=(1-epsilon)K-log C-epsilon log(n/m).        (1)

Edges retain their exponents and toll, even when their endpoints agree.
A finite nonnegative potential V with a finite constant A would obey

    w(m,n)<=A+V(m)-V(n)                              (3)

at every legal edge. These are generalized positive integer relations;
they are not asserted to be shortcut Collatz words.

## Exact path, cycle and potential equivalence

The following three existence statements are equivalent, allowing their
finite constants to change: path sums are at most A times length plus
B(m_0); every cycle has mean weight at most A; and a finite nonnegative
V satisfies (3). For paths implies cycles, repeat a fixed cycle and divide
by its repetition count. For paths implies potentials take the supremum
of sum(w-A) over paths starting at m, including the empty path. It is
finite, nonnegative, and concatenation gives (3). Telescoping proves the
converse.

For the remaining direction, every bank m has a uniformly paid closing
edge to one. Set D=h and let K be least with 2^K>3^h m. Then
C=2^K-3^h m is positive prime to six, K>=h, and

    w_close > -epsilon K+epsilon log2 m
            >=-epsilon(h log2(3)+1).

A cycle bound therefore bounds every path starting at one after its
closing edge is added. For any fixed start m, prepend one legal edge
from one to m: choose k_h least with 2^k_h>3^h and toll
2^k_h m-3^h. Its weight is a fixed finite number depending on m.
This gives the desired source-dependent path constant B(m). It also
shows that bounding just cycles based at one suffices, by entering any
fixed cycle, repeating it and closing once.

This equivalence supplies an exact tool interface, not an estimate. The
formal supremum defining the potential is finite only when the path bound
has already been established.

## Tested repairs and their scope

[[theory/g1_tower/L3884_arithmetic_bellman_oscillation/_index|L3884]] rules
out residue-wise logarithmic potentials, continuous logarithmic phase
profiles and their finite polynomial-valuation augmentations. Its opposed
integer families force both low and high relative values in each class.

[[theory/g1_tower/L3883_finite_entry_potential_obstruction/_index|L3883]]
tests the stronger arithmetic potentials obtained by optimizing every
single entry, or every two-edge entry, from bank one. These true suprema
have unbounded edge defect at their stated separations. The two-entry
proof retains the complete prefix integrality when the endpoint relation
degenerates. This requirement is lost if intermediate banks are replaced
by arbitrary rational realizations.

The next supplier must bound cycle means directly or control an
unbounded-history arithmetic potential. Defining such a supremum without
bounding it makes no progress on the estimate. Neither the failed
potentials nor the finite certificates rule out the general supplier.

## Finite calibration and controls

For fixed m,n,D the edge weight strictly decreases with K once C>0:
replacing K by K+1 sends C to 2C+3^D m>2C. Thus at fixed finite
bank and ternary ranges it suffices to retain the smallest legal K.
At epsilon=1/100 the exact rational number

    2^(100w)=2^(99K)m/(C^100 n)

allows integer upper rounding with no floating decision. Karp's finite
cycle-mean algorithm proposes an integer bound, then an integer potential
checks every retained edge. The examples (h,B,D_max)=(3,31,48),
(3,97,96),(4,97,96) give respective upper bounds 7.28,8.91,8.89
on cycle means in those finite graphs. They cover 5566,102366,101277
endpoint/exponent choices. No assertion outside their bank or ternary
ranges follows.

The [[research/spine_potential/g1_tower_kill_l527/separated_potentials/evidence/_index|portable tests]]
also retain exact opposed-residue families, fixed polynomial valuations,
closing edges, the single-entry four-tuple, all six-tuple degeneracies in
two declared finite exponent boxes, and fixed-h CRT families. Their output
is disposable; the parameters and construction are in the driver.

These relations retain one integer bank at every vertex. They make no
infinite Collatz-orbit existence assertion. The negative-offset control
lacks the positive toll premise of the intended Collatz consumer, and the
multiplier-five control has a different closing margin. Neither control
is excluded by the potential obstructions, which concern only the named
functions on this generalized graph.
