---
name: theory/g1_tower/L3585_uniform_rank_phase_height
desc: Uniform logarithmic bank-height bounds for vanishing-rank energy, its maximizing phases, and its soft sum.
tags: []
sources: []
id: L3585
statement: |
  Assume the fixed two-coordinate Evertse inequality in L3580. Fix an
  integer s>=0 and weights 1=w_1>=w_2>=...>=0 tending to zero. For the
  decreasing binary one-run lengths ell_r(z), padded with zeros, set
  E_w(z)=sum_r w_r(ell_r(z)-s)_+. For every eta>0 there are constants
  C_eta,D_eta>=0 independent of the positive odd integer M and integer
  a>=0 such that E_w(3^a M-1)<=eta*a+C_eta*log2 M+D_eta.
  For fixed kappa>0, Psi(M)=max_(a>=0)(E_w(3^a M-1)-kappa*a)
  is finite and attained, is O(log M+1), and every maximizing phase is
  O(log M+1), uniformly in M. Runs with ell-s-kappa*a>0 also have
  a=O(log M+1); their number, total positive score, and position-weighted
  positive score are respectively O((log M+1)^2), O((log M+1)^3), and
  O((log M+1)^4), the last weight being l+1 for a run beginning at bit l.
  For every fixed theta>0, U_theta(M)=theta^(-1)log2 sum_(a>=0)
  2^(theta*(E_w(3^a M-1)-kappa*a)) is finite and satisfies
  0<=U_theta(M)-Psi(M)=O(log(log M+2)). All constants may be ineffective.
status: proved
tier: 0
depends_on: [L3580]
created: 2026-10-26T22:40:00Z
updated: 2026-10-26T22:42:33Z
---

# theory/g1_tower/L3585_uniform_rank_phase_height

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3585_uniform_rank_phase_height/_proof|_proof]]: Fixed-dimensional offset bounds give uniform bank-height control and a geometric tail for the soft sum.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
has not been independently reviewed or formally verified. No conclusion
about the existence of an infinite H1 orbit is claimed.

**Dependency role.** [[theory/g1_tower/L3580_priced_resonance_resource/_index|L3580 supplies
the fixed two-coordinate inequality B10]], consuming Evertse (1984),
Theorem 2. The source theorem is not rederived here. The outside factors
of both the bank and its canonical offset remain in that inequality.

**How to verify.** Read the complete proof.

## Roadmap

The uniform estimates are proved. The [[research/spine_potential/g1_tower_kill_l527/price_transport/phase_capacity/_index|signed
orbit argument]] still needs a cofinal arithmetic bound on actual carry
losses. Phase localization and a soft maximum do not themselves supply
negative linear drift.
