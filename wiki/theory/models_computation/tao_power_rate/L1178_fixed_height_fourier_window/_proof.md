---
name: theory/models_computation/tao_power_rate/L1178_fixed_height_fourier_window/_proof
title: "Proof of L1178"
desc: "Height inversion and a binomial mode bound transfer positive rates in both directions."
tags: []
sources: []
created: 2026-10-24T23:46:32Z
updated: 2026-10-24T23:46:32Z
---

# Proof of L1178

***

Let $p_{n,h}=\binom{h-1}{n-1}2^{-h}$. Every positive composition of
height h has the same original probability $2^{-h}$, so the conditional
law is uniform and

$$\Phi_n(\xi,\tau)=\sum_{h\geq n}p_{n,h}e^{i\tau h}f_{n,h}(-\xi).$$

Assume the window estimate with exponent c. Taking absolute values on the
window and using the two geometric Chernoff bounds outside it gives

$$|\Phi_n(\xi,\tau)|\leq Ce^{-cn}
 +e^{-nI(s_0)}+e^{-nI(R)}.$$

Indeed $\mathbb E e^{ta}=e^t/(2-e^t)$, and the optimizing t for mean s is
$\log(2(s-1)/s)$. This gives the stated rate function I and proves the
forward implication, uniformly in the size twist.

Conversely, Fourier inversion in the integer height yields

$$p_{n,h}f_{n,h}(-\xi)=\frac1{2\pi}
 \int_{-\pi}^{\pi}\Phi_n(\xi,\tau)e^{-i\tau h}\,d\tau.$$

At success probability $n/h$, the binomial distribution on h trials has
its mode at n. A mode has mass at least $1/(h+1)$. With H the binary
entropy function this implies

$$\binom hn\geq\frac{e^{hH(n/h)}}{h+1},\qquad
 p_{n,h}\geq\frac{n}{h(h+1)}e^{-nI(h/n)}.$$

The endpoint h=n is interpreted by continuity. Since $h\leq Rn$, the
prefactor is at least $[R(R+1)n]^{-1}$. Thus an (H) bound with exponent
$\gamma$ gives

$$|f_{n,h}(\xi)|\leq CR(R+1)n
 \exp\bigl(-n[\gamma-I(h/n)]\bigr).$$

Convexity of I bounds it on the window by its larger endpoint value.
The polynomial prefactor can be absorbed into every strict decrease of
the remaining exponent. Since I is continuous and $I(2)=0$, a sufficiently
narrow window around two works whenever $\gamma>0$.

Finally let $\mu_{n,h}$ be the residue law on a fiber and P its uniformly
lifted lower-digit projection. A primitive character has zero mean on
every lifted coset. Pinsker's inequality therefore gives

$$|f_{n,h}(\xi)|\leq\|\mu_{n,h}-P\mu_{n,h}\|_1
 \leq\sqrt{2D_{\rm KL}(\mu_{n,h}\Vert P\mu_{n,h})}.$$

This proves the conditional entropy-window implication with exponent
divided by two. It does not prove the entropy premise or the Fourier bound.
