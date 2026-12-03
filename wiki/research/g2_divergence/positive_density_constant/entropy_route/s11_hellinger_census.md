---
name: research/g2_divergence/positive_density_constant/entropy_route/s11_hellinger_census
desc: |
  A square-root comparison under a counting functional, with an elementary
  clipped density, turns the weighted terminal density into a count of
  distinct sources: more than 2^-66 t_1^(-21/10) X in [X, 32X) for
  X >= 2^(2^100) t_1.
tags: []
sources: []
created: 2026-12-02T22:38:09Z
updated: 2026-12-03T04:29:09Z
---

# research/g2_divergence/positive_density_constant/entropy_route/s11_hellinger_census

[[research/g2_divergence/positive_density_constant/entropy_route/_index|..]]

***

**Section 11: A Hellinger census of distinct integers.** This is one section of
[[research/g2_divergence/positive_density_constant/entropy_route/_index|the entropy route to an explicit density constant]]. The
index page states the standing of the whole argument, author-recorded and not
independently reviewed, and says which page holds each numbered equation and
theorem.

The final conversion from weighted density to an ordinary count is another
square-root comparison. It is independent of the size of the terminal scale.

## 11.1 The finite clipping input

We use the following elementary form of Lau's Lemma 6.13. For integers $n\ge3$,
$1\le m\le n$ and $B>0$, there is a subdensity

$$
0\le\underline\rho_m\le\rho_m,\quad
\underline\rho_m\le B/2,\quad
\langle \rho_m-\underline\rho_m\rangle_m
\le2n^{-8}+\frac{2^{13}\sqrt{n\log n}}B.
\tag{57}
$$

Here is the construction, to identify the input precisely. Keep only length-$m$
words with degree within
$\ell=\left\lceil \sqrt{256m\log n}\right\rceil+\left\lceil 64\log n\right\rceil$
of $2m$, degree at least $l_0=\left\lceil \log_2(8\cdot 3^m/B)\right\rceil$, and
offset at most $x=B/[4(2\ell+1)]$. For a fixed degree, distinct word offsets
give distinct integer numerators in an interval. Packing them modulo $3^m$ and
summing degrees bounds the retained density by
$(2\ell+1)x+2\cdot3^m2^{-l_0}\le B/2$. The geometric Chernoff bound loses at
most $2n^{-8}$. The low-degree tail loses less than $8/B$ by Markov's inequality
and $\mathbb E2^{-L_m}=3^{-m}$. The elementary offset tail
$\mathbb P(Y_m\ge x)\le7/(x+2)$ loses less than $28(2\ell+1)/B$. Since
$2\ell+1<165\sqrt{n\log n}$, the displayed error follows. Thus no Fourier
estimate enters the clipping step.

## 11.2 The counting functional

Assume $t_1$ is not $S$-periodic. Distinct valid inverse words at $t_1$ have
distinct sources: source and length determine the word, and a forward orbit can
hit a nonperiodic root at most once.

A masked terminal word with overshoot $o$ can have $2i$ subtracted from its last
gap, where $i=\left\lfloor o/2\right\rfloor$. The new last gap is still
positive, the earlier crossing inequalities are unchanged, and the overshoot is
zero or one. The mask depends only on length and line, so it is retained. If its
new source is $s$, its old source is

$$
\operatorname{lift}_i(s)=4^is+(4^i-1)/3,
$$

and the old weight is $4^{-i}$ times the new one. The new word and $i$ determine
the old word. Let $\mathcal S\subset[X,32X)$ be the distinct sources of the masked cap-one words appended at the shifts $u_w$, which are the reductions of the masked terminal words,
with weights $\upsilon_s\le t_1/X$ by (22), and put $\beta=\sum_s\upsilon_s$.

For nonnegative functions on $G_k$, $k=k_j$, define

$$
\mathcal T f=\sum_{s\in\mathcal S}\upsilon_s
\sum_{i\ge0}4^{-i}f(\operatorname{lift}_i(s)).
$$

Each lift permutes $G_k$. Since $X\ge3^k$, every residue class contains at most
$33X/3^k$ integers in $[X,32X)$. Hence

$$
\mathcal T f\le44t_1\langle f\rangle_k,\qquad
\mathcal T1=\tfrac43\beta,\qquad
Z^{\rm term}_{j,X}\le\mathcal T\rho_k.
\tag{58}
$$

The countable lift sum converges because finite-level densities are bounded and
$\sum_i4^{-i}=4/3$.

Choose $m=\min(k,n)$ and the clipped density (57). The Hellinger triangle
inequality gives

$$
\mathsf H(\rho_k,\underline\rho_m)
\le\sqrt{E(n)}+
\sqrt{2n^{-8}+2^{13}\sqrt{n\log n}/B}.
$$

The first term may be set to zero when $k\le n$. Apply the reverse triangle
inequality under $\mathcal T$, and then (58):

$$
\boxed{\sqrt{Z^{\rm term}_{j,X}}
\le\sqrt{\tfrac23B\beta}
+\sqrt{44t_1}\left(
\sqrt{E(n)}+
\sqrt{2n^{-8}+\frac{2^{13}\sqrt{n\log n}}B}\right).}
\tag{59}
$$

All subdensities remain unnormalized.

Take

$$
n=\left\lceil (2^{160}t_1)^{1/6}\right\rceil,\qquad
B=2^{32}t_1\sqrt{n\log n}.
$$

Even the weaker tail $E(n)\le2^{133}n^{-6}$ gives $E(n)\le2^{-27}/t_1$,
$2n^{-8}<2^{-212}/t_1$, and the last clipping term equals $2^{-19}/t_1$. Since
$\sqrt{44}<7$, the error in (59) is less than

$$
7(2^{-13}+2^{-9})=119/8192<1/64.
\tag{60}
$$

Write $f=1+\log t_1$. Elementary bounds give $n<2^{28}t_1^{1/6}$, $\log n<20f$,
and $\sqrt{n\log n}<2^{17}t_1^{1/12}\sqrt f$. Since $f\le30t_1^{1/30}$,

$$
B<2^{52}t_1^{11/10}.
\tag{61}
$$

For the fixed-length schedule, $\sqrt{Z^{\rm term}_{j,X}}>1/40$. Equations
(59)–(60) imply

$$
\sqrt{\tfrac23B\beta}>1/40-1/64>1/128,\qquad
\beta>\frac{3}{32768B}>\frac{2^{-14}}B.
$$

Charging each weight by $t_1/X$ and using (61) proves

$$
\boxed{\#\mathcal S>2^{-66}t_1^{-21/10}X
\qquad(X\ge2^{2^{100}}t_1).}
\tag{62}
$$

This yields the improved target exponent while retaining a direct count of
distinct integers. No additional density-existence theorem is used.
