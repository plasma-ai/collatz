---
name: research/models_computation/polynomial_trajectory_impossibility_l90/doors/refute_the_impossibility
desc: |
  Walled door: the adversarial program against L90 — an existence
  attack (any per-residue-polynomial measure witness refutes
  outright), independent step-by-step re-derivation with symbolic
  chain verification, exact-rational trajectory-window systems
  (reported UNSAT with independently re-verified Farkas duals; no
  record retained), the D' mirror-chain falsifier, and an
  independent segment-fact census.
  Walled by the filed proof and the evidence legs; the sharpest
  probes are recorded here so a future attacker starts warm.
tags: []
sources: []
status: walled
created: 2026-07-23T18:25:00Z
updated: 2026-10-07T22:34:40Z
---

# research/models_computation/polynomial_trajectory_impossibility_l90/doors/refute_the_impossibility

[[research/models_computation/polynomial_trajectory_impossibility_l90/doors/_index|..]]

***

**Walled** (by the proof on
[[theory/models_computation/L90_polynomial_trajectory_impossibility/_proof|_proof]]
and the evidence legs; every attack design below has a live
falsification surface).

**The existence attack.** The claim is universally quantified over
measures, so a single witness kills it: exhibit a termination
measure for D, values in Q_{>=0}, whose encoding trajectory is
eventually per-residue polynomial for SOME (d, M). Sharpest known
form: fix a small modulus M and degree d = 2, write the
necessary-condition system "t is nonnegative on a window, t
decreases across every odd (n >= 3) and even segment in the
window, t(n) = P_(n mod M)(n) exactly" over exact rationals, and
hand it to an LP with a SAT-branch that returns explicit
coefficient vectors re-checked by direct polynomial evaluation. A
design of this shape has been run at scale (28 window systems over
a modulus grid at d = 2, all UNSAT with decrement-only Farkas
duals re-verified by an independent checker against independently
rebuilt rows; SAT-branch capability demonstrated on relaxed
systems), but no record of that run is retained in this repository,
and a retained run would corroborate, not prove, since windows are
necessary conditions only. Any SAT hit on a sound window system
refutes the claim outright.

**Independent re-derivation.** The proof decomposes into
checkable steps with no hidden appeals: re-derive Steps -1 through
Endgame from the statement alone. The load-bearing points to
stress: the Step 3 dichotomy (the equal-degree branch must
genuinely contradict lambda+ minimality — check that rho_K's
container is good and of degree e*), the Step F flood (the
group-theoretic closure must cover EVERY unit, not just a coset),
and the K3' consumption ledger (exactly the two segment-level
facts plus the well-foundedness substitute for Step -1 — nothing
per-step). Chain identity verifiable symbolically: n_i(m) as
affine forms in m with T applied in closed form, any K.

**The definition-order probe.** The Pass machinery defines e* and
the lambda extrema over GOOD classes; goodness is classwise only
once 3 divides the modulus. An attack that instantiates the
statement at v_3(M) = 0 and asks where e* is first well defined
finds the preliminary refinement M -> lcm(2, 3, M) doing
load-bearing work — it must precede all definitions, and every
extremum comparison must route through container classes in the
inheritance direction only. Any variant of the proof that defines
the extrema before the refinement is circular; the filed proof
puts the refinement first (Step 1).

**The mirror falsifier.** Run every step on the 3n-1 rig D' of
[[theory/models_computation/L42_cousin_kill_rig/_index|L42]]. Soundness
demands the steps derive nothing FALSE there (D' has immortal
encodings, so the mirrored statement is vacuous-compatible): the
chain families move to the +1 AP and the flood closes mutatis
mutandis. The evidence pins the datum: fact 4 propagates the +1
chain under T' and breaks the -1 chain under T' at the first step;
fact 1 propagates the -1 chain under T, and mutation control 5(a)
breaks the +1 chain under T at the first step. A
proof variant whose steps go through on D' WITHOUT the AP swap is
sign-blind and therefore wrong somewhere.

**The census probe.** The proof consumes
[[theory/models_computation/L17_tag_system_equivalence/_index|L17]]'s
segment inventories
wholesale; an independent tag stepper re-deriving the segment
facts (a^n -> a^(T(n)) in the inventoried step counts,
first-pure-a re-entry, pre-step lengths >= 2) over a large range
of n, plus Step-0 halving runs, checks the consumed interface
rather than assuming it. A census of this shape has been run to
n = 3000 and k <= 12 independently of the author harness; no
record of it is retained in this repository.
