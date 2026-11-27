---
name: theory/models_computation/L11168_binary_quadratic_source_jets
title: "Source jets of binary quadratic filters"
desc: "Canceling the quadratic source coefficient lowers an exact filter's size price while preserving its original integral value and divisor."
tags: []
sources: []
id: L11168
statement: |
  Let p>q>=2 be coprime, R=p-q, lambda=p/q, T>=0 and L>=1.
  Let w_0,...,w_(T+L) be integers greater than one satisfying
  q w_(i+1)=p w_i-R s_i with s_i in {0,1}. Suppose an integer vector
  gamma=(gamma_0,...,gamma_T) has constant shifted sums
  sum gamma_i s_(i+j)=t and sum gamma_i w_(i+j)s_(i+j)=c for 0<=j<L,
  and sum gamma_i lambda^(2i)=0. Put
  N_j=(p+q)sum gamma_i w_(i+j)^2-2pc+Rt,
  A=2sum gamma_i lambda^i((p+q)w_i-p s_i), and
  H1=sum |gamma_i|lambda^i. Then q^2 N_(j+1)=p^2 N_j for 0<=j<L,
  q^(2L) divides N_0, and |N_0|<=(p+q)(2w_0+1)H1.
  With z_i(X)=w_i+lambda^i(X-w_0), the formal polynomial
  P_gamma(X)=sum gamma_i[(p+q)z_i(X)^2-2p z_i(X)s_i+R s_i]
  equals A X+N_0-Aw_0.
  If |A|(w_0-1)>(p+q)||gamma||_1, then N_0 is nonzero.
  If A=0, then |N_0|<=(p+q)||gamma||_1.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T03:09:42Z
updated: 2026-10-29T03:09:42Z
---

# Source jets of binary quadratic filters

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11168_binary_quadratic_source_jets/_proof|_proof]]: Exact quadratic propagation, a bounded real decomposition, and the original-coordinate primitive price.

***

The divisor belongs to the unchanged integer source. The affine polynomial
is a formal source deformation; the shifted constraints need not hold at
other source values. The theorem permits both zero vectors and zero values.

The [proof](_proof.md) retains the real decomposition used for the size
bound and the complete denominator/content price in an original coordinate.
The [[research/models_computation/source_jet_filters/_index|source-filter
argument]] explains the missing affordable nonzero direction and the other
arithmetic consumers. The
[[research/models_computation/source_jet_filters/evidence/_index|exact finite
evidence]] checks native prefixes, positive zero evaluations and full prices.

## Roadmap

The displayed identities and bounds are proved at author standing. Obtaining
a row with nonzero value and price below its divisor remains open; the theorem
does not exclude an infinite binary source or any Collatz orbit.

**Verification.** Author-recorded, tier 0. No independent examination or Lean
proof is claimed. From the repository root run
`uv run --no-sync python wiki/research/models_computation/source_jet_filters/evidence/main.py`.
