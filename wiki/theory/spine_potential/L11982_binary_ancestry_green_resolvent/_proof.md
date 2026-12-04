---
name: theory/spine_potential/L11982_binary_ancestry_green_resolvent/_proof
desc: "Author argument for L11982 at its stated scope."
tags: []
sources: []
created: 2026-10-29T13:45:00Z
updated: 2026-10-29T13:45:00Z
---

# theory/spine_potential/L11982_binary_ancestry_green_resolvent/_proof

***

[[theory/spine_potential/L11982_binary_ancestry_green_resolvent/_index|L11982]] states the precise claim.


The definitions are those of
[[research/spine_potential/late_source_green/class_coarsening/definitions|the source classes]].
Every positive non-R x>1 has a smaller positive parent floor(x/2), and
1 belongs to R. Thus the stopping root and its depth are unique.
Even sources obey g(x)=1+a g(x/2). On C, L11974 gives
H_n(x)<=D_M+a H_max(n-1,0)((x-1)/2), with equality beyond its fixed
finite merger time. Passing monotonically to g gives equality, even
when both sides are infinite; no subtraction of infinities is used.
Iterating these identities proves the claimed expression and
H_n(x)<=Q(x)+a^d H_max(n-d,0)(pi(x)).

The allowed binary children before reaching R are

| Parent | Allowed children |
|---|---|
| R | E2,C |
| E0 | E0 |
| E2 | E0,C |
| C | E2 |

They follow directly by substituting 2x and 2x+1 in the class guards.
Induction gives counts d-1,1,1 in E0,E2,C at depth d>=1 from an R
root. There are d+1 total descendants and exactly one odd descendant.
All descendants of a root in B_J at depth d lie in B_(J+d), with no
missing endpoints. Summing the unique projection over B_K, and using
a^d 2^-K=r^d 2^-(K-d), proves the resolvent. The analogous odd-source
resolvent has coefficient r^d. The finite-clock version uses
F_R^max(n-d,0)(K-d) as an upper bound.

For a non-R root, the total allowed counts are 1 from E0,
ceil(d/2)+1 from E2 and floor(d/2)+1 from C. In particular each is
at most d+1. The charge average on each dyadic band is at most
1/2+d_K<3/2 by L11974; the band B_0 contains only the zero-charge R
root 1. Positivity and the finite charge expansion give

```text
Qbar(K)<(3/2)sum_(d>=0)(d+1)r^d=(3/2)/(1-r)^2<5.
```

An input g(z) on a residual root still enters with coefficient
(d+1)r^d. Summing descendants multiplies this input by a finite factor,
but supplies no bound for it.

The distinction from independent binary choices has an exact witness.
The depth-20 allowed descendants of root 27 number 21 and occupy 21
residues modulo 729. Their normalized law has total variation distance
at least 1-21/729=236/243 from uniform. In an unrestricted binary affine
walk the 2^20 integers form a consecutive interval, with distance at
most 729/2^20. The latter walk is a different operator. The evidence
reconstructs the 21 residues, depth-16 ancestry for four fixed roots,
and every source projection for 2<=K<=12; the all-depth result follows
from the transition proof above.
