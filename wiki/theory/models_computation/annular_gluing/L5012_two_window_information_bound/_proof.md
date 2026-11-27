---
name: theory/models_computation/annular_gluing/L5012_two_window_information_bound/_proof
title: "Uniform two-window bound and the absolute unit carry"
desc: "Exact horizon inequalities, a convexity estimate, and a source-size bound on the literal additive carry."
tags: []
sources: []
created: 2026-10-26T15:00:00Z
updated: 2026-10-26T15:00:00Z
---

# Uniform two-window bound and the absolute unit carry

***

This is an author-recorded proof of the [claim](_index.md). All prefixes
below belong to one positive odd integer orbit. Put
\(w_t=19t-10A_t\), \(j_t=\max\{s\ge t:A_s\le A_t+H_{16}(n_t)\}\),
and \(\mu_t=\max_{t\le s\le j_t}w_s\). Then
\(\lambda_{16}(n_t)=\mu_t-w_t\). Write \(J=j_0\), \(T=j_1\),
\(\rho=19/10\), and \(\alpha=\log_2 3\).

## Exact window inequalities

By [[theory/models_computation/annular_gluing/L5007_finite_horizon_defect/_index|L5007's event restriction]],
positive defect forces \(a(m)=1\) and \(T>J\). Since \(m\ge33\),
\(Sm/m\le50/33\). The integer comparison \(50^{16}<33^{16}2^{10}\)
gives

\[
A_1+H_{16}(Sm)-H_{16}(m)\le11,\qquad
T-J\le11,\qquad w_T-\mu_0\le99.
\]

The number 11 includes the floor correction: at \(m=39\), the first
budget extension is \(1+94-84=11\). Consequently
\(16K<A\le16K+11\).

The unit carry is

\[
E_t=\sum_{i<t}\log_2\left(1+\frac1{3n_i}\right),\qquad
\log_2 n_t=K+\alpha t-A_t+E_t.
\]

For \(n_i\ge33\), \(\log_2(3+1/n_i)<8/5\), by the exact comparison
\((100/33)^5<2^8\). Using \(B\le16\log_2 n_T\), endpoint rank
nondecrease, and the 99-bit walk bound gives

\[
16K<A\le16K+11,\qquad
B<16\left(K+\frac85T-A\right),\qquad
\rho u-B>\frac3{10}T-\frac{99}{10}.                 \tag{1}
\]

Here \(u>0\). Indeed \(A<K+(8/5)T\) follows from \(n_T\ge33\),
so \(T>(75/8)K>46\); \(u=0\) in (1) would force \(T<33\).

## A uniform profile estimate

Put \(L=T+u\), \(S=A+B\), \(a=8/5\), \(d=2\rho-a=11/5\),
and \(h=99/10\). The last two inequalities in (1) imply

\[
T>\frac{A-K+B/16}{a},\qquad \rho L>dT+B-h.
\]

Substitute \(B=S-A\). The coefficient
\(15d/16-a=37/80\) is positive, so the lower bound \(A>16K\)
can be used with its correct direction. Simplification gives

\[
2L-S>\frac{65K-198}{19}+\frac{87}{608}S.              \tag{2}
\]

For \(0<p<1\), the binary relative entropy
\(D_2(p\Vert1/2)\) has second derivative
\(1/[p(1-p)\ln2]\ge4/\ln2\) and vanishes with its first derivative
at \(1/2\). Integration and continuity at the endpoints give
\(D_2(p\Vert1/2)\ge2(p-1/2)^2/\ln2\).
Since \(T I(A/T)=A D_2(T/A\Vert1/2)\), weighted Cauchy yields

\[
\mathcal C=T I(A/T)+u I(B/u)
\ge\frac{(2T-A)^2}{2A\ln2}+\frac{(2u-B)^2}{2B\ln2}
\ge\frac{(2L-S)^2}{2S\ln2}.                         \tag{3}
\]

Let \(q=(65K-198)/19>0\), \(z=87/608>0\). Equations (2)--(3)
and \((q+zS)^2/S\ge4qz\) imply \(\mathcal C>2qz/\ln2\).
The series

\[
\ln2=2\sum_{j\ge0}\frac{3^{-2j-1}}{2j+1}
\]

is greater than \(2/3\). Bounding all denominators in its tail by 3
gives the strict upper bound \(2/3+1/36=25/36\). Hence

\[
\mathcal C>\frac{10179}{7220}K-\frac{77517}{18050}
>\frac75K-\frac{43}{10}.                            \tag{4}
\]

For fixed positive block lengths and totals, there are
\(\binom{A-1}{T-1}\binom{B-1}{u-1}\) valuation words, each of weight
\(2^{-A-B}\) under independent geometric valuations. The binomial
entropy inequality \(\binom{A}{T}\le2^{A H_2(T/A)}\), obtained by
bounding one term in the binomial expansion of 1, shows that their
total weight is at most \(2^{-\mathcal C}\). This is only a word-law
interpretation of (4).

## Absolute carry under no rank drop

Suppose every \(R_{16}(n_t)\), \(1\le t\le T\), is at least
\(R_{16}(m)\). L5007 gives \(\lambda_{16}(n)\le144\log_2n\), so

\[
m^{10}\le R_{16}(n_t)\le n_t^{154},\qquad n_t^{77}\ge m^5.
\]

Set \(\ell=\lfloor m^{5/77}\rfloor\). With the exact affine carry
\(2^{A_t}n_t=3^tm+C_t\),

\[
1+\frac{C_t}{3^tm}=\prod_{i<t}\left(1+\frac1{3n_i}\right),
\qquad E_t<\frac{t}{2\ell}.                         \tag{5}
\]

The strict bound uses \(\ln(1+x)<x\) and \(\ln2>2/3\). This step
uses the literal additive constant 1, not just small relative carry.
Writing \(k=\lfloor K\rfloor\), the shifted horizon satisfies
\(T<16k+27\). For \(k\ge256\), \(\ell\ge m^{5/77}/2\), and

\[
E_T<(16k+27)2^{-5k/77}<\frac1{10}.                   \tag{6}
\]

The final comparison holds at 256 because
\((10(16\cdot256+27))^{77}<2^{5\cdot256}\). Its left side decreases
thereafter: \(16/(16k+27)<(5/77)(2/3)<(5/77)\ln2\).

## Refined profile bound

Whenever \(E_T<1/10\), take \(a=317/200>\alpha\),
\(e=1/10\), and keep \(\rho=19/10\), \(h=99/10\).
The rational slope inequality follows from \(3^{200}<2^{317}\).
The exact endpoint identity gives

\[
A>16K,\qquad B<16(K+aT-A+e),\qquad
\rho u-B>(\rho-a)T-e-h.
\]

With \(d=2\rho-a\), eliminate \(T\) from
\(T>(A-K+B/16-e)/a\) and \(\rho L>dT+B-e-h\).
Again \(15d/16>a\). Substituting \(A>16K\) gives

\[
2L-S>qK+zS-r,\quad
q=\frac{22600}{6023},\quad z=\frac{3483}{24092},\quad
r=\frac{64286}{6023}.
\]

Since \(qK-r>0\) for \(K>5\), (3), AM--GM and \(\ln2<25/36\)
yield

\[
\mathcal C>\frac{56675376}{36276529}K-
\frac{4030346484}{906913225}>\frac{39}{25}K-\frac{89}{20}.
\]

This proves all stated implications. It supplies neither a low-residue
count nor a bound on the entire unpaid cost of an integer orbit.
