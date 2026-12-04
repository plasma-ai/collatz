---
name: theory/g0_cycles/L2846_exchanged_half_quotient_pinning/_proof
desc: "Canonical endpoint bounds pin the two half quotients to one quotient and a bounded digit, while retaining the zero case."
tags: []
sources: []
created: 2026-10-27T18:18:52Z
updated: 2026-10-27T18:18:52Z
---

# theory/g0_cycles/L2846_exchanged_half_quotient_pinning/_proof

***

Write $M=T+A$. Every word has a unique odd itinerary class modulo
$2^{K+1}$, where $K$ is its total: unrolling gives an odd affine
numerator, and requiring the endpoint to be odd fixes this class.
Its least positive representative follows a positive integer path.
The representative minus the modulus is negative and follows a
negative path under $3x+1$. The endpoints differ by $2A$, so

$$0<r<2P,\quad 0<s<2Q,\quad 0<R,V<2A.$$

The affine formulas in the statement then hold for nonnegative
integers $k,l$. Exact exchange gives

$$R-s=2Ql-2Ak,\qquad V-r=2Pk-2Al.$$

For $j=l-qk$, these become the two asserted identities, and

$$(V+qs)-(r+qR)=-2Mj.$$

The left side is strictly between $-2qM$ and $2M$. Therefore
$-1<j<q$, and its integrality gives $0\le j<q$. The first identity
also gives $2Dk+2Qj=R-s<2A$, proving the bound. Since
$\kappa=qk+l=2qk+j$, the quotient and remainder assertions follow.
Substitution proves the converse.

At $h=0$ this says $j=0$ and $k=l$. Even if $D\ge A$, which
forces $k=0$, it does not remove $j=0$ or the exchanged seam
$R=s,V=r$. This is a pinning consequence of exact closure, not
an exclusion of the last ordinary-source atom. The proof uses actual
ordinary integer paths, not a collection of rational words.

The same algebra holds for changed forcing whenever the stated endpoint
bounds hold. The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/inverse_digits/quotient_controls|pinned controls]]
show why those bounds and zero quotients alone do not force a half target.
