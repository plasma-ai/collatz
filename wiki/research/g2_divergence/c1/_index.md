---
name: research/g2_divergence/c1
desc: |
  The c1 family, the exact combinatorics of the backward tree of 1: the
  odd-children rotation and its zero-error equidistribution, the
  child-count identity, anchored ray families and the deviation-cell
  dictionary, affine filtration growth, word-bound transport, boundary
  consumption transitions, and straggler non-emptiness. Its live
  question is the cover program: whether an ancestry-first decomposition
  reaches every start.
tags: []
sources: []
created: 2026-09-04T00:00:00Z
updated: 2026-10-07T23:25:17Z
---

# research/g2_divergence/c1

[[research/g2_divergence/_index|..]]

[[research/g2_divergence/c1/affine_filtration_growth_l163/_index|affine_filtration_growth_l163/]]: Three open continuations of L163: the g -> g+1 filtration induction
for every g (the (a)-identity supplies the cuts; the witness step at
general g is missing); the self-similar presentation cuts(g+1) =
S(cuts(g)) under one fixed affine substitution, with a kill-first
stability test; and constancy of the measured D2-collision census
(five sigma_1 states, six events), the sharpest kill-or-confirm
numerical target. The all-even-K uniformity of the (c) witness family
is closed: L163(c) proves it for every even K >= 4.

[[research/g2_divergence/c1/anchored_ray_family_l56/_index|anchored_ray_family_l56/]]: Two continuations of L56. Live: the missing ingredient clause (e)
states -- depth-uniform, value-pinned (+1-specific) control of
unit-anchor membership at depths growing like log x / log log x --
with why cheaper substitutes fail (modulus closure, class-blind level
data, coefficient-only mechanisms, classical counting) and the
barrier-side fence posts. Dormant: sharpening the crude per-depth
word bound (base floor((d + floor(log_2 x))/2) + 4, exponent d) to
true asymptotics for #(A_d cap [1, x]), which nothing yet needs.

[[research/g2_divergence/c1/boundary_consumption_transitions_l133/_index|boundary_consumption_transitions_l133/]]: Three continuations of L133's h = 1 transition system. Open: the
self-similar presentation of the growing affine filtration --
generation-(g+1) cuts equal to the generation-g cuts composed with one
fixed affine substitution, an exact-cover endgame shape with a kill
test and sign discipline -- and constancy of the 10-straggler census
across ranges (the nonemptiness half was later established as L152).
Dormant: the h >= 2 window levels, graded mod 3^h, expected to
transcribe verbatim but never derived or run.

[[research/g2_divergence/c1/child_count_identity_l36/_index|child_count_identity_l36/]]: Two open questions around L36. Can the exact-cover endgame be built on
the identity's lossless skeleton -- the full-window sub-recursion (r =
0, zero boundary) with the r != 0 boundary carried as first-class
state -- and does a growing or mixed window schedule keep equality
grade? And the bounded-summary conjecture: every state built from
residues plus a bounded integer summary of the size phase fails to
self-propagate; either outcome decides whether the phase must be
carried exactly.

[[research/g2_divergence/c1/deviation_cell_derivation_l106/_index|deviation_cell_derivation_l106/]]: The named open item of L106: a proved general column-closing law
giving the exact l at which column j of the (m, +-1) deviation table
closes, for all j. The mechanism is identified -- rotation sweeps of
chain constants mod m^a covering the boundary residues of the dyadic
window -- and what is missing is a quantitative window-covering
exactness statement, calibrated against the finite table: column 6
must close after l = 17 and the 12-cell m = 3 supports must reproduce
exactly.

[[research/g2_divergence/c1/odd_children_rotation_l14/_index|odd_children_rotation_l14/]]: An approach and a literature lead built on L14. The approach exploits
the rotation's exactness by carrying the 3-adic phase tower (one level
up per odd step) and the fractional log2-phase as coordinates rather
than bounding them, with a substitution-presentation recipe consuming
the child-chain law. The lead reads Wirsching's predecessor-density
program as a worked instance of that design, with his Conjectures 1-3
as the published form of the self-propagation question; unverified
context.

[[research/g2_divergence/c1/straggler_nonemptiness_l152/_index|straggler_nonemptiness_l152/]]: The affine half of the coarsening question that L152 leaves open: L152
kills every pure-lattice key, and the standing conjecture is that
every fixed finite refinement by affine cuts (additive 2^j terms) also
leaves stragglers at every depth. L152's construction does not
transfer, because its pivot thresholds are themselves affine cuts; a
reduction sketch, not established, takes the question to a separation
statement between filtration generations, consumed from the g -> g+1
growth induction on L163's doors.

[[research/g2_divergence/c1/word_bound_transport_l107/_index|word_bound_transport_l107/]]: What L107 leaves open: the tight per-depth skeleton ceiling inside the
R1 class. L107(b) is non-tight by about 2^d; the entailed parity of
pre-O E-runs (L132) improves the class-internal base to roughly d +
floor(log2 x)/2, while a free-word device outside R1 reaches the
word-combinatorial count only up to constants at fixed d. The gap to
the true tree's base is an O(d) slot-budget term: construct an R1
member attaining the improved base, or prove a class entailment
shrinking the ceiling.

***

The c1 family holds the exact combinatorics of the backward tree of 1: the
odd-children rotation with its zero-error equidistribution, the child-count
identity and the deviation-cell dictionary. Its live door is the cover program,
whether an ancestry-first decomposition reaches every start.
