---
name: theory/g2_divergence/L11093_two_adic_ordinary_binary_source/_proof
title: "A two-adic criterion for one ordinary binary source \u2014 argument"
desc: "Complete author argument, exact dependencies and limitations."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# A two-adic criterion for one ordinary binary source — argument

***

Put $x=b/a$. If every $y_n$ is integral, iteration gives

$$y_0=-\frac Ma\sum_{j<n}e_jx^j+x^ny_n.$$

Since $y_n\in\mathbb Z_2$ and $|x|_2<1$, the last term tends to zero
2-adically. This proves necessity, with the value of the original source.

Conversely suppose $y_0=-M\Phi_2(e)/a$ is a positive ordinary integer.
Set $y_n=-M\Phi_2(\sigma^ne)/a\in\mathbb Z_2$. The shift identity for
the convergent series gives the recurrence. Induction from $y_0$ in that
rational recurrence gives $y_n\in\mathbb Z[1/2]$. Since
$\mathbb Z[1/2]\cap\mathbb Z_2=\mathbb Z$, all states are ordinary
integers. Finally, over the reals the finite iterated formula gives

$$y_n=(a/b)^n\left(y_0+\frac Ma\sum_{j<n}e_j(b/a)^j\right)>0.$$

This uses one ordinary integer at the intersection of the two fields.
It does not identify arbitrary formal binary tails with ordinary paths.
In the GE_bin scope the separate condition $y_0=106\pmod {115}$ persists.
The statement also applies to complete positive-three/five affine maps.
Signed controls have the corresponding algebraic identity with the sign
retained, rather than an application of the positive-M hypothesis.
This is a characterization, not a proof that the indicated sparse set
avoids positive integers.


**Verification record.** Author-recorded complete argument with the finite checks specified on the shared evidence page. No external theorem, independent review or Lean proof is used beyond the dependencies explicitly named above.
