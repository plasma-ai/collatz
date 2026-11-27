---
name: theory/g2_divergence/L11072_joint_source_class_extension/_proof
title: "Exact source-class extension with complete image costs \u2014 proof"
desc: "Complete author argument with its hypotheses, contents and scope."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Exact source-class extension with complete image costs — proof

***

This establishes [[theory/g2_divergence/L11072_joint_source_class_extension/_index|L11072 the stated result]] (author standing).


## Intrinsic extension

The definitions use images of lattices, so dependent contact rows cause no
ambiguity. If $\gamma>0$, choose $t\in L$ with $s(t)=\gamma$.
Every vector is uniquely $mt+r$, $r\in R$: subtracting the integer
$s(v)/\gamma$ times $t$ proves $L=R\oplus\mathbb Zt$.
If $j>0$, choose $w\in R$ with $f(w)=j$ and put $\tau=f(t)$.
Then $f(L)=j\mathbb Z+\tau\mathbb Z$, so $d=\gcd(j,\tau)$.
The equation $f(mt+r)=0$ is solvable precisely when $j\mid m\tau$,
or $j/d\mid m$. Thus

$$
t'=\frac jd t-\frac\tau d w,\qquad
L'=R'\oplus\mathbb Zt',\qquad \gamma'=\frac jd\gamma.
$$

Both divisions are exact. Subtracting a multiple of $t'$ gives the
displayed direct sum; changing the choices changes only its generator coset.
If $\gamma=0$, $L=R$ and no new contact creates a source value.
If $\gamma>0,d=0$, $f$ vanishes on $L$. If $\gamma>0,d>0,j=0$,
$f$ vanishes on $R$ but not on $t$, and $L'=R$. These are all branches.

## Actual-path modulus and complete content

For $b y_{n+1}=a y_n+M e_n$, let
$E_n(\beta)=\sum_{i=0}^h\beta_i e_{n-i}$,
$S_n(\beta)=\sum_{i=0}^h\beta_i y_{n-i}$ and
$L=\ker_{\mathbb Z}(E_{h+1},\ldots,E_{h+K})$.
Take $s=S_{h+1}$ and $f=E_{h+K+1}$, with every named transition
guarded by the same ordinary source. The integral recurrence gives
$b^KS_{h+K+1}=a^KS_{h+1}$. Since $a$ is odd and $b$ a power of two,
$b^K\mid s(L)$. For $\beta\in R$ the terminal pairing is zero, and
the next transition gives $bS_{h+K+2}=Mf(\beta)$. Since $M$ is odd,
$b\mid f(R)$. A new CRT source or a formal tail does not supply this guard.

For an independent integer row matrix $D$, let $g(D)$ be the gcd of
all maximal minors and put $g(\varnothing)=1$. In each formula below
the appended rows must also be independent. Integer column reduction,
or extension of a saturated kernel basis to a unimodular basis, gives

$$
\gamma=\frac{g(D;s)}{g(D)},\quad
d=\frac{g(D;f)}{g(D)},\quad
j=\frac{g(D;s;f)}{g(D;s)},\quad
\gamma'd=\gamma j.
$$

For example, in a unimodular basis adapted to $\ker D$, expansion in
the last block shows that the appended determinant ideal is $g(D)$
times the gcd of the new row on that kernel. This proves the ratios
with their full content. Dependent-row branches use the intrinsic images
above, not a ratio of zero determinant ideals.

## The projection ledger and the paid lift

In the regular branch put $V=\operatorname{span}_{\mathbb R}L$,
$\sigma=\|\operatorname{proj}_V s\|$,
$\rho=\|\operatorname{proj}_V f\|$,
$\rho'=\|\operatorname{proj}_{V\cap s^\perp}f\|$ and
$\sigma'=\|\operatorname{proj}_{V\cap f^\perp}s\|$.
The two Gram factorizations of the same pair give
$\rho\sigma'=\sigma\rho'$. Splitting a lattice basis into a kernel
basis and an image-generator lift gives its perpendicular height, hence

$$
\frac{\operatorname{covol}L'}{\operatorname{covol}L}=\frac\rho d,
\quad
\frac{\operatorname{covol}R'}{\operatorname{covol}R}=\frac{\rho'}j,
\quad
\frac{\gamma'/\sigma'}{\gamma/\sigma}=\frac jd\frac\rho{\rho'}.
$$

No covering radius follows from these volume identities. Write the full
price of L11065 as $P_K=V_K+T_K$, with
$V_K=\xi a|q|/b^{h+K+1}$, $T_K=cQ/a^K$,
$q=a^hB(b/a)$, $c=M/(a-b)$ and
$Q=(\|B\|_1+|B(1)|)/2$. Since $Q$ is a norm, the actual lift satisfies

$$
P_{K+1}(t')\leq \frac{j}{bd}V_K(t)
+\frac{j}{ad}T_K(t)+\frac{|\tau|}{d}P_{K+1}(w).
$$

Optimizing over $t'+R'$ may improve this bound but does not remove its
cost by definition. At fixed $h$, along regular steps,

$$
\prod_{k=0}^{K-1}\frac{j_k}{bd_k}
=\frac{\gamma_K}{\gamma_0b^K}\geq\frac1{\gamma_0}.
$$

Thus this scalar product alone cannot tend to zero. Signed cancellation
or a moving-window upper bound remains a separate open question.
The same-source price uses the original $y_0$ in $\xi$ and the integral
endpoint in the divisibility. The algebraic extension identity itself
applies to signed and native-five controls and proves no exclusion.
