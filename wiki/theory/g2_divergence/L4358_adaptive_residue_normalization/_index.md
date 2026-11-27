---
name: theory/g2_divergence/L4358_adaptive_residue_normalization
title: "Adaptive residue normalization with flat source weights"
desc: "Adaptive ternary residue normalization stated with no divergence hypothesis on its parity and selector sentences; on the orbit of 1 the quotients alternate 2,3, so both sentences fail. L13250 states the divergent case."
tags: []
sources: []
id: L4358
statement: |
  Let x_t be one positive integer shortcut 3x+1 orbit, z_t=x_t+1,
  epsilon_t=x_t mod 2, O(t)=sum_(j<t)epsilon_j, P_t=3^O(t),
  and 2^t z_t=P_t z_0+E_t.
  Set w_t=(P_t+E_t)/2^t, a_t=floor(log_3 w_t), M_t=3^a_t,
  r_t=E_t 2^(-t) mod M_t in [0,M_t), and u_t=(z_t-r_t)/M_t.
  Then 0<=a_t<=O(t), 1<=u_t<3z_0, and the full source weight
  omega_t=(P_t+|E_t-2^t r_t|)/(M_t 2^t) is less than four.
  There are e_t in {0,1} and integral d_t in {-1,0,1,2,3} with
  2u_(t+1)=3^e_t u_t+d_t, e_t=epsilon_t+a_t-a_(t+1),
  d_t mod 2=u_t mod 2. Put c_t=E_t/P_t, rho=log_3 2,
  Q_t=log_3(1+c_t), and O'_t=O(t)-a_t=ceil(rho*t-Q_t).
  If x_t diverges, D(T)=sup_(v>=0)(Q_(v+T)-Q_v)=o(T).
  For arbitrary starts in [0,T], all length-s normalized count
  spreads are at most D(T)+2, uniformly in s. Their maximum clock
  Omega_s is less than rho*s+1. The parity of u_t is aperiodic;
  indeed both parities occur infinitely often on every arithmetic
  progression. Thus cofinal leading normal orders supply integral
  odd-next selectors on the same fixed seed. Their complete source
  height is at most 2^T W, W=sum_i |gamma_i|omega_(t_i)+|mu|.
  No selected-vector height estimate follows from these conclusions.
status: refuted
tier: 0
depends_on: [L4350]
created: 2026-10-26T16:20:00Z
updated: 2026-11-01T00:44:32Z
---

# Adaptive residue normalization with flat source weights

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4358_adaptive_residue_normalization/_proof|_proof]]: Archimedean ternary residue levels give bounded integer values, full source weights below four, sublinear profile spread and cofinal same-seed selectors under divergence.

[[theory/g2_divergence/L4358_adaptive_residue_normalization/_refutation|_refutation]]: On the orbit of 1 the adaptive quotients alternate 2,3, so the unconditional parity-aperiodicity and selector sentences of L4358 fail; every orbit that reaches the cycle 1,2 fails the same way.

***

**Standing.** Author-recorded refutation, tier 0: the statement is
refuted-as-stated. No independent examination or Lean warrant is claimed.
The statement attaches its divergence hypothesis only to D(T)=o(T), so
its sentences on the parity of u_t and on odd-next selectors speak of
every positive orbit. The [refutation](_refutation.md) shows that on
the orbit of 1, and on every orbit that reaches the cycle 1,2, the
quotients u_t alternate 2,3, so both sentences fail. The whole L528
statement remains open.

The [proof](_proof.md) remains the recorded argument. It argues the
parity and selector sentences only under divergence. Its selector step
and its 2^T W source pair cite L4350's argument for a normalized
transport, leading-Hankel lemma and odd-minor lift that L4350's
statement does not assert, and it leaves N_0 undefined; L13250's proof
writes these out.
[[theory/g2_divergence/L13250_divergent_adaptive_residue_normalization/_index|L13250 states this normalization with divergence on each conclusion that needs it]].

The recorded proof cites [[theory/g2_divergence/L4350_arbitrary_profile_integral_alignment/_index|L4350's proof for the normal-order and odd-minor selector mechanism, which L4350's statement asserts only for the parity tape of x_t]].

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/_index|weighted-completion sketch records the role of this result and the remaining selected-height gap]].

**How to verify.** Read the refutation: it is a short exact induction
on the orbit of 1 and needs no program. For the unconditional finite
clauses run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`
from the repository root. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|evidence page specifies the finite inputs and controls]].

## Roadmap

The statement is refuted as stated. L13250 carries its divergent-case
content at author standing; neither supplies a uniform selected-height
bound on a hypothetical divergent positive H2 orbit. The cards whose
proofs consume this statement are marked stale until each is
independently re-verified as a whole.
