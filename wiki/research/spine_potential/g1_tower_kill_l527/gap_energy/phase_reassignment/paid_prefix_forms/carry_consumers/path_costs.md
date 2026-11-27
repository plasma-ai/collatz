---
name: research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/carry_consumers/path_costs
desc: The exact positive-path objective retains the cumulative outside-factor price and the sum of all primitive comparison heights.
tags: []
sources: []
created: 2026-10-28T05:10:46Z
updated: 2026-10-28T05:10:46Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/carry_consumers/path_costs

On one positive primitive strict row, let L be the sum of log2 outside
coefficients of the original source and tolls. The row has norm K-L.
[[theory/g1_tower/L3869_positive_source_path_cost/_index|The exact arbitrary-group
ledger]] gives

    sum Phi_edge=K-log2 F_path,
    D_path=log2 F_path-L,
    S_path=log2(product H_edge).

Every coordinate is divided by the complete comparison gcd before its
height or outside part is measured. The missing H1 input for this positive
consumer is, on cofinal normalized prefixes of one source,

    epsilon*log2(product H_edge)+log2 F_path-L
      <=(delta-c)K+o(K),                                  (1)

for fixed epsilon,c>0 in the compatible range. The comparison count is at
most the number of original tolls and hence is o(K) on the required H1
normalization. This latter property of the normalization must be retained;
it is false on repeated shallow control cycles.

For epsilon=a/b rational and nonnegative, the exact finite objective is the
positive integer F_path^b*(product H_edge)^a. A subset transition uses the
integer factor [(U_A/g)*(C_G/g)]^b*H_edge^a. This makes both prices
explicit without identifying either of them with coefficient mass or a
single maximum height. Merely knowing that F_path is an integer provides
a lower bound, whereas (1) needs an upper bound.

## Finite exhaustive scope

The complete 19-row deep prefix was searched over all 524286 nonempty proper
first groups for two comparisons. The best first group is the first toll;
even this best two-group path has a smaller sum Phi than the direct path.
All 65534 two-group candidates on the 16-row stair lose as well. Positive
height monotonicity means the direct path dominates each of these candidates
for every nonnegative height penalty, not only at epsilon=0.

The full subset recurrence enumerates every ordered partition on the first
12 rows of that same deep source and on a separate 14-row stair. In both
domains its exact optimum is the direct group. This does not assert an
all-partition optimum for all 19 deep tolls. The finite theorem is not a
barrier to adding signed columns, changing source forms, or using a longer
H1 prefix with favorable outside gcds.

The recurrence compares integer products. Its pruning only uses certified
integer bit-length inequalities. A structurally different audit enumerates
all 4683 ordered partitions on a six-row stair and each of three six-row
control cycles, computing every edge from the primitive coordinates rather
than the derived cofactor formula. It agrees with the recurrence. This is an
author crosscheck, not independent verification.

For the negative-toll chart, each group's sign is retained and the preceding
subtotal is the comparison's largest absolute coordinate. The positive
formula is not reused unchanged. The implementation checks the signed
integer ledger against direct norms. The multiplier-five controls additionally
retain the modulo-three source constraint.

## Remaining input

The exact positive-path formulation exposes where actual ancestry must
enter: a bound on the accumulated unmatched outside parts together with
the product of primitive heights. The finite direct-path optima do not give
that bound. The existing signed original-column rounding construction can
change the class of consumers, but it still owes the complementary output
cofactor and its full gcd price. A new construction must supply one of these
arithmetic bounds on the same cofinal positive source, rather than introduce
a new bank or a different norm.
