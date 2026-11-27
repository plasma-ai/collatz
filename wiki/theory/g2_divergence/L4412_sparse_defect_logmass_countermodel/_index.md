---
name: theory/g2_divergence/L4412_sparse_defect_logmass_countermodel
title: A fixed seed defeats defect-count-only logarithmic bounds
desc: Sparse resets between exact halving runs give one shallow integer tape starting at 20 whose logarithmic mass exceeds any prescribed function of its defect count.
tags: []
sources: []
id: L4412
statement: |
  Let T(x)=x/2 for even x and (3x+1)/2 for odd x. For every
  function Phi from the nonnegative integers to R there exists one sequence
  of distinct positive integers x_t, starting at x_0=20 and tending to
  infinity, with d_t=v_2(x_t+1)<=1 and cofinally many indices k with
  d_k=0 and d_(k+h)<=floor(2h/3) for every h>=0. Its forcing-defect
  set D={t:x_(t+1)!=T(x_t)} has asymptotic density zero, and
  |x_(t+ell)-x_t| tends to infinity for every fixed ell>=1.
  Write F_N=sum_(t<N)s^t*u^(x_t) and
  M_N=integral_(T^2) log(1+|F_N|^2), with normalized Haar measure.
  There are cuts N_j tending to infinity with exactly j internal
  defects t<N_j-1 and j+1 defects t<N_j, such that
  M_(N_j)-max(Phi(j),Phi(j+1)) tends to infinity.
  Hence no bound C(20,0)+Phi(K_N), with finite C(20,0), holds on
  this class under either defect-count convention. This sequence
  is not an exact Collatz orbit and need not satisfy the height margin.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T23:40:00Z
updated: 2026-10-26T23:49:45Z
---

# A fixed seed defeats defect-count-only logarithmic bounds

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4412_sparse_defect_logmass_countermodel/_proof|_proof]]: A fourth-moment lower bound lets each new run dominate all preceding terms while the starting value remains 20.

***

**Standing.** Author-recorded countermodel theorem, tier 0. The
countermodel retains one starting integer and the full shallow-depth
condition, but has infinitely many explicit forcing defects. It does
not refute L528.

The [proof](_proof.md) fixes the initial seed before choosing the run
lengths and handles both conventions for the terminal defect.
The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/logarithmic_supply|logarithmic-supply
argument]] explains why a defect-count estimate would need additional
height or exact-forcing information.

**How to verify.** The proof gives the infinite construction and exact
fourth moment. The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/evidence/_index|shared
evidence]] checks six finite runs, their fixed seed, depths, moments,
and the two defect conventions. Finite runs do not prove the
arbitrary-function quantifier.

## Roadmap

The defect-count-only implication is refuted on the stated relaxed
class. A bound for one exact source remains open.
