---
name: evertse_schlickewei_2002_quantitative_absolute_subspace/theorem_20_1
title: "Theorem 20.1: simultaneous absolute inequalities"
desc: "A count depending on dimension, form count, coefficient degree and saving exponent, with a strict Euclidean-height cutoff."
tags: []
sources:
- Evertse and Schlickewei, A quantitative version of the Absolute Subspace Theorem, 105-page author preprint linked with the 2002 publication.
created: 2026-10-27T17:25:42Z
updated: 2026-12-09T06:13:11Z
---

# Theorem 20.1: simultaneous absolute inequalities

[[evertse_schlickewei_2002_quantitative_absolute_subspace/_index|Source and edition]]

***

## Data and hypotheses

Use the Section 3 norms $N_{E,v}$ and absolute Euclidean height $H_2$ from
[[evertse_schlickewei_2002_quantitative_absolute_subspace/definitions|the definitions]].
Fix $n\ge2$, a number field $E$, a finite set $S\subset M_E$, and the
specified extensions of its absolute values to $\overline{\mathbb Q}$.
Let $(L_1,\ldots,L_r)$ be a rank-$n$ family of algebraic linear forms,
each with at least one coefficient equal to $1$.
For every $v\in S$ choose an independent tuple
$(L_1^{(v)},\ldots,L_n^{(v)})$ from this family and put
$\Delta_v=\|\det(L_1^{(v)},\ldots,L_n^{(v)})\|_v$.
Assume, for a positive integer $D$ and a real bound $H$,

$$
[E(L_i^{(v)}):E]\le D,\qquad H_2(L_i^{(v)})\le H
\quad(v\in S,\ 1\le i\le n).
$$

Here $E(L_i^{(v)})$ is the field of its coefficients; the normalization
makes it also the projective coefficient field. Fix $0<\delta\le1$ and
real exponents $e_{iv}$ with

$$
\sum_{v\in S}\sum_{i=1}^n e_{iv}\le-n-\delta,
\qquad \sum_{v\in S}\max_i e_{iv}\le n.
$$

Individual exponents need not be nonpositive. The second condition must
not be replaced by the later paper's different exponent convention.

## Conclusion

All nonzero $x\in\overline{\mathbb Q}^{n}$ satisfying both

$$
\max_{\sigma\in\operatorname{Gal}(\overline{\mathbb Q}/E)}
\frac{\|L_i^{(v)}(\sigma(x))\|_v}
 {\Delta_v^{1/n}N_{E,v}(\sigma(x))}
\le H_2(x)^{e_{iv}}
\quad(v\in S,\ 1\le i\le n)
$$

and

$$
H_2(x)>\max\{H,n^{2n/\delta}\}
$$

lie in a union of at most

$$
2^{3(n+8)^2}\delta^{-n-4}\log(4rD)\log\log(4rD)
$$

proper $\overline{\mathbb Q}$-linear subspaces, each defined over $E$.
This is containment in a union, not one common space for all solutions.
The bound has no explicit dependence on $[E:\mathbb Q]$ or $|S|$;
$r,D,H$ and the actual local systems still have to be supplied.
The source writes the domain without excluding zero, but its ratios have
nonzero denominators only for $x\ne0$; adjoining zero to the covered set
has no effect.

[[../wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/_index|L13494's proof page consumes this theorem in a section outside its claim]],
for a fallback rate that does not use the 2013 theorem: over
$\mathbb Q$ with $S=\{\infty,2,3\}$, $r=n+1$, $D=1$, $H=\sqrt n$ and
$\delta=1/200$.

[[../wiki/theory/g1_tower/L13502_depth_change_deviation_count/_index|L13502's proof page consumes this theorem in a section outside its claim]],
for a fallback count that does not use the 2013 theorem: over
$\mathbb Q$ with $S=\{\infty,2,3\}$, in every dimension $n$ from 2 to
$k+2$, with $r=n+1$, $D=1$, $H=\sqrt n$ and $\delta=1/400$.

## Coverage and version boundary

**Read status: claims checked in the author preprint; proof not verified.**
The hypotheses (20.1)–(20.8) and conclusion (20.9)–(20.11), printed/file
pp 90–91, were checked on images, with Section 3 pp 9–10 and normalization
p 2. Section 20 derives this from Corollary 2.2; its proof is not re-derived.
The introductory reference on p 90 to the extension in “(3.7)” points to
the wrong display: the extension is defined in (3.9) on p 10. This extraction
uses that actual definition and does not alter the held source.

The 2013 paper's comparison (3.8), p 523, uses $2^{3(n+9)^2}$ and its own
sup-height setup and endpoint. Those bytes do not change the preprint's
$2^{3(n+8)^2}$ here. Theorem 20.1 has not been compared with the 2002 journal edition.
