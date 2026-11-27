---
name: theory/g0_cycles/L5_real_relaxation_barrier
desc: |
  L5 (real-relaxation barrier): for every floor B >= 1, infinitely
  many pairs (n, k) with 2^n > 3^k admit reals x_j >= B satisfying
  the cycle product identity exactly (equal x_j at every sufficiently
  large upper convergent of log_2 3 work). Hence exclusion arguments
  built solely from the identity over R, a floor, and true
  Archimedean size bounds cannot be uniform in k: uniform exclusion
  must consume integrality, orbit-realizability, or the positional
  structure of rho. Proved; map: shortcut T.
tags: []
sources: []
id: L5
statement: |
  For the shortcut map T (whose positive cycles satisfy the product
  identity of L3): for every real floor B >= 1 there are infinitely
  many pairs (n, k) of positive integers with 2^n > 3^k admitting
  real numbers x_1, ..., x_k >= B with prod_{j=1}^{k}
  (1 + 1/(3 x_j)) = 2^n / 3^k. One may take x_1 = ... = x_k, and
  every sufficiently large upper continued-fraction convergent n/k
  of log_2 3 works. Consequence: no exclusion argument built solely
  from the cycle identity over R, the floor x_j >= B, and any family
  of TRUE Archimedean lower bounds (|2^n 3^{-k} - 1| >= f(k) or
  |n log 2 - k log 3| >= g(k), Baker-type or hypothetical) can rule
  out cycles uniformly in k; uniform exclusion must consume
  integrality/divisibility ((2^n - 3^k) | rho), orbit-realizability,
  or the positional structure of rho. Position-using arguments are
  NOT barred. [map: shortcut T]
status: proved
tier: 0
lean: Collatz.L5.claim
depends_on:
  - L2
  - L3
created: 2026-07-23T17:10:00Z
updated: 2026-11-06T20:43:05Z
---

# theory/g0_cycles/L5_real_relaxation_barrier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L5_real_relaxation_barrier/_proof|_proof]]: Proof of L5: irrationality of log_2 3, upper convergents, the
equal-elements real witness, the floor bound, and the barrier
consequences with the exact list of relaxed constraints.

[[theory/g0_cycles/L5_real_relaxation_barrier/evidence/_index|evidence/]]: Machine evidence for L5: certified upper-convergent enumeration,
exact witness inequalities at small floors, the certified
witness condition at the 2^71 floor, and floor/sign controls.
Run: python main.py [--quick].

***

**Significance.** This is the mechanism-shaping result of the cycle area:
it says where a uniform-in-m (equivalently uniform-in-k) cycle exclusion
cannot live, and therefore where the hunt must go. An effective uniform
lower bound on |2^n − 3^k| — the "missing inequality" as naively stated —
cannot by itself close the cycles problem, however strong: at the witness
pairs it is a true statement co-existing with a real solution above any
floor. Candidate mechanisms that never touch integrality (pure counting,
pure size) are dead on arrival. This is consistent with how the per-m
frontier actually works — the per-m machinery consumes 2-adic
realizability (a block of b consecutive odd steps forces
x ≡ −1 mod 2^b) and denominator integrality, exactly the constraints the
relaxation drops.

**What exactly is relaxed.** A genuine positive T-cycle with k odd steps
yields odd *integers* x_1, ..., x_k ≥ any verification floor satisfying
the product identity ([[theory/g0_cycles/L3_cycle_product_identity/_index|L3]]
(i)), an algebraic consequence of the cycle equation
([[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]]). The barrier
exhibits *real* solutions of that identity above any floor. Dropped: (a)
integrality of the x_j; (b) orbit-realizability (the x_j being actual odd
elements of a T-orbit, equivalently the divisibility
(2^n − 3^k) | rho(v) with parity consistency); (c) the admissible
positions q_i inside rho. Elementary and folklore-adjacent in substance
("counting and size arguments cannot alone kill cycles"), recorded
because it shapes the search and because downstream analyses consume the
exact statement — the discipline that every exclusion candidate names its
integrality input first traces here.

**Downstream confirmations.** The barrier's negative prediction has been
confirmed layer by layer in the uniform-in-m analyses: the identity layer
and the joint 2-adic-positional layer are each separately profile-blind,
and the published per-m input family is simultaneously satisfiable by
explicit integer witnesses for every m ≥ 92 at the published floor
X_0 = 695·2^60 that L136 fixes (L116, L117, L118, and L136 — the SdW
ceiling anatomy, rotation-identity catalog, joint local blindness, and Q7
ladder anatomy). The residual quantitative profile at the witnesses
(equal elements of size ≈ k/(3·margin), enormous and flat) is the
calibration curve against which genuine integer near-misses are measured.
One concrete interlock ties the barrier to the K-threshold mechanism of
[[theory/g0_cycles/L4_conditional_cycle_length_floor/_index|L4]]: the first
upper convergent of log_2 3 carrying a 2^71-floor witness is exactly
k = 137528045312 ≈ 1.375·10^11 — the same convergent denominator that
sets Corollary 29's K-threshold — so the K-threshold rung and the first
real-witness rung coincide at the 2^71 floor. The coincidence is not a leg
of `evidence/main.py`, whose 2^71 leg certifies a witness at the first
upper convergent with k ≥ 6·2^71.

**How to verify.** [_proof.md](_proof.md) is a complete elementary argument
(four steps on classical continued-fraction facts). `evidence/main.py`
enumerates upper convergents of log_2 3 from a certified enclosure,
verifies the exact witness inequality at small floors in exact rational
arithmetic, certifies the witness condition at the 2^71 floor for an
explicit convergent with k ≥ 6·2^71, and runs floor and sign controls
(the floor genuinely binds; lower convergents admit no positive real
solution). Runtime a few seconds.

**Standing.** Proved by the self-contained argument in [_proof.md](_proof.md),
with green machine evidence. The barrier excludes nothing itself — for the 3x−1
cousins the analogous relaxation is also satisfiable, and cousins do have
cycles, so there is no proves-too-much exposure. Two doors record the approaches
shaped by the barrier: the full-orbit-chain sharpening (open) and the
S-unit/subspace recast of the cycle equation (walled). The declaration named in
the `lean:` field, `Collatz.L5.claim`, exists in the Lean corpus and passes the
axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide); it carries L3's product identity as a conjunct, through L3's
Lean proof. No `Fidelity.lean` pins and no independent whole-statement fidelity
audit of that declaration are retained. Author-recorded (tier 0): no
independent verification record (revision, scope, verdict) is retained under
`evidence/verify/`; the standing rests on the proof and evidence named here.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim as the foundation stratum's barrier: the proof that no
argument blind to integrality can close the cycle question, which
shapes where every downstream hunt must go]].

## Roadmap

- [x] The barrier proved elementary and self-contained, with the proves-too-much
  exposure checked against the 3x−1 cousins.
- [ ] Tier 1: an independent fresh-context refutation review under the
  verification contract, with its report (subject revision, paths, verdict) and
  a distinct grader's grade retained under `evidence/verify/`.
- [x] Downstream confirmations recorded layer by layer (L116, L117,
  L118, L136); the K-threshold/first-witness rung coincidence at
  k = 137528045312 recorded (not a leg of `evidence/main.py`).
- [x] The S-unit/subspace recast walled by prose judgment — the unknown minimum
  is neither an S-unit nor a fixed coefficient, and counting cannot reach
  emptiness:
  [[research/g0_cycles/real_relaxation_barrier_l5/doors/s_unit_subspace_recast/_index|s_unit_subspace_recast]].
- [ ] Extend the barrier to full real orbit chains — prescribed parity word, all
  rotations above the floor:
  [[research/g0_cycles/real_relaxation_barrier_l5/doors/full_orbit_chain_sharpening/_index|full_orbit_chain_sharpening]].

**Next:**

1. The full-orbit-chain question at generic tight rungs
   (partial-quotient spikes): either outcome is progress — a proved
   extension of the barrier, or a rotation dip that is itself a new
   exclusion mechanism. The dip branch is closed at record rungs by
   the proved L86 octave law.
2. Land the drafted banded-barrier consumer statement in an actual
   chain, per the open door's record.

## Research

Approaches and exploratory work concerning L5 are collected in
[[research/g0_cycles/real_relaxation_barrier_l5/_index|its research collection]].
