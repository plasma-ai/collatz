---
name: theory/g2_divergence/L1011_full_tape_primitive_seed_hankel
title: Full-tape primitive seed-Hankel forms
desc: |
  L1011: full parity tapes admit primitive seed-Hankel forms with exact
  content-adjusted divisibility. A fixed positive divergent integer seed
  gives unbounded nonvanishing; the required height estimate stays open.
tags: []
sources: []
id: L1011
statement: |
  Let x_t=T^t(n) for the shortcut 3x+1 map and one fixed positive
  integer n, with parity omega_t, odd count O_t=sum_(j<t)omega_j,
  and depth d_t=v_2(x_t+1). Set b_t=3^(-O_t), c_t=(1-omega_t)b_t,
  h_t(Z)=Z+sum_(j<t)2^j c_j. For s>=2 let H_s(Z)=det(h_(i+j)(Z)),
  D_s=3^O_(2s-2), and define the s by s matrix N_s(Z) by
  N[0,0]=Z, N[0,j]=N[j,0]=c_(j-1) for j>=1, and
  N[i,j]=2c_(i+j-1)-c_(i+j-2) for i,j>=1.
  Write det(D_s N_s(Z))=alpha_s Z+beta_s. Whenever these are not
  both zero put g_s=gcd(alpha_s,beta_s)>0,
  a_s=alpha_s/g_s, b_s'=(alpha_s+beta_s)/g_s,
  L_s(n)=a_s n+b_s', and
  nu_s=2s-2+min_(pi in Sym(s))sum_i d_(i+pi(i))-v_2(g_s).
  Then L_s is primitive integral and
  g_s L_s(n)=D_s^s 2^(-(s-1)(s-2)) H_s(n+1),
  with v_2(L_s(n))>=nu_s when L_s(n)!=0.
  If x_t tends to infinity, L_s(n)!=0 at unbounded indices s.
  Consequently a height bound nu_s-log_2(|a_s|+|b_s'|)->infinity
  through all nontrivial-form indices would exclude that realizer.
  It also suffices along an unbounded sequence with nonvanishing on
  that same sequence. No such height bound is asserted.
status: proved
tier: 0
lean: Collatz.L1011.claim
depends_on: []
created: 2026-10-24T21:23:56Z
updated: 2026-11-25T01:24:40Z
---

# Full-tape primitive seed-Hankel forms

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L1011_full_tape_primitive_seed_hankel/_proof|_proof]]: L1011: full parity tapes admit primitive seed-Hankel forms with exact
content-adjusted divisibility. A fixed positive divergent integer seed
gives unbounded nonvanishing; the required height estimate stays open.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. The declaration
named in the `lean:` field, `Collatz.L1011.claim`, exists in the Lean corpus
and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and the statement and its
proof have no independent examination, so the card stays author-recorded
(tier 0). The finite checks calibrate the stated identities and examples;
they do not certify an asymptotic claim or settle L528.

Matrix indices begin at zero. The formula uses the full shortcut tape,
with no global ceiling on depth, no bound on pd return gaps, and no
real convergence premise. The two-adic valuation of zero is interpreted
as infinity when the divisibility assertion is used.

The finite identities need only the displayed prefix and the exact
depths through time 2s-2. Infinite nonvanishing uses divergence of the
same positive integer realization. These are separate hypotheses.
The construction extends the restricted macro approach in
[[theory/g2_divergence/L780_primitive_seed_hankel_forms/_index|L780's primitive seed-Hankel forms]];
its algebra and nonvanishing are re-derived here for arbitrary tapes,
so no claim from that restricted setting is used as a premise.

## Roadmap

The identities, divisibility and conditional nonvanishing are complete
at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/hankel_height|primitive-height problem]]
must supply a growing surplus on the same nonzero indices. This
sufficient criterion has not been proved necessary or strictly weaker
than L528; it is not a confirmed keystone.

**How to verify.** Read the [proof](_proof.md) and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/evidence/_index|shared exact evidence with its declared finite ranges]].
