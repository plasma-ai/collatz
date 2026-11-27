---
name: theory/g0_cycles/L10334_formal_height_gain_equivalence/_proof
desc: "Quantifying a gain bound over every formal period height is equivalent to the uniform ordinary-source gain bound."
tags: []
sources: []
created: 2026-10-29T18:27:36Z
updated: 2026-10-29T18:27:36Z
---

# theory/g0_cycles/L10334_formal_height_gain_equivalence/_proof

***

Let G be the ordinary bound with $n^p$ and let G$_{\rm formal}$
be the bound over all stated $K,E,H$. Since $p>0$, G immediately
implies G$_{\rm formal}$ whenever $n<H$.

Conversely fix a positive odd $n$ and $j$. Set $K=3n$ and take integers
$E\ge K$ tending to infinity. Eventually $2^E>3^K$ and

$$
H_E=\frac{K}{3(1-3^K/2^E)}\downarrow n.
$$

All $H_E>n$. Applying G$_{\rm formal}$ and taking the limit gives
$u_j(n)\le6n^p$, as required. No actual period is inferred from
these formal parameters.

The separate identity for physical values is

$$
x_j=u_j\left(n+\frac13\sum_{k<j}\frac1{u_k}\right).
$$

It follows by dividing each affine row by its homogeneous gain and
telescoping. A uniform upper bound on the $u_j$ alone does not, through
this identity alone, bound the accumulated forcing. For example the
positive real affine chain with $S_j=\lceil j\log_2 3\rceil$ and
$e_j=S_{j+1}-S_j$ has $1/2<u_j\le1$ but
$x_j>n/2+j/6$. This is a real chain, not an ordinary integer orbit.
It diagnoses the missing inference; it does not refute a separate
ordinary theorem relating gain and excursion.
