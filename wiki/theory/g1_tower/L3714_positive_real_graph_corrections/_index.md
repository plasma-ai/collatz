---
name: theory/g1_tower/L3714_positive_real_graph_corrections
desc: Normalized positive-real corrections of a complete graph pair have exact weighted coefficient certificates and uniformly bounded multiplier norm for fixed seeds.
tags: []
sources: []
id: L3714
statement: |
  Let F(s,u)=sum_{t<N}s^t*u^z_t with integer z_t, N>=1, and let q
  be a finite polynomial in s with Laurent polynomial coefficients in u
  and q_0(u)=1. On the two circles write w=|q|^2+|qF|^2=lambda(u)+P+bar(P),
  where P contains exactly the positive time frequencies, and put
  e=integral lambda. For any constant Lambda>=sup lambda, define
  H=Lambda/(Lambda+P), W=2Lambda-lambda, and H=sum_{j>=0}H_j*s^j.
  Then H_0=1, Re H>0, |H|<=2, and the complete energy of qH equals
  e-sum_{j>=1}integral W*|H_j|^2. Its Fejer polynomial corrections
  h_m=q*sum_{j=0}^m(1-j/(m+1))*H_j*s^j have h_{m,0}=1 and
  ||h_m||_2^2<=4||q||_2^2, converge in the complete pair norm, and their
  correcting factor has no time-disk zero. The proof gives a finite
  degree schedule attaining energy at most twice the rational energy
  plus two. For q=1 and the original monomial graph, the sharper bound
  ||h_m||_2^2<2 holds. For q=(1-s)(1-s/u), the bound is 16. These are
  parameter-Hardy constructions, not assertions of spatial analyticity
  or of a uniform full-energy bound along an infinite orbit.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T11:03:35Z
updated: 2026-10-27T11:03:35Z
---

# theory/g1_tower/L3714_positive_real_graph_corrections

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3714_positive_real_graph_corrections/_proof|_proof]]: Positive-real denominators, complete weighted energy identities, zero-free finite corrections and their exact source-dependent gap.

[[theory/g1_tower/L3714_positive_real_graph_corrections/evidence/_index|evidence/]]: Exact rational replay of original and depth graph corrections with complete products, retained normalization and signed and quinary periodic controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) constructs
the correction, retains every terminal coefficient, and isolates a positive
coefficient certificate for its remaining product norm. The
[exact evidence](evidence/_index.md) checks finite original graphs, complete
depth runs and returns, and periodic signed and quinary controls.

**Scope.** Negative spatial frequencies remain literal Laurent exponents.
The time-zero coefficient is identically one, so Jensen supplies the
logarithmic-mass normalization. A bidisk-origin conclusion does not follow.
For the depth seed the entire multiplier squared norm is at most 16; this
does not bound the product norm.

**How to verify.** Read the proof and run the command in the evidence page.
Every numerical witness is a rational input recomputed from its actual
integer source. There is no spatial quadrature or independent verification.

## Roadmap

The finite construction is proved. Its
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/_index|application to L527]]
needs a cofinal source-dependent bound for the positive coefficient deficit.
The [[theory/g1_tower/L3710_depth_multiplier_criterion/_index|depth criterion consumes such a bound]];
it does not supply it. The
[[theory/g1_tower/L3715_lag_correlation_mass_bounds/_index|lag-correlation lower bounds]]
constrain the original-graph version. No result here proves L527.
