---
name: research/models_computation/polynomial_trajectory_impossibility_l90/doors/window_system_stress
desc: |
  Dormant door: close the gap between "proved" and
  "machine-stressed" for the claim's own harness — exact
  trajectory-window UNSAT systems (necessary-condition instances
  for small moduli at d = 2 and beyond, with Farkas duals verified
  by an independent checker), the cone/LP corroboration the claim
  page does not ship. The design exists and has been executed
  adversarially; a claim-local re-authoring on the shared harness
  is the open task.
tags: []
sources: []
status: dormant
created: 2026-07-23T18:25:00Z
updated: 2026-09-05T00:54:50Z
---

# research/models_computation/polynomial_trajectory_impossibility_l90/doors/window_system_stress

[[research/models_computation/polynomial_trajectory_impossibility_l90/doors/_index|..]]

***

**Dormant** (the evidence covers the proof's arithmetic
facts; the LP-style stress layer is designed but not filed here).

**The task.** The claim's evidence corroborates the three
load-bearing arithmetic facts, the mirror sign datum, and mutation
controls — it does not exercise the polynomial hypothesis itself
the way [[theory/models_computation/L51_per_residue_affine_impossibility/_index|L51]]'s
evidence exercises the affine one (instance-grid UNSAT with
independently verified Farkas duals). The degree-2 analogue is
well-defined: for each small modulus M and window [N1, N2], the
exact-rational system "t(n) = P_(n mod M)(n) with deg <= 2, t
nonnegative on the window, t decreasing across every odd (n >= 3)
and even segment inside the window" is a finite linear system in
the coefficients; UNSAT with a decrement-only Farkas dual,
re-verified by an independent checker, machine-stresses the claim
at that (M, d).

**What exists.** An adversarial execution of exactly this design
(28 window systems over a modulus grid at d = 2, all UNSAT,
dec-only duals independently re-verified, SAT-branch capability
demonstrated on relaxed systems) — corroborate-not-prove, since
windows are necessary conditions only. The
[[theory/models_computation/L51_per_residue_affine_impossibility/_index|L51]]
evidence already ships the d = 1 grid on the shared harness,
including the mirror systems; its util/lp machinery lifts to
d = 2 by widening the coefficient vector per residue from
(lambda_r, c_r) to (a_r, b_r, c_r).

**A push on this door** files the d = 2 (and small-d) grid as an
additional evidence leg on this claim — or as a shared harness
extension both this page and the affine page consume — with the
same certificate discipline: every UNSAT ships a dual verified by
an independent checker against independently rebuilt rows; a
solver bug surfaces as a failed certificate, never a silent wrong
verdict.
