---
name: theory/g0_cycles/L118_joint_local_blindness
desc: |
  L118 (joint local blindness): the joint local system of a circuit
  pattern -- all m run conditions, gap coordinates, interior descent
  exactness, trailing run >= e_m, no closure -- is exactly the
  parity-word cylinder, one congruence class mod 2^n and nothing
  more; every circuit pattern, ascending towers included, is
  realized as an integer orbit segment at every scale; spread bounds
  fail even m-dependently. The local layers couple only through the
  closure divisibility D | rho. Proved; map: T.
tags: []
sources: []
id: L118
statement: |
  Joint-local blindness (shortcut map T(x) = (3x+1)/2 for odd x,
  x/2 for even; 2-adic-positional layer; honest negative). Let a
  circuit pattern of order m be w = (k_1, e_1, ..., k_m, e_m) with
  all k_i, e_i >= 1 and parity word 1^{k_1} 0^{e_1} ... 1^{k_m}
  0^{e_m} of length n(w) = sum_i (k_i + e_i), and let the joint
  local system J(w) on an odd start x_0 be the conjunction, over
  ALL i = 1..m simultaneously and with no cyclic closure, of the
  run conditions v_2(z_i + 1) = k_i at the run starts z_i and the
  gap coordinates z_{i+1} = (3^{k_i} u_i - 1) / 2^{e_i} with
  interior descent exactness v_2(3^{k_i} u_i - 1) = e_i for i < m
  and trailing v_2(3^{k_m} u_m - 1) >= e_m, where
  u_i := (z_i + 1) / 2^{k_i}. Then: (A) for every N >= 1 the first
  N parities under T depend on x_0 through x_0 mod 2^N only, the
  induced map from residue classes mod 2^N to length-N parity words
  is a bijection, and J(w) is EXACTLY the parity-word cylinder of w
  -- one congruence class c(w) mod 2^{n(w)} and nothing more (the
  jointness of the m run conditions is syntactic, not semantic).
  The all-equality variant of J(w) (descent exactness imposed on
  the trailing run too) is NOT the cylinder but a strict one-bit
  refinement of it -- one class mod 2^{n(w)+1}; the extra bit pins
  a parity outside the word and is profile-irrelevant. (B) Every
  circuit pattern -- in particular every delta-geometric ascending
  tower -- is realized as an integer orbit segment at every scale:
  the realizers are exactly the positive members of the class c(w)
  mod 2^{n(w)}, an infinite arithmetic progression, and as x_0
  grows through the class the run-start ratios z_{i+1}/z_i converge
  to the word drift ratios 3^{k_i} 2^{-(k_i + e_i)}. Hence no
  function of the joint local data -- run conditions at all m
  starts, gap coordinates, descent exactness, in any combination,
  without cyclic closure -- bounds the realizable minima spread
  below the drift spread of the pattern, and m-dependent bounds
  fail too: for each fixed m >= 2 the supremum of realizable drift
  spreads is infinite. (C) Layer map: the Archimedean layer (L5), the identity
  layer, and the 2-adic-positional layer (this claim) are each
  separately profile-blind; the layers couple only through the
  closure divisibility D(w) | rho(w) of the cycle equation, so any
  profile constraint must consume the closure congruence together
  with the size window. [map: T]
status: proved
tier: 1
depends_on:
  - L5
  - L117
created: 2026-07-23T16:50:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L118_joint_local_blindness

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L118_joint_local_blindness/_proof|_proof]]: Proof of L118: the orbit affine formula and the class-to-word
bijection (part A(i)), the cylinder normal form of the joint
local system with the one-bit refinement boundary (part A(ii)),
segment realization at every scale with ratio convergence and the
m-dependent failure of spread bounds (part B), and the layer-map
consequence (part C).

[[theory/g0_cycles/L118_joint_local_blindness/evidence/_index|evidence/]]: Machine evidence for L118: exhaustive class-to-word bijection and
joint-system == cylinder equivalence on full residue windows, the
one-bit refinement boundary with the x = 5 witness, tower
realization at three consecutive scales plus a ~2^40-fold scale
with ratio convergence, m-dependent drift-spread unboundedness,
and sign-uniformity (cousin cycles, negative-start realizer).

***

**Significance.** This is the closing negative of the local layer:
the hope that the m run conditions of a circuit pattern, imposed
jointly with the gap coordinates and descent exactness, might
constrain which minima profiles are realizable -- and thereby feed
the flat-ceiling corollary of
[[theory/g0_cycles/L116_sdw_ceiling_anatomy/_index|L116]] a spread bound
that would collapse the ceiling family from exponential in m to
m log m. The claim proves the opposite, exactly: the joint system is
one congruence class mod 2^{n(w)} and nothing more, so it carries
precisely the information of the parity word and none about
integer-scale profile shape. Every profile shape, including every
geometrically ascending tower, is realized by integer orbit segments
at every scale. The negative is sharp in m as well: even allowing
the bound to depend on the order m, no spread bound exists for any
fixed m >= 2.

**The one-bit boundary (model-class transport).** The statement's
refinement clause is a genuine boundary fact, easy to transport
across incorrectly: imposing descent exactness on the trailing run
as well does not reproduce the cylinder -- it pins the first parity
beyond the word and cuts the class in half (one class mod
2^{n(w)+1}). The smallest witness is x = 5, which realizes the word
10 while v_2(3 * 3 - 1) = 3 exceeds the trailing gap 1. An
equivalence between the all-equality system and the cylinder is
therefore false as stated, and any argument routing profile
information through it inherits the error. The extra bit is
profile-irrelevant -- which step indices open runs, and every
conclusion of parts (B) and (C), are unchanged under either reading
-- so the blindness verdict survives on both sides of the boundary.

**Layer map (what remains for a profile constraint).** Three local layers are
now each separately blind: the Archimedean layer -- the real relaxation of the
cycle equation is satisfiable at every scale with flat profiles
([[theory/g0_cycles/L5_real_relaxation_barrier/_index|L5, the real-relaxation
barrier]]) -- the identity layer -- the rotation identity catalog holds
word-universally ([[theory/g0_cycles/L117_rotation_identity_catalog/_index|L117]],
whose joint-local door this claim walls) -- and the 2-adic-positional layer
(this claim). The layers couple only through the closure divisibility
D(w) | rho(w), which selects the one forced rational solution out of the
cylinder and demands it be a positive integer inside the size window. A profile
constraint, if one exists in this frame, must relate the 2-adic address c(w) to
the Archimedean magnitude of rho(w)/D(w) across that single congruence -- the
residual object recorded on the open door
[[research/g0_cycles/joint_local_blindness_l118/doors/closure_coupled_profile_constraint/_index|closure_coupled_profile_constraint]].

**Scope.** Parts (A) and (B) are theorems for all circuit patterns
and all orders m -- realizability statements, proved by induction
and algebra; the machine checks are illustrations, not the proof.
Part (C) is the layer-map consequence: it consumes L5 for the
Archimedean layer and part (B) of
[[theory/g0_cycles/L117_rotation_identity_catalog/_index|L117]] for the
identity layer. The stronger claim that every real-relaxation
profile shape is a limit of integer segment profiles is neither
needed nor asserted (it would additionally require density of
{k log_2(3/2) - e : k, e >= 1} in R). All three parts are
sign-uniform: the class-to-word bijection is sign-agnostic, and
realizers exist on both signs (the negative-side integer cycles
realize their own words); sign enters only in the residual object,
through positivity of the forced solution.

**Cross-area alias.** Part (A)'s class-to-word bijection is an object
other areas hold under their own names:
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30's level-k
Terras bijection (clause (ii) of the golden-mean chart)]] and, refined
by an endpoint congruence mod 2^d,
[[theory/wall/wallb/d2_d3/L199_depth_budget_law/_index|L199's window bijection
(class mod 2^(k+d) = length-k parity word plus endpoint class,
bijectively)]] -- the refined form being the 2-adic mixing recorded as
the route on
[[research/wall/wallb/d2_d3/s3_confrontation_l203/doors/general_km_connectivity/_index|L203's
general_km_connectivity door]] for extending its pure-gamma closure
past the committed digraph grid. In Syracuse-word parametrization the
same realization law is
[[theory/g2_divergence/L543_depth_mantissa_factorization/_index|L543's
realizer-class clauses (d)/(e) (tier 0, warrant outside the tree):
exact-word realizers with an arrival class mod 2^l occupy one class
mod 2^(E+l)]] -- the g2 DEEP supply chain's form, which this bijection
(or L199's refinement) could re-base in-tree.

**How to verify.** [_proof.md](_proof.md) derives the orbit affine
formula, the bijection, the cylinder normal form, and the
realization lemma from the map alone. `evidence/main.py`
re-verifies the load-bearing content exhaustively at small scale
and constructively at large scale: the class-to-word bijection
(exhaustive, all moduli through 2^12), the equivalence of the joint
system with the cylinder (exhaustive over full residue windows for
a family of circuit patterns), the one-bit refinement boundary
(exhaustive, plus the x = 5 witness), tower realization at three
consecutive scales with ascending minima and ratio convergence, the
m-dependent unboundedness of drift spreads, and sign-uniformity.
Exact arithmetic only; runtime is seconds.

**Standing.** Proved. Holding at tier 1: an independent
fresh-context refutation review -- the cylinder bijection
reproduced by direct T simulation for N = 1..12, an independently
written J(w) walker on random patterns, the m = 1 boundary, and a
per-word spread probe over 429 realizers (which tightened the
(iii) wording) -- failed to refute the claim. The negative is honest and
total for the joint local layer: no profile or spread constraint can come
from run conditions, gap coordinates, and descent exactness without
closure, at any fixed order m or uniformly. Progress on profile
constraints must consume the closure congruence plus the size
window, per the layer map above. No record of that verification (revision,
scope, verdict) is retained in this repository; the tier rests on this card's
assertion until a record is filed under `evidence/verify/` or the tier is
revised.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim as the ladder-anatomy stratum's closing negative: the joint
local system is exactly one parity cylinder, so the local layers
couple only through the closure divisibility]].

## Roadmap

- [x] Parts A-C proved; the negative is honest and total for the
  joint local layer, sharp even m-dependently.
- [x] Tier 1: an independent fresh-context refutation review
  survived (the per-word spread probe tightened the (iii) wording).
- [x] Evidence green: exhaustive class-to-word bijection and
  joint-system == cylinder equivalence at small moduli,
  constructive tower realization at large scale, exact arithmetic.
- [ ]
  [[research/g0_cycles/joint_local_blindness_l118/doors/closure_coupled_profile_constraint/_index|closure_coupled_profile_constraint]]
  -- the residual object: couple the cylinder class c(w), a 2-adic address, to
  the Archimedean size of the forced solution across the single congruence
  D | rho plus the size window.

**Next:**

1. Work the closure-coupled door: relate c(w) mod 2^{n(w)} to the
   magnitude of rho(w)/D(w) -- the one coupling the layer map
   leaves, and the route L116's tower kill must consume.

## Research

Approaches and exploratory work concerning L118 are collected in
[[research/g0_cycles/joint_local_blindness_l118/_index|its research collection]].
