---
name: theory/g0_cycles/L10329_three_ascent_counterexample_cone/_proof
desc: "Any counterexample to the three-ascent residue estimate lies in an explicit finite cone over its first ascent length."
tags: []
sources: []
created: 2026-10-29T18:27:36Z
updated: 2026-10-29T18:27:36Z
---

# theory/g0_cycles/L10329_three_ascent_counterexample_cone/_proof

***

The [[theory/g0_cycles/L10328_three_ascent_residue_energy/_index|literal cofactor construction]]
gives positive integers $v,v',w$ with

$$
3^{a+1}v+2^{e-1}-1=2^{b+e}v',\qquad
3^{b+1}v'+2^{f-1}-1=2^{c+f}w.
$$

Since $b,c,v',w\ge1$, subtraction of the positive constants yields

$$
3^av>2^{b+e-2}v',\qquad
3^bv'>2^{c+f-2}w.                                      \tag{1}
$$

For example $2^{e-1}\le2^{b+e}v'/4$, and the remaining $+1$
makes the first inequality strict. Write $\alpha=\log_2 3$ and
$\lambda=\alpha-1$. The first inequality and the product of both give

$$
\log_2v>b+e-2-\alpha a,\qquad
\log_2v>b+c+e+f-4-\alpha(a+b).                         \tag{2}
$$

A failure requires $\log_2v<\lambda(b+c-2a)/2$. Comparing with (2),

$$
e<a-(1-\lambda/2)b+(\lambda/2)c+2,
$$
$$
e+f<a+(3\lambda/2)b-(1-\lambda/2)c+4.
$$

Since $\lambda<3/5$ by $3^5<2^8$, these imply

$$
10e<10a-7b+3c+20,\qquad
10(e+f)<10a+9b-7c+40.                                  \tag{3}
$$

Using $e,f\ge2$ gives $7b-3c<10a$ and $7c-9b<10a$.
Multiply the first inequality by seven and the second by three to get
$22b<100a$. Multiply the second by seven and the first by nine to get
$22c<160a$. Also
$9b-7c=(9/7)(7b-3c)-(22/7)c$, so (3) gives

$$
e+f<16a/7+4-11c/35<16a/7+4.
$$

Now $d<108a/11$ and the failure inequality imply
$v<2^{162a/55}<2^{3a}$.
The normalization by powers of three follows from the same unchanged
product $3^{a+b+2}v$ and least-residue argument proved in L10328;
the reasoning applies at fixed $c$ as well as to the canonical base
residue. The new ratio is $4^hR$, $d-2h>0$, and
$n_{\rm new}+1=(2/3)^h(n+1)$. The unchanged first summit follows from
$3^a v=3^{a+h}(v/3^h)$. No cyclic return is asserted.
