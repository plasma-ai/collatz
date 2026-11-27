---
name: theory/models_computation/L11169_short_source_identity_filters
title: "Short source-identity filters at a fixed binary source"
desc: "Two source-jet constraints preserve the leading box exponent, so a favorable size margin can force polynomial identities instead of useful values."
tags: []
sources: []
id: L11169
statement: |
  Fix coprime p>q>=2 and one infinite integral sequence w_i>1 with
  q w_(i+1)=p w_i-(p-q)s_i, s_i in {0,1}. Put lambda=p/q.
  For every epsilon>0 and all sufficiently large integers T, with
  L=floor(T/4), there is a nonzero integer gamma supported on 0,...,T
  satisfying the two constant shifted-moment conditions of L11168,
  sum gamma_i lambda^(2i)=0 and
  sum gamma_i lambda^i((p+q)w_i-p s_i)=0, with
  ||gamma||_infinity<=exp(((5/8)log lambda+epsilon)T).
  If q^9>p^5, these vectors can be chosen so that the entire formal
  source polynomial P_gamma of L11168 is identically zero.
  In particular this applies to p=3,q=2,w_i=y_i+1,
  y_0=1,y_(i+1)=ceil(3y_i/2).
status: proved
tier: 0
depends_on: [L11168]
created: 2026-10-29T03:09:42Z
updated: 2026-10-29T03:09:42Z
---

# Short source-identity filters at a fixed binary source

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11169_short_source_identity_filters/_proof|_proof]]: A complete image-box count pays the two extra jet rows before applying ordinary integrality.

***

This is an existence theorem for small nonzero coefficient vectors with
zero polynomials. It refutes the proposed inference from a favorable generic
box/price comparison to a useful nonzero value. It does not refute a
binary-specific nonzero-direction estimate at the three native ratios.

The [proof](_proof.md) counts every cleared jet equation.
[[theory/models_computation/L11168_binary_quadratic_source_jets/_index|L11168
supplies the divisor and size bound]] used to force zero values. The
[[research/models_computation/source_jet_filters/_index|research argument]]
states the remaining integer lifting problem.

## Roadmap

The coefficient-existence and identity-zero conclusions are proved at author
standing. The missing useful row must lie outside the actual source-value
kernel with its entire height paid.

**Verification.** Author-recorded, tier 0. The proof is asymptotic; finite
examples supplement it, including a nonconstant one-jet zero polynomial at
the same positive source. Run the shared
[[research/models_computation/source_jet_filters/evidence/_index|exact evidence]]
from the repository root with its documented command.
