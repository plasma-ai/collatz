---
name: theory/models_computation/pair_trace/L7780_integrated_residue_sign/_refutation
desc: "The universal integrated residue sign is refuted by an exact quartic certificate at depth sixteen."
tags: []
sources: []
created: 2026-10-28T01:26:30Z
updated: 2026-10-28T01:26:30Z
---

# theory/models_computation/pair_trace/L7780_integrated_residue_sign/_refutation

***

For a fixed rational $t$, all potentially contributing actual sources satisfy
$m\le t$, since $\theta_n(m)\ge m$. At $(n,t)=(16,1245)$, enumerate the
ordinary sources $m=2,5,\ldots,1244$ for the actual sum.
For each fair level put $d_o=2^{16}/3^o$ and $K_o=\lfloor1245/d_o\rfloor$.
Its entire infinite hinge sum is the finite rational expression

$$
\sum_{k\ge1}(1245-d_ok)_+
   =1245K_o-d_oK_o(K_o+1)/2.
$$

Reduce each $c^o$ using $c^4=3$. This constructs four exact rational
coefficients $p_0,\ldots,p_3$ for $\mathcal R_{16}(c,1245)$, without any
omitted source tail. The rational interval

$$
\frac{1316074012952492}{10^{15}}
 < c <
\frac{1316074012952493}{10^{15}}
$$

is certified by taking fourth powers. Evaluate each $p_ic^i$ at the
appropriate interval endpoints according to the sign of $p_i$.
The resulting upper endpoint is strictly below $-6356135/1000<0$.
The deterministic construction and this exact rational comparison are
replayed by the shared evidence's coalesced module. The certificate defeats
the statement, not only an attempted induction.

The finite nonnegative checks on $t\le256$ through depth twelve remain
consistent with this counterexample. They do not justify an unbounded
threshold or depth extension.
