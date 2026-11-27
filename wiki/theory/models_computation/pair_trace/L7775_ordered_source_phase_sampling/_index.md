---
name: theory/models_computation/pair_trace/L7775_ordered_source_phase_sampling
desc: "Exact conductor and ordered Fourier recursions preserve source phases; reflection defeats their absolute norm, and weighted raw images concentrate rather than become uniform."
tags: []
sources: []
id: L7775
statement: |
  For shortcut Collatz extended to zero, let o_t(m) count odd inputs
  among the first t iterates, t a nonnegative integer. Put e(u)=exp(2*pi*i*u),
  s=1/4, a=(3/2)^s, b=2^(-s), kappa_u=((3/2)^u+2^(-u))/2, kappa=kappa_s,
  f_t(m)=(3^{o_t(m)}/2^t)^s on Z/(2^t),
  F_t(xi)=sum_m f_t(m)e(-xi*m/2^t), and H_t=F_t/(a+b)^t.
  With n>=1, d_n=3^(-1) mod 2^n, p=a/(a+b), q=b/(a+b), H_0(0)=1,
  H_n(xi)=q H_(n-1)(xi)+p e(d_n*xi/2^n) H_(n-1)(d_n*xi),
  with child arguments reduced to their conductors. The two mixed branches
  at depth two combine with coefficient pq*(c+c^2), c=e(d_n*xi/2^n).
  For fixed j>=1,t>j and D_j,t(xi)=sum_(0<=m<2^j)e(-xi*m/2^t),
  2^(-t)sum_(xi!=0)|D_j,t(xi)|*|F_t(xi)| >= a^t-2^j*kappa^t.
  Under the actual complete-block weights pi_j(m)=f_j(m)/(2^j*kappa^j),
  E_pi e(ell*T^j(m)/2^j) tends to one for each fixed nonzero integer ell.
  More precisely E_pi[(T^j(m)/2^j)^(1/4)] is at most
  (kappa_(1/2)/kappa_(1/4))^j+(3/4)^(j/4), tending to zero.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T20:10:53Z
updated: 2026-10-27T20:10:53Z
---

# theory/models_computation/pair_trace/L7775_ordered_source_phase_sampling

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7775_ordered_source_phase_sampling/_proof|_proof]]: Complete parity means, literal source phases, ordered Fourier transport, and an analytic refutation of raw endpoint fairness.

***

The [proof](_proof.md) distinguishes an exact ordered identity from a
missing signed estimate. The absolute-norm lower bound is a direct symmetry
calculation, not an assertion that every positive-source argument reflects.
The raw-image counterexample does not refute the separate scalar question
$A_j(2j)/(2^j\kappa^{2j})\to1$.

The [[research/spine_potential/fixed_source_phase_discrepancy/ordered_sampling|sampling argument]]
uses these facts to isolate the actual fixed-source covariance needed by
[[theory/models_computation/pair_trace/L7774_fixed_block_moment_consumer/_index|the block-moment consumer]].

## Verification

Author-recorded, tier 0. The analytic derivations and their scopes are in
the proof. The [[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|shared sampling replay]]
checks inverse phases and parity
lifts exactly through depth ten. Floating Fourier checks are diagnostics,
not an asymptotic or rounding certificate.

## Roadmap

Keep the source kernel inside the ordered sum. Individual frequency bounds
followed by its absolute norm cannot supply a bounded fixed-source moment.
