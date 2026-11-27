---
name: theory/g1_tower/L3739_complete_coset_transport
desc: Complete root products preserve logarithmic normalization and lower the forced full energy; exact residue transfer retains the original source and every terminal row.
tags: []
sources: []
id: L3739
statement: |
  Let q>=1 and 1<=N<M be integers, and F_N=sum_(t<N)s^t u^x_t,
  W_N=1+|F_N|^2 and M_N=integral log W_N for finite positive integer graphs.
  Let A_M be the canonical time outer factor of W_M. Suppose h is
  time outer, h(0,u)>0, with bounded boundary modulus and inverse,
  and integral log h(0,u)=0. Put Z=|h|^2 W_M and let P_q average
  over u -> zeta u, zeta^q=1. The positive-at-zero analytic root
  g_q=(product_(zeta^q=1)[h(s,zeta u)A_M(s,zeta u)])^(1/q)/A_M(s,u)
  has the same normalization and complete energy integral exp(P_q log Z).
  This energy is at most E_M(h) and decreases when q is replaced by
  a multiple. Its normalized time-only outer correction has energy
  exp(integral_s log integral_u exp(P_q log Z)). For the shortcut
  source 3 at cuts 2 and 5, starting from the exact cut-two optimizer,
  the q=2 energy is at most (2268-917 beta)/320<5993/1000<6,
  beta=(3-sqrt(5))/2, whereas retaining the old correction costs
  (36-14 beta)/5>6. The q=4 energy is no greater. For dyadic q, the complete
  q-residue graph satisfies the source-and-terminal transfer from
  resolution 2q specified in source_scope.md. Its arithmetic reference
  V_(N,q)=P_q W_N has normalized invariant outer-inverse energy
  exp(integral log V_(N,q)); this is an upper reference, not equality
  with exp(M_N). At source 3,N=5,q=4 it equals 3+2sqrt(2).
  These are finite parameter-Hardy statements, not a cofinal H1 bound.
status: proved
tier: 0
depends_on: [L3737]
created: 2026-10-28T05:41:08Z
updated: 2026-10-28T05:41:08Z
---

# theory/g1_tower/L3739_complete_coset_transport

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3739_complete_coset_transport/_proof|_proof]]: Analytic products over spatial roots retain normalization and the complete return weight; exact rational moments certify the source-three comparison.

[[theory/g1_tower/L3739_complete_coset_transport/evidence/_index|evidence/]]: Exact root-pair moments, full products, source transfers, mark filters and periodic controls.

[[theory/g1_tower/L3739_complete_coset_transport/source_scope|source_scope]]: The complete residue transfer retains fixed-source forcing and terminal coefficients; sparse vectors, full multiplication matrices and filtered marginals have different norm scopes.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
the complete root construction and its normalization. The
[source comparison](source_scope.md) gives the coupled residue identity
and the limits of marginal filtering. The [evidence](evidence/_index.md)
checks exact finite Fourier products, certificates and source identities.

**Dependency roles.**
[[theory/g1_tower/L3737_relative_return_transport/_index|L3737 supplies the canonical time factors, Jensen bound and complete periodic restart]].
The finite root products and coupled residue statements are derived here.

**Conventions and scope.** Haar measure is normalized. Parameter-Hardy
corrections are analytic in time and may have spatial Laurent or measurable
coefficients; their normalization is integral log|h(0,u)|=0. A claim of
bidisk analyticity is made only for the explicit projection counterexample.
All orbit identities retain odd a>=3, c in {-1,1}, one positive integer
source and its actual complete prefix under T_(a,c)(x)=x/2 for even x
and T_(a,c)(x)=(a x+c)/2 for odd x. A source with no parameters stated
uses (a,c)=(3,1).

## Roadmap

The stated construction and finite certificates are closed at author
standing. The
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/coset_transport|cofinal signed source estimate]]
remains open. Marginal invariance does not erase the joint correlations,
and a fixed-return improvement does not bound cumulative logarithmic mass.
