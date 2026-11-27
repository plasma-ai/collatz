---
name: theory/models_computation/fixed_source_rigidity/L11282_affine_source_root_price/_proof
title: "L11282: proof"
desc: "Author proof of primitive affine roots retain the entire lift price."
tags: []
sources: []
created: 2026-10-29T04:26:09Z
updated: 2026-10-29T04:26:09Z
---

# L11282: proof

***

Write DP=aX+b with a,b integers and a!=0. Since b=-as,
g=gcd(a,b)=|a| and F=sign(a)(X-s). At the lifted source,
F(s+h)=sign(a)h. Thus

    v2(h)=v2(F(s+h))=v2(P(s+h))+v2(D)-v2(g)>=K.

The derivative is sign(a), of valuation zero. If p is odd and q=2^a,
p-q is odd, so v2((p-q)q^N)=aN. This proves the last assertion, with
every denominator and content factor present. Other affine coordinates
require their own source-lattice displacement before this lemma applies.
