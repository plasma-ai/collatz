---
name: theory/models_computation/L9553_dyadic_deficit_depth/_proof
desc: "A cumulative dyadic image-rank deficit bound supplies logarithmic depth without requiring sub-unit counting error."
tags: []
sources: []
created: 2026-10-28T11:10:00Z
updated: 2026-10-28T11:10:00Z
---

# theory/models_computation/L9553_dyadic_deficit_depth/_proof

***

Let $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$.
Use the complete escaping forest, heights $h_Y$, and images of
[[theory/models_computation/L9548_escaping_image_depth/_index|L9548]].
Its longest path has $H(Y)$ vertices before the first exit. Every nonempty
subsequent image loses at least one vertex, since the finite graph has no
cycle. Therefore

$$H(Y)=\min\{m:N_m(Y)=0\},\qquad H(Y)\le m+N_m(Y).$$

This also follows from a longest path: if $H>m$, its last $H-m$ vertices
have height at least $m$ and belong to $E_m$.

Write $N_m(q)=N_m(2^q)$, extending every profile by zero. By definition,

$$N_{m+b}(q)\le N_m(q-1)+\delta_b(q).$$

Use this inequality successively with the actual indices
$m=b(q-q_0-1),b(q-q_0-2),\ldots,0$. Induction gives

$$N_{b(q-q_0)}(q)\le N_0(q_0)+\sum_{r=q_0+1}^{q}\delta_b(r).$$

Apply the first inequality and the assumed deficit bound. This proves the
stated bound on $H$. For a divergent endpoint $y$, let $Y$ be the least
dyadic integer at least $y$. Every ancestor on a subrecord path ending at
$y$ eventually leaves $[1,Y)$ along that same divergent orbit. L9548 gives
$D(y)\le H(Y)$, and $Y<2y$ unless $Y=y$. The additive constants therefore
give the stated logarithmic bound. No actual vertex is replaced by its rank.

A useful weaker target for a counting argument is
$N_{\lceil aq\rceil}(2^q)\le Bq+O(1)$: the same inequality gives
$H(2^q)\le(a+B)q+O(1)$. Thus a logarithmic counting error can suffice;
an error below one is not necessary for this depth consumer.

The deficit antecedent remains open. This theorem does not give the
matching FAST estimate needed to exclude divergence.
