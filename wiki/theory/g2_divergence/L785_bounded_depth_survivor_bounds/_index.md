---
name: theory/g2_divergence/L785_bounded_depth_survivor_bounds
desc: |
  Bounded trailing-one depth gives a parity-prefix occupancy bound and
  finite reciprocal mass for the entire survivor set. A separate exact
  carry telescope gives the Kummer-gauge Cesaro bound. Neither bound
  forces positional saturation or excludes bounded-depth divergence.
tags: []
sources: []
id: L785
statement: |
  Let T(x)=(3x+1)/2 for odd positive integers x and T(x)=x/2 for
  even positive integers x. Fix an integer B>=1. Let S_B be the set
  of odd positive integers m for which every odd point on the forward
  T-orbit of m has t(x)=v_2(x+1)<=B. Let F_B(j) count binary words
  of length j containing no run of B+1 ones, with F_B(0)=1.
  (a) For every integer j>=0,
  |S_B intersect [2^j,2^(j+1))|<=F_B(j). Consequently
  sum_(m in S_B) 1/m <= sum_(j>=0) F_B(j)/2^j = 2^(B+2)-2.
  (b) If x_0,x_1,... are successive odd points of any positive
  T-orbit and t_i=v_2(x_i+1)<=B for all i, and c_i counts the
  binary carries by column in 2x_i+(x_i+1), then
  limsup_(n->infinity) n^(-1) sum_(i<n)(s_2(x_i)-c_i)
  <= B-log_2(4/3) < B-83/200.
  (c) If in addition the T-orbit diverges to infinity, then for
  every tail base r>=0 and every real W, only finitely many N>=1
  satisfy 3^(O_r(N))<=2^(N+W), where O_r(N) counts odd steps in
  the length-N T-prefix starting at T^r(x_0).
  No recurrence of positional saturation, SAT/DRS alternative or
  exclusion of a divergent orbit is asserted. [map: shortcut T]
status: proved
tier: 0
lean: Collatz.L785.claim
depends_on: []
created: 2026-10-20T19:53:00Z
updated: 2026-10-20T20:03:35Z
---

# theory/g2_divergence/L785_bounded_depth_survivor_bounds

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L785_bounded_depth_survivor_bounds/_proof|_proof]]: Parity-cylinder injection proves occupancy and total reciprocal mass;
the Kummer telescope and the Syracuse growth bound prove the Cesaro
estimate; finite reciprocal mass gives eventual supercriticality on
every divergent tail.

[[theory/g2_divergence/L785_bounded_depth_survivor_bounds/evidence/_index|evidence/]]: Exact parity-cylinder, avoidance-count, generating-function and carry
telescope controls for L785. Finite checks do not decide membership in
the infinite survivor set or prove divergence exclusion.

***

## Significance

Parity-prefix pinning supplies the occupancy and reciprocal-mass fragments
posed in [[theory/g2_divergence/L542_bounded_depth_occupancy_split/_index|L542(a),(b)]].
The cap here is stronger: it bounds the entire survivor set, not just the
distinct odd values on one orbit, and uses `F_B(j)` rather than `F_B(j+1)`.
Since `2^(B+2)-2 < 2^(B+3)-6` for `B>=1`, it implies the strict mass
bound posed there. The Kummer telescope supplies the scalar Cesaro
inequality posed in [[theory/g2_divergence/L541_saturation_ledger_and_dfa/_index|L541(b)]].
These are new proofs of those fragments; neither older card is consumed.

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/_index|global
CARRY interface]] uses the bounds to separate scalar control from the open
dynamical assertion. Finite reciprocal mass and an upper Cesaro bound do
not force frequent visits to a specified language. No density upgrade or
bounded-depth branch exclusion follows here.

## Proof

The [[theory/g2_divergence/L785_bounded_depth_survivor_bounds/_proof|proof]]
uses elementary parity congruences, a finite-language generating function,
the binary carry identity and the exact multiplicative orbit formula.
It assumes no general reciprocal-sum theorem or outside result.

## Scope and sign-site

The ceiling is one fixed `B` over the whole future orbit. A depth bound
only at selected anchors does not imply it. For an eventual ceiling the
claim applies to the corresponding tail. The positive `+1` determines
both the trailing-one depth and the multiplicative correction factor.
The claim does not identify the unspecified positional-saturation
predicate in L541, prove its recurrence, or establish the DRS alternative
in L542.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L785_bounded_depth_survivor_bounds/evidence/main.py
```

The [[theory/g2_divergence/L785_bounded_depth_survivor_bounds/evidence/_index|finite
checks]] compare literal parity prefixes with residue pinning and the
avoidance count, and compare the Kummer formula with columnwise carries.
The universal assertions rest on the written proof, not the finite checks.

## Current standing

Proved, tier 0: author-recorded by Plasma AI. The declaration named in
the `lean:` field, `Collatz.L785.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, and no
independent review or failure-mode exclusion is asserted, so the card
stays author-recorded (tier 0).

## Roadmap

The next needed implication belongs to the linked CARRY sketch: derive
recurrent, explicitly defined consumable configurations from the actual
bounded-depth divergent orbit. The scalar estimates here alone do not
supply that implication.
