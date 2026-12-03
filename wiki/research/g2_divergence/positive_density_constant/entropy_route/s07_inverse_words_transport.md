---
name: research/g2_divergence/positive_density_constant/entropy_route/s07_inverse_words_transport
desc: |
  Degree, weight, offset and validity of an inverse word, the transfer
  operators of a prefix-disjoint family, and the Hellinger transfer lemma:
  under a positive functional bounded by H times the mean, square roots move
  by at most sqrt(H) times the entropy and missing-mass terms.
tags: []
sources: []
created: 2026-12-02T22:38:09Z
updated: 2026-12-02T22:38:09Z
---

# research/g2_divergence/positive_density_constant/entropy_route/s07_inverse_words_transport

[[research/g2_divergence/positive_density_constant/entropy_route/_index|..]]

***

**Section 7: Inverse words and square-root transport.** This is one section of
[[research/g2_divergence/positive_density_constant/entropy_route/_index|the entropy route to an explicit density constant]]. The
index page states the standing of the whole argument, author-recorded and not
independently reviewed, and says which page holds each numbered equation and
theorem.

For a positive gap word $w=(g_1,\ldots,g_d)$ define its degree, weight, and
offset by

$$
\deg w=\sum g_i,\quad \operatorname{wt}(w)=3^d2^{-\deg w},\quad
\operatorname{off}(w)=\sum_{i=1}^d3^{i-1}2^{-(g_1+\cdots+g_i)}.
$$

It is valid at a positive odd target $t$ when the recursion $x_0=t$,
$x_i=(2^{g_i}x_{i-1}-1)/3$ consists of positive odd integers. Then
$\operatorname{src}(w,t)=x_d$ reaches $t$ in $d$ accelerated steps and
$d+\deg w$ ordinary steps. The exact identities are

$$
t=\operatorname{wt}(w)\operatorname{src}(w,t)+\operatorname{off}(w),
\tag{22}
$$

$$
\operatorname{off}(vw)=\operatorname{off}(v)+\operatorname{wt}(v)\operatorname{off}(w),\qquad
\operatorname{wt}(vw)=\operatorname{wt}(v)\operatorname{wt}(w).
\tag{23}
$$

Validity is equivalent to $t\equiv\operatorname{off}(w)\pmod{3^d}$. Indeed the
congruence makes the last source integral; the affine relations then make all
intermediate values integral. The recursion, starting from a positive odd
integer, makes them positive and odd.

For $Q\ge d$, the map $\sigma_w:G_{Q-d}\to G_Q$,
$y\mapsto\operatorname{wt}(w)y+\operatorname{off}(w)$, is well-defined and
injective. Define $T_{w,Q}f$ to equal $\operatorname{wt}(w)f(y)$ at
$\sigma_w(y)$ and zero off the image, lifting $f$ to $G_{Q-d}$ when necessary.
Direct change of variables gives

$$
\langle T_{w,Q}f\rangle_Q=2^{-\deg w}\langle f\rangle_{Q-d},\qquad
\mathsf H^2(T_{w,Q}f,T_{w,Q}g)
=2^{-\deg w}\mathsf H^2(f,g).
\tag{24}
$$

At a positive odd integer this transfer evaluates exactly as
$\operatorname{wt}(w)f(\operatorname{src}(w,t))$ if $w$ is valid, and zero
otherwise.

A finite family is prefix disjoint if no word is a proper prefix of another. Its
mass is $\sum_w2^{-\deg w}$. If every word has length at most $Q$, then

$$
\sum_{w\in\mathcal V}T_{w,Q}\rho_{Q-|w|}\le\rho_Q;
\tag{25}
$$

the difference has mean $1-\operatorname{mass}(\mathcal V)$. This is the
restriction of the random word law to disjoint prefix events, so neither side is
a conditional or renormalized law.

**Lemma 7.1 (Hellinger transfer through an incomplete family).** Let
$\mathcal V$ be a finite prefix-disjoint family of missing mass $\epsilon$, and
suppose $Q\ge\max_{v\in\mathcal V}|v|+k'$ and $Q\ge k$. Put

$$
A=\sum_{v\in\mathcal V}T_{v,Q}\rho_{k'},\qquad
B=\rho_k\circ\operatorname{pr}_{Q,k}.
$$

Then

$$
\mathsf H(A,B)\le\sqrt{E(k')}+\sqrt{\epsilon}+\sqrt{E(k)}.
$$

If a positive functional $K$ on $G_Q$ satisfies $Kf\le H\langle f\rangle_Q$ for
every $f\ge0$, then

$$
\boxed{|\sqrt{KA}-\sqrt{KB}|
\le\sqrt H\bigl(\sqrt{E(k')}+\sqrt{\epsilon}+\sqrt{E(k)}\bigr).}
\tag{26}
$$

*Proof.* Introduce $A^*=\sum_vT_{v,Q}\rho_{Q-|v|}$. For nonnegative lists,
$(\sqrt{\sum a_i}-\sqrt{\sum b_i})^2 \le\sum_i(\sqrt{a_i}-\sqrt{b_i})^2$.
Together with (24) and Corollary 5.2, this gives
$\mathsf H^2(A,A^*)\le E(k')\operatorname{mass}(\mathcal V)\le E(k')$. Since
$0\le A^*\le\rho_Q$ and their missing mass is $\epsilon$,
$\mathsf H^2(A^*,\rho_Q)\le\epsilon$. Also $\mathsf H^2(\rho_Q,B)\le E(k)$. Use
the Hilbert-space triangle inequality.

Finally the reverse Euclidean triangle inequality under the positive functional
gives $|\sqrt{KA}-\sqrt{KB}|^2\le K(\sqrt A-\sqrt B)^2 \le H\mathsf H^2(A,B)$.
This also applies to unnormalized subdensities. $\square$

The factor $\sqrt H$ is essential. Applying an absolute-value transfer bound
before the histogram would pay $H$, which forces much larger starting scales.
The same principle will be applied twice more, to terminal extension and to the
census.
