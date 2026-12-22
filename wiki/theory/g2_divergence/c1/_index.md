---
name: theory/g2_divergence/c1
desc: |
  The exact backward tree: preimage characterization, the ancestry
  graph, the odd-children rotation and its equidistribution, the
  child-count identity, and the cover program.
tags: []
sources: []
created: 2026-07-23T20:36:25Z
updated: 2026-12-19T01:57:34Z
---

# theory/g2_divergence/c1

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/c1/L106_deviation_cell_derivation/_index|L106_deviation_cell_derivation/]]: L106 (deviation cell derivation): backward-window derivation of
the deviation cells of the (m, b) Terras rigs -- states are
backward chain constants passing a congruence-plus-window test;
the boundary law is re-proved inline; every column j opens
at l = ord_{2^j}(m) via a unique all-odd state whose sign is a
trichotomy in u* mod 2^j; for m = 3 every column opens with
Delta = +1; the 12-cell m = 3 table is derived and re-verified by
direct counts. Proved; map: Terras T_{m,b} in-statement.

[[theory/g2_divergence/c1/L107_word_bound_transport/_index|L107_word_bound_transport/]]: L107 (word-bound transport): the anchored-ray per-depth polylog
ceiling and the depth-divergence obstruction hold verbatim over
the entire element-model class of Definition R1, uniformly in
level k, sign eps, and schedule/lift choice -- the proofs consume
only R1's size laws, so no class member escapes: positive density
drawn from depths <= D(x) forces D(x) >= c log x / log log x.
Proved; element-model conventions in-statement.

[[theory/g2_divergence/c1/L12_preimage_characterization/_index|L12_preimage_characterization/]]: L12 (preimage characterization): exact C-preimages -- {2m}, plus
(m-1)/3 exactly when m == 4 (mod 6); backward-tree branching
exactly at 4 mod 6; odd-preimage residue mod 6 determined by
m mod 18. The root of the backward-tree structure theory, and
sign-blind: the 3n-1 cousin obeys the mirrored law. Proved; map: C.

[[theory/g2_divergence/c1/L133_boundary_consumption_transitions/_index|L133_boundary_consumption_transitions/]]: L133 (boundary consumption transitions): the h = 1 backward-window
transition system of the charter map C. Every one-generation child
datum is decided by exact affine cuts p 2^i u <= 3^b N + c 2^j
whose additive term is the -1 of the inverse map; the affine state
sigma_1 = (u mod 27, T, kappa, 3 affine bits per child) determines
the exact child multiset -- proved. Pure-lattice coarsenings leave
10 straggler states at every measured depth. Proved; map: C
in-statement.

[[theory/g2_divergence/c1/L13_ancestry_graph_structure/_index|L13_ancestry_graph_structure/]]: L13 (ancestry graph structure): the functional graph of C on
Anc(1) is the 3-cycle {1,2,4} with trees attached only at 4 (entry
node 8); above any multiple of 3 the backward tree is exactly the
doubling ray, with an exact ancestor count -- the first
equality-grade subsystem, exact but density zero; and 3 in Anc(1).
Proved; map: C.

[[theory/g2_divergence/c1/L14104_many_collisions_at_one_cutoff/_index|L14104_many_collisions_at_one_cutoff/]]: One cutoff gives many keys with more than one inverse
transition. This holds both for the affine key with two
generations of data and, at any fixed lattice depth,
for the pure lattice key with one generation.

[[theory/g2_divergence/c1/L14_odd_children_rotation/_index|L14_odd_children_rotation/]]: L14 (odd children rotation): the odd children of an odd non-3-multiple
u form the single affine orbit of sigma(x) = 4x+1; sigma is a full
3^h-cycle mod 3^h, so any 3^h consecutive children realize every
class mod 3^h exactly once (zero-error equidistribution); plus
depth-D rigidity: the backward-tree shape of m is determined by
m mod 2*3^{1+floor((D-1)/2)}. Proved; map: C. Components classical
in essence; the exact assembly is the content.

[[theory/g2_divergence/c1/L152_straggler_nonemptiness/_index|L152_straggler_nonemptiness/]]: L152 (straggler nonemptiness): at every pure-lattice depth b >= 1
the coarsened key (u mod 27, T, kappa, B_b) fails to be
one-generation determining -- an explicit same-unit pair (u0 = 5,
two x values at equal integer scale K) agrees in the full depth-b
key and differs in one child's K-drop. Every one-generation cut is
a rational threshold on the frac normal form, and for u0 = 5 every
threshold is off-lattice. Proved; map: C backward tree,
in-statement.

[[theory/g2_divergence/c1/L153_offset_sum_telescope/_index|L153_offset_sum_telescope/]]: L153 (offset sum telescope): along any backward chain of the
3n + eps system the branch offsets telescope -- the product of
(1 - eps 2^(-m)/u) equals 3^L u_end/(2^A u_start) -- so the
offset sum is on the 2-3 lattice iff u_end = 3^a u_start: the
chain is closed (a cycle) or ends in a 3-power tail. Explicit -1
cycles (9/8, 2187/2048); a non-root closed +1 relation is
equivalent to a nontrivial 3n+1 cycle. Proved; map: C backward
chains, in-statement.

[[theory/g2_divergence/c1/L163_affine_filtration_growth/_index|L163_affine_filtration_growth/]]: L163 (affine filtration growth): the affine filtration's growth is
real at its first step -- sigma_1, the one-generation-exact state,
is NOT two-generation determining. Explicit adjacent-x witness
pairs (u = 5, equal sigma_1, different grandchild scale drop),
each separated by a derived two-additive-term affine cut; the
substitution identity generating generation-(g+1) cuts from
generation-g cuts is proved in general. Proved; map: C backward
tree, in-statement.

[[theory/g2_divergence/c1/L36_child_count_identity/_index|L36_child_count_identity/]]: L36 (child count identity): the class-resolved child-count
identity -- main term floor(T/3^h) plus a boundary indicator
computed from phase data one 3-adic level up; full windows are
equality-grade; and the closure obstruction: no finite modulus
2*3^K computes the counts, and (residues, integer scale) does not
self-propagate -- the missing datum is the fractional log2-phase.
The Krasikov-Lagarias autopsy. Sign-blind verbatim under 3n-1.
Proved; map: C (odd predecessors).

[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/_index|L55_ancestry_first_decomposition/]]: L55 (ancestry first decomposition): membership in Anc(1) is
odd-part-determined -- Anc(1) is a disjoint union of full dyadic
rays over its odd members; all backward branching lives on units
(3 not dividing); exact ray-sum counting identity for the class
0 mod 3; orbits of 3-multiples exit 0 mod 3 at exactly step
v_2(n) + 1 and never return; Anc(1) = Z+ iff Units subset-of
Anc(1). Zero-loss, sign-blind reduction frame. Proved; map: C,
3n-1 mirror in-statement.

[[theory/g2_divergence/c1/L56_anchored_ray_family/_index|L56_anchored_ray_family/]]: L56 (anchored ray family): the depth-graded family of odd
ancestors of 1 -- backward depth well-defined and complete,
depth-1 closed forms (A_1 = {(4^j - 1)/3 : j >= 2}, exact counts),
exact leaf recursion at every depth, per-depth polylog word bound
with all d-dependence explicit; PROVED: positive density forces
depth >= c log x / log log x. The missing ingredient --
depth-uniform, value-pinned anchor control -- is stated exactly,
not crossed. Proved; map: C, 3n-1 mirror in-statement.

***

The c1 family owns the exact combinatorics of the backward tree:
preimage characterization (L12), the ancestry graph of 1 (L13), the
odd-children rotation with zero-error equidistribution (L14), the
child-count identity (L36), and the cover program -- ancestry-first
decomposition (L55), anchored ray families (L56), and the deviation
cell dictionary (L106).
