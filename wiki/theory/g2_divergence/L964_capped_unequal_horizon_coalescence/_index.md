---
name: theory/g2_divergence/L964_capped_unequal_horizon_coalescence
desc: |
  For every depth cap B>=2, compatible congruences construct
  infinitely many actual positive coalescences with a smaller start
  and a longer capped prefix. The selected classes supply no
  recurrence on an arbitrary capped divergent orbit.
tags: []
sources: []
id: L964
statement: |
  Let T(x)=(3x+1)/2 for odd positive x and T(x)=x/2 for even x.
  Fix integers B>=2, r>=1 and S>=B+1. Put a=3^B-2^B,
  d=3^B-2^(B+1), H=(B+1)r, K=Br, e=2*3^(K-1), and
  h=a(2^e-1)/3^K. Choose an integer j>=1 with
  3^(Bj)>2^(e+(B+1)j); j=6e is always sufficient. The three
  congruences U=0 mod 2^S, 2^H U=a mod d and
  2^e U=h mod 3^(Bj) have one class of integer solutions modulo
  d*2^S*3^(Bj), with the congruence modulo one vacuous. There are
  arbitrarily large positive such U with A=(2^e U-h)/3^(Bj)>=1.
  For every such U define n=(2^H U-a)/d, y=(3^K U-a)/d, and
  m=(2^((B+1)(r+j))*A-a)/d. These are positive integers with
  1<m<n. The actual parity words from n to y and from m to y
  are respectively (1^B0)^r and (1^B0)^(r+j)0^e. Every vertex
  on both finite paths, including y, has v_2(x+1)<=B, and
  T^H(n)=T^((B+1)(r+j)+e)(m)=y. For fixed parameters the
  resulting n form an infinite tail of one arithmetic progression
  with step 2^(H+S)*3^(Bj). In particular this constructs smaller
  positive capped predecessors with a longer horizon for every B,
  but does not assert such a predecessor for every positive start
  or for an arbitrary capped divergent orbit. [map: shortcut T]
status: proved
tier: 0
lean: Collatz.L964.claim
depends_on: []
created: 2026-10-21T20:38:45Z
updated: 2026-11-05T19:35:16Z
---

# theory/g2_divergence/L964_capped_unequal_horizon_coalescence

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L964_capped_unequal_horizon_coalescence/_proof|_proof]]: A shifted maximal-run map, three compatible congruences and a
strict gain inequality give actual capped coalescence paths with
a smaller positive start at a longer horizon.

[[theory/g2_divergence/L964_capped_unequal_horizon_coalescence/evidence/_index|evidence/]]: Six exact parameter controls construct twelve positive coalescences
and replay both full capped paths; damaged integer, gain, parity
and positive-boundary conditions are rejected.

***

This supplies actual positive integral points for the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/unequal_coalescence/_index|unequal-time
SAT coalescence construction]]. It simultaneously checks the smaller
start, the common endpoint and every depth guard. A rational affine
intersection alone would not supply these properties.

The [proof](_proof.md) is elementary. A shifted coordinate makes a
maximal odd-run block multiplicative. Three coprime congruences then
select an integer point, and a strict gain inequality makes its
longer predecessor smaller. No external theorem or project claim is
a premise.

## Standing

Proved, tier 0: author-recorded by Plasma AI. The declaration named
in the `lean:` field, `Collatz.L964.claim`, exists in the Lean corpus
and passes the axiom audit (propext, Classical.choice, Quot.sound; no
sorry, no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
card stays author-recorded (tier 0). Exact finite controls
reconstruct both actual paths, including their endpoints. The uniform
statement rests on the proof, not extrapolation of those controls.
No bounded-depth divergent case, growth case, or nontrivial cycle is
excluded. The construction does not show that a least hypothetical
capped divergent seed belongs to one of its selected progressions.

## How to verify

Read the proof, especially divisibility by both d and powers of
three, positivity, and the exact odd-run depth. From the repository
root run
`uv run --no-sync python wiki/theory/g2_divergence/L964_capped_unequal_horizon_coalescence/evidence/main.py`.

## Roadmap

No gap remains in the stated construction. Its
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/unequal_coalescence/_index|SAT
consumer]] still needs a suitable endpoint on one fixed hypothetical
capped divergent orbit, a selected congruence there, and contraction
below that orbit's least starting integer. The construction proves
none of that arrival statement.
