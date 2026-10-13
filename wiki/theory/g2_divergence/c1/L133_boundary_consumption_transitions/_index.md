---
name: theory/g2_divergence/c1/L133_boundary_consumption_transitions
desc: |
  L133 (boundary consumption transitions): the h = 1 backward-window
  transition system of the charter map C. Every one-generation child
  datum is decided by exact affine cuts p 2^i u <= 3^b N + c 2^j
  whose additive term is the -1 of the inverse map; the affine state
  sigma_1 = (u mod 27, T, kappa, 3 affine bits per child) determines
  the exact child multiset -- proved. Pure-lattice coarsenings leave
  10 straggler states at every measured depth. Proved; map: C
  in-statement.
tags: []
sources: []
id: L133
statement: |
  Let C be the charter map on Z+ (C(n) = n/2 for even n, 3n + 1 for
  odd n). Fix x >= 2 and write N = 3x + 1. For an odd unit u (3 not
  dividing u) let eps(u) = 2 if u == 1 (mod 3), else 1; the odd
  preimage-children of u are v_t = (2^(eps + 2t) u - 1)/3, t >= 0,
  and v_t <= x iff 2^(eps + 2t) u <= N. For every odd w <= x define
  the scale K(w) = max{k >= 0 : 2^k w <= N}, and for odd units also
  the window length T(u) = #{t >= 0 : v_t <= x} and the window-top
  slack kappa(u) = K - eps - 2(T - 1), so that K = eps + 2(T - 1) +
  kappa with kappa in {0, 1} whenever T >= 1. The phase of w is
  frac(w) = log_2(N/w) - K(w) in [0, 1); a PURE-LATTICE cut at depth
  b >= 1 is the exact integer comparison expressing frac(w) >=
  frac(+-b log_2 3), and B_d(w) is the bucket of w in the partition
  of the phase circle by the cuts of depths <= d. The h = 1
  TRANSITION sends u to the multiset of its children's one-level
  data: (v_t mod 9, K - K(v_t), T(v_t) mod 3, kappa(v_t), B_1(v_t),
  eps(v_t)) for unit children (a marker in place of kappa when
  T(v_t) = 0), and (v_t mod 9, K - K(v_t)) for sterile children
  (v_t == 0 (mod 3)), which never branch further. Then:
  (a) AFFINE PULLBACK [proved]: every child datum -- membership
  v_t <= x, the child scale K(v_t), the child's two depth-1
  phase-cut bits, and the child window and class data -- is decided
  by u mod 27, (T, kappa), and finitely many exact affine
  comparisons p 2^i u <= 3^b N + c 2^j with p, c in {1, 3}, b <= 2;
  the additive term c 2^j IS the -1 of the inverse map
  v = (2^m u - 1)/3 made visible. In particular K(v_t) is K - m + 1
  or K - m + 2 (m = eps + 2t), decided by the single cut
  2^(K+2) u <= 3N + 2^(K+2-m).
  (b) ONE-GENERATION DETERMINATION [proved]: the affine state
  sigma_1(u, x) = (u mod 27, T, kappa, A), where A holds 3 affine
  bits per window slot t (the K(v_t) selector of (a) and the two
  pulled-back B_1(v_t) cut bits), determines the exact child
  multiset of the transition -- one level coarser on both towers
  (class mod 27 -> mod 9, parent bucket B_2 -> child buckets B_1) --
  for every odd unit u <= x and every x. FILTRATION GROWTH
  [derived]: pulling the cuts back g generations yields an exact
  generation-g determination whose cuts carry coefficient 3^(b+g)
  and g additional additive terms; the affine filtration is finite
  at every g and grows by one 3-power plus one additive term per
  generation -- one tower acting 3-adically on classes and
  archimedean-affinely on scales. That NO fixed truncation of the
  filtration is transition-stable is CONJECTURED, not proved (named
  open item).
  (c) COARSENING LADDER [measured; exact integer arithmetic, x in
  {10^6, 10^6 + 1234, 2 10^6 + 1}, all odd units 5 <= u <= x with
  T >= 1, 1,167,024 nodes]: the state (u mod 9, T mod 3, one
  depth-1 phase bit) fails at all 36/36 realized states; the state
  (u mod 27, T, kappa, B_2) realizes 1251 states and leaves exactly
  10 colliding states; replacing B_2 by the full pure-lattice
  bucket at depths b <= 3, 4, 5 leaves the SAME 10 states at every
  depth (same (u mod 27, T, kappa) groups and witness pairs; one
  internal-signature nuance: at b <= 3 the group (5, 7, 0) carries
  a third colliding signature that separates at b >= 4); across all
  10 collisions the differing child coordinates are scale, window,
  or bucket data -- ZERO class-coordinate differences; the
  stragglers straddle affine cuts of (a), whose additive 2^j term
  no pure-lattice bucket set expresses. The measured ladder
  supports -- it does not prove -- the conjecture that every state
  built from residues plus a bounded phase summary fails.
  [map: charter map C, named above. All of (a)-(c) is proved and
  run on the +1 side only: the 3n - 1 mirror algebra flips the sign
  of every additive term (cuts p 2^i u <= 3^b N - c 2^j), and no
  mirror derivation or run was performed -- scope note.]
status: proved
tier: 0
depends_on: [L14, L36, L55]
created: 2026-07-23T20:45:00Z
updated: 2026-10-07T19:28:04Z
---

# theory/g2_divergence/c1/L133_boundary_consumption_transitions

[[theory/g2_divergence/c1/_index|..]]

[[theory/g2_divergence/c1/L133_boundary_consumption_transitions/_proof|_proof]]: Proof of L133 (boundary consumption transitions): the four
pullback identities of (a) as integer equivalences through
v = (2^m u - 1)/3; the two-value scale bracket by the 2^m u >= 4
estimate; the determination theorem (b) coordinate by coordinate
from the affine bits; the g-generation filtration growth by
induction on the pullback (with the transition-stability
conjecture kept explicitly open); and the fresh coarsening census
(c) with its straggler anatomy.

[[theory/g2_divergence/c1/L133_boundary_consumption_transitions/evidence/_index|evidence/]]: Machine evidence for L133: exhaustive verification of the affine
pullback identities; per-node reconstruction of the exact child
multiset from sigma_1 alone plus zero cross-range sigma_1
collisions (the determination theorem, exercised); and the full
coarsening census -- 36/36 design-state failure, exactly 10
straggler states of 1251, identical at lattice depths b <= 5 with
the recorded signature nuance and witness pairs, zero
class-coordinate diffs. Exact integers, exhaustive enumeration.

***

**Significance.** This claim is the transition-system face of the
exact-cover program: it asks whether the backward window recursion
becomes an exact self-propagating system when the boundary term and
the size phase are made first-class state, and it answers with a
split verdict that locates the obstruction exactly. Clause (b) is a
genuine exactness theorem -- identities only, zero discarded mass:
one generation of the backward tree is EXACTLY determined by the
finite affine state sigma_1. What fails is not exactness but
FINITENESS: each generation consumes one 3-power on both legs (class
mod 3^(one more); cut coefficient 3^(one more) plus one more additive
term), so the exact system lives on a strictly growing affine
filtration -- pro-finite, never finite-state. The measured ladder (c)
shows the failure of every natural bounded summary is real and
constant in depth, and the anatomy names the missing datum: the
additive -1 of the inverse map, visible as the off-lattice 2^j terms
of the cuts (*) -- value-pinned data that no fixed partition of the
log_2 3 phase circle expresses. This sharpens the boundary-indicator
autopsy of the child-count identity (L36): what difference-inequality
bookkeeping discards is exactly the affine correction data, and it
upgrades the static class-tower obstruction to a dynamical statement.
The exactness currency here is the same minted by the ancestry
decomposition [[theory/g2_divergence/c1/L55_ancestry_first_decomposition/_index|L55]]
(sterile rays never branch, so the transition's sterile children
carry class and scale only), and the window/scale vocabulary is the
anchored-ray family's
[[theory/g2_divergence/c1/L56_anchored_ray_family/_index|L56]] -- the
value-pinned missing datum surfacing here is the transition-system
face of the depth-uniform anchor-control gap that L56(e) states in
counting form.

**Conventions.** The charter map C is named in-statement; children
are backward-tree odd preimages, m = eps + 2t is the branch exponent
of the t-th child, and all comparisons are integer comparisons --
frac and log_2 appear only as notation for exact cut conditions
(3^b 2^K w <= 2^f N and 2^(K+c) w <= 3^b N shapes; log_2 3 is
irrational, so the depth-<= d cut set is finite per d and dense as d
grows). The child-data signature is pinned in-statement (unit
children carry window and phase data; sterile children class and
scale only): the census numbers of (c) are signatures-sensitive, and
this signature is the one the counts certify. The upstream inputs
are the odd-children parametrization and rotation v_{t+1} = 4 v_t + 1
([[theory/g2_divergence/c1/L14_odd_children_rotation/_index|L14]]), the window
membership equivalence v_t <= x iff 2^m u <= N
([[theory/g2_divergence/c1/L36_child_count_identity/_index|L36]]), and the
sterility structure of rays over 3-multiples
([[theory/g2_divergence/c1/L55_ancestry_first_decomposition/_index|L55]]) --
each is also re-derived inline where used, so _proof.md reads
self-contained.

**Honesty.** The clause grades differ and the statement says so:
(a) and (b)'s determination are proved (_proof.md is complete and
self-contained); the filtration-growth direction of (b) is derived
(the pullback shows the generation-(g+1) family SUFFICES -- it does
not prove any fixed truncation fails, and the no-stable-truncation
statement is explicitly a conjecture, the claim's named open item);
(c) is exact machine data on a fixed finite domain, re-run in full by
the page's own evidence, reproducing the census (10/1251 over 1,167,024
nodes, constant at lattice depths b <= 5, zero class-coordinate
diffs) with the recorded witness pairs. One statement clarification
made here: the historical row left the child-data signature implicit;
this statement pins it exactly (sterile children carry class and
scale only), which is the convention the census counts certify. Under
the historical sterile-child convention ((drop, marker) with a sterile
count and no class coordinate) the same T6 control census gives
247/288 -- the on-page figure of the old record, reproduced exactly by
an old-convention recount during the verification pass -- and the
pinned signature strictly refines sterile-child data, so the old
collisions are a subset and 247 <= 257 is forced: the delta is a pure
signature effect, not a data change. The
sign mirror is a scope note, not a claim: nothing beyond the one-line
algebraic transcription is asserted for 3n - 1. Extensions
established later as separate claims -- straggler nonemptiness for
every fixed lattice depth (L152) and the explicit g = 1 -> 2
filtration growth theorem (L163) -- are referred to in the doors as
plain text and are no part of this page's content.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L133 as the exact-cover program's transition-system verdict: one
backward generation is exactly determined by a finite affine state,
and the obstruction is the strictly growing filtration]].

**Standing.** Proved by the self-contained argument in [_proof.md](_proof.md).
Recorded by its author (tier 0). This card describes a fresh-context refutation
review -- the filed statement matched to the registry row verbatim in every
figure and clause grade (the child-data-signature pin confirmed a genuine
clarification, not a repair), every load-bearing step re-derived by hand
(membership, the two-value scale bracket, the (*sel) selector, both B_1
pullbacks, class propagation mod 27 -> mod 9 with rotation, the determination
theorem coordinate by coordinate, and the filtration pullback), both evidence
modes green with the reconstruction provably using sigma_1 components only and
all three mutation probes convicting fast, and an original attack (a
forward-built census with its own keys and scales that reproduces the entire
ladder independently -- 1,167,024 nodes, 36/36, the exact ten straggler groups,
T6 pinned at 257/288, zero sigma_1 collisions, plus a per-node kappa-identity
check -- and the old-convention recount that settles the T6 provenance recorded
in Honesty above) -- that failed to refute the claim. The review's two findings
are folded in: the (a3) display in _proof.md shows the correct halved
shape-form (the affine claim was never at risk; the evidence checks the 6N
form, which is a correct equivalence), and the census harness's straggler-group
constant is named for what it is. The review's forward census is retained
verbatim as the second-route harness under
[[theory/g2_divergence/c1/L133_boundary_consumption_transitions/evidence/verify/_index|evidence/verify/]],
a reviewer leg without a report or grade, so it confers no tier.

## Roadmap

- [ ] The no-stable-truncation conjecture (the named open item) and the
  self-similar presentation of the growing filtration -- the
  [[research/g2_divergence/c1/boundary_consumption_transitions_l133/doors/substitution_presentation/_index|substitution_presentation]]
  door.
- [ ] Census constancy beyond the measured ranges -- the
  [[research/g2_divergence/c1/boundary_consumption_transitions_l133/doors/census_constancy/_index|census_constancy]]
  door (its nonemptiness target has since become L152).
- [ ] The h >= 2 graded family -- the dormant
  [[research/g2_divergence/c1/boundary_consumption_transitions_l133/doors/higher_window_levels/_index|higher_window_levels]]
  door.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader. The review
  described in Standing has none; the reviewer harness retained there is
  a leg, not a report.

**Next:**

1. Run census-constancy target (ii): new ranges and new gradings --
   cheap, every outcome informative, and a proved constancy would be
   a rigidity input for the substitution presentation.
2. Attack the substitution presentation: kill test first (adjacent-x
   witness pairs at generation g + 1), then the exact equality of cut
   families on top of the g = 1 -> 2 rung established as L163.
3. Wake higher_window_levels only when a consumer wants the graded
   exactness (a mod-3^h equidistribution input, or the h-signal for
   census constancy).

## Research

Approaches and exploratory work concerning L133 are collected in
[[research/g2_divergence/c1/boundary_consumption_transitions_l133/_index|its research collection]].
