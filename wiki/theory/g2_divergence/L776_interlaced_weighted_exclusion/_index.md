---
name: theory/g2_divergence/L776_interlaced_weighted_exclusion
title: Interlaced weighted forms and variable-block exclusion
desc: |
  L776: a common product gives simultaneous integral Padé forms for
  two interlaced quadratic event streams. Exact clearing, height,
  and a unique least-valuation remainder prove irrationality of
  their weighted sum and exclude the associated 222/322 realizers.
tags: []
sources: []
id: L776
statement: |
  Put x=512/729, t=2/3 and T_q(u)=sum_{ell>=0}q^{ell(ell-1)/2}u^ell.
  Let m>=2, p>=m, h>=0, 1<=delta<m and 1<=b<p be integers.
  Set q=x^m, u_0=t^2 x^p, u_1=t^2 x^{p+delta}, w=t x^b and
  Theta=T_q(u_0)+w T_q(u_1), evaluated in Q_2. For n>=1 put
  C_n(T)=product_{i=0,1} product_{s=2n+1}^{3n}(1-u_i q^s T)
  =sum_{k=0}^{2n}c_k T^k,
  Q_n(Z)=sum_{k=0}^{2n}c_k q^{-k(k+1)/2}Z^k, and let P_{n,i}
  be the degree-2n truncation of Q_n(Z)T_q(u_i Z).
  Set D_n=3mn^2+(2p+delta)n, Lambda_n=3^{4n}729^{D_n},
  d_b=3*729^b, e_b=2*512^b, Qhat_n=d_b Lambda_n Q_n and
  Phat_n=Lambda_n(d_b P_{n,0}+e_b P_{n,1}). These are integer
  polynomials of degree at most 2n. The remainder
  Qhat_n(Z)[T_q(u_0 Z)+w T_q(u_1 Z)]-Phat_n(Z) has
  exact formal order 3n+1. Their coefficient l1 norms have sum
  less than (3d_b+2e_b)2^{2n}Lambda_n, Qhat_n(1) is odd, and
  v_2(Qhat_n(1)Theta-Phat_n(1)) equals
  V_n=9mn(7n+1)/2+(2+9p)(3n+1)+9delta*n.
  Moreover V_n-(10D_n+10n)=(3m/2)n^2+(9m/2+7p-delta-4)n+2+9p,
  which tends to infinity. Consequently Theta is irrational in Q_2.
  Define A_k=h+m k(k-1)/2+pk and
  B_k=h+b+m k(k-1)/2+(p+delta)k for k>=0, and let eta_j be
  the indicator of their union. Substitute 0->222 and 1->322,
  with one even shortcut step after each depth. Its unique anchor
  seed z*=nu+1 equals -4+(4/3)x^h Theta and is irrational, so
  no integer realizes this parity word. The depth word is aperiodic,
  has mean depth two and infinitely many threes, has no bounded-length
  tail coding with the same number of threes in every word, and has
  finite equal-factor collision excess
  sup{E_{t+M}-D_t log_2(3): 0<=s<t, M>=1,
  d[s:s+M]=d[t:t+M]}, where D_t=sum_{i<t}d_i and E_t=D_t+t.
  Every finite depth prefix preserves these conclusions.
status: proved
tier: 0
depends_on: []
created: 2026-10-20T22:02:05Z
updated: 2026-10-20T22:02:05Z
---

# Interlaced weighted forms and variable-block exclusion

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L776_interlaced_weighted_exclusion/_proof|_proof]]: Restored event counts give a two-point series; a common root product
proves the simultaneous order, exact denominator, and unique least
valuation. The resulting integer contradiction excludes the class.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. The
[_proof.md](_proof.md) supplies the finite product identity, integral
denominators, norm estimates, and exact nonzero valuation together.
There is no independent review or Lean warrant.

The two series are approximated with one denominator. Irrationality
of the summands separately would not prove irrationality of their
weighted sum. Strict interlacing gives the cumulative counts `2k`
and `2k+1`, which are essential to the two arguments `u_i`.

**Provenance.** This is an elementary simultaneous adaptation of the
Tschakaloff product construction. The parameter comparison with
[[../library/vaananen_wallisser_1991_jnt/theorem_1|Väänänen–Wallisser's
published two-point statement]] is explained in the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/interlaced_events|construction
and its dimension limit]]. That external theorem is not a premise:
the present proof contains every identity and estimate it consumes.

The class extends the single quadratic-event construction of L774/L775.
For example, `m=p=2`, `delta=b=1`, `h=0` gives event positions
`0,1,2,4,6,9,12,16,...`, with successive gaps `1,1,2,2,3,3,...`.
No strictly increasing quadratic-event gap sequence has this tail.
This remains an explicit subclass; arbitrary cumulative-weight
selection, P5, and L528 are open.

**How to verify.** Read the proof and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/evidence/_index|exact
simultaneous and uniform-form evidence]]. It compares literal
convolutions and cylinders, checks the exact clearing factor, and
evaluates the combined remainder with a certified omitted tail.
The written proof supplies the infinite quantifiers.

## Roadmap

The stated exclusion is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/_index|uniform
weighted selection problem]] is a separate, unresolved obligation.
