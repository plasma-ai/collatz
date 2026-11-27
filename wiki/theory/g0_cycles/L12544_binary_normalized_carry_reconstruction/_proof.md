---
name: theory/g0_cycles/L12544_binary_normalized_carry_reconstruction/_proof
desc: "Complete source-paid block normalization, finite coalescing and ordinary literal-carry reconstruction."
tags: []
sources: []
created: 2026-10-29T11:15:00Z
updated: 2026-10-29T11:20:02Z
---

# theory/g0_cycles/L12544_binary_normalized_carry_reconstruction/_proof

The full derivation is in the
[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/binary_carries|source-block argument]],
sections “Exact height laws” through “Coalescing and restoring literal
words”, specialized to c=1. It proves the following successive links.

At an exponent-one cut, x_j−1 has valuation one. The following t_j
twos force the preceding height to be 2t_j+1 and multiply its odd
part by 3^(t_j). This pays every division defining u_j and gives
the displayed normalized block law. The u_j are actual S_1 images,
hence positive odd integers prime to three. The counts sum to K,A.

Greedy consecutive grouping followed by backward merging of a final
deficit terminates because A−K>0. Exact composition keeps each
positive odd chi_j. The number of groups is at most the number
2K−A of source ones, whereas 3^K<2^A implies 2A>3K. A target
with at most one high letter per group therefore has fewer high
letters than the binary source, whose high-letter count is A−K.

Subtract the source group equation from the proposed target equation
for z_j=u_j+eta_j. This gives exactly the stated carry system.
A periodic integer solution makes every block endpoint integral and,
modulo two, every eta_j even. All target endpoints are odd.
The backwards prefix-divisibility argument of
[[theory/g0_cycles/L10824_joint_integer_near_return_window/_proof|L10824]]
then makes every intermediate row integral with its exact exponent.
Composition supplies (2^A−3^K)z_0=rho(v). Conversely full admission
gives integral cyclic target endpoints, and subtracting the actual
integral u_j yields the periodic integer carries.

For completeness, full admission also pays all rotated phases directly:
their denominators divide the positive odd D=2^A−3^K and a power
of two, hence are one. Every rotated rho is positive, so every phase
is positive. If a phase were one, its literal orbit would have only
exponent two; this contradicts A<2K from the source's states above
one. Thus all target states exceed one. The unchanged positive excess
and strict high-letter reduction lower displayed rank, and any proper
primitive root lowers excess further. This proves the full conditional
claim without assuming the target is primitive.

Nothing here selects an integer carry or a high-letter position. The
finite native tests and complete rank-floor first test in the linked
argument locate precisely that missing ordinary-source implication.
