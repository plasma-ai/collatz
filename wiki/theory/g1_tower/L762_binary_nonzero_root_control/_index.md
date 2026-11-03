---
name: theory/g1_tower/L762_binary_nonzero_root_control
desc: |
  A proper binary-prefix row has a nonzero common root modulo 17
  that is hit by an actual dyadic evaluation point.
tags: []
sources: []
id: L762
statement: |
  For 0<=i<63 let b_i be 1 when i modulo 24 is less than 11
  and 0 otherwise, except that b_32=0. Put c_0=1,
  c_(i+1)=2^b_i c_i, and H=sum_(i<64)c_i z^i.
  The rational row space of pairs (P,Q) of degrees at most
  (31,32) with QH-P divisible by z^64 is one-dimensional.
  Let (P,Q) be its primitive integer row with Q(0)>0.
  Then deg P=31, deg Q=32, the pair has coefficient height
  between 2^116 and 2^117, Q(0)=4 modulo 17, and the monic
  gcd of P and Q over F_17 is z+5. The resultant is nonzero
  and has 17-adic valuation one. At d=21, a=31, D=3^d,
  x=2^a, q=x/D, one has a=floor(d log_2 3)-2 and
  q=12 modulo 17. After factors 2 and 3 are removed, the
  gcd of the homogeneous evaluations D^31 P(q), D^32 Q(q)
  is exactly 17. Consequently any integer polynomial identity
  UP+VQ=m z^s with m nonzero and s>=0 has 17 dividing m.
  This is a finite short-contact control, not a lower bound
  exceeding the logarithmic-window correction price.
status: proved
tier: 0
lean: Collatz.L762.claim
depends_on: []
created: 2026-10-20T21:31:09Z
updated: 2026-10-20T21:31:09Z
---

# theory/g1_tower/L762_binary_nonzero_root_control

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L762_binary_nonzero_root_control/_proof|_proof]]: Exact finite linear algebra constructs the proper row; evaluation
at its nonzero modular common root forces a factor in every certificate.

***

**Area frame.** This tests the arithmetic alternative in
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/_index|evaluated
residual selection]].

## Significance

Odd resultant factors need not come only from the root zero
modulo that prime. The phenomenon persists for a proper row
and can occur at an actual dyadic point. The displayed word
differs in just one bit from a two-run periodic word.

The result does not refute a useful bound on surviving factors,
the arithmetic-or-literal alternative, or any uniform selector.
Its evaluated row has positive quotient in the retained test.

## How to verify

Read [_proof.md](_proof.md) and run the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/finite_defect/evidence/_index|exact
evidence]]. It reconstructs the unique row from the specified
bits and rechecks its contact independently of the nullspace
routine's output.

## Current standing

Proved, tier 0: an author-recorded finite result by Plasma AI.
The exact finite linear algebra and evaluations are the
computational part of the proof. The declaration named in the
`lean:` field, `Collatz.L762.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no
sorry, no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so
the card stays author-recorded (tier 0). No independent tier is
claimed.

## Roadmap

- [ ] Bound the surviving factors at the required growing-window
      scale, or use a separately proved literal exit.
