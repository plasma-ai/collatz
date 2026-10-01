---
name: library/stewart_2013_divisors_lucas_lehmer/theorem_1
desc: |
  Stewart's Theorem 1: an effective greatest-prime-factor bound for homogeneous
  cyclotomic values, with its parameter hypotheses and threshold dependencies.
tags: []
sources: []
created: 2026-09-11T00:00:00Z
updated: 2026-09-11T07:50:23Z
---

# library/stewart_2013_divisors_lucas_lehmer/theorem_1

***

Source: C. L. Stewart, *On divisors of Lucas and Lehmer numbers*,
[held preprint](stewart_2013_divisors_lucas_lehmer.pdf),
arXiv:1008.1274v1 [math.NT], 6 Aug 2010. The statement is on manuscript
p. 3, PDF page 3 (zero-based index 2), **display (7)**. The
[[library/stewart_2013_divisors_lucas_lehmer/_index|source digest records the holding and its reading coverage]].

The previous digest's display (8) attribution does not match this version:
display (8), on manuscript p. 4, is a following consequence for integer bases
and bounds \(P(a^n-b^n)\). This page retains the printed label **Theorem 1**
and extracts its cyclotomic statement. No journal-page concordance or comparison
with later versions has been established.

## Statement

Let \(\alpha,\beta\in\mathbb C\) satisfy

\[
(\alpha+\beta)^2\in\mathbb Z\setminus\{0\},\qquad
\alpha\beta\in\mathbb Z\setminus\{0\},\qquad
\alpha/\beta\text{ is not a root of unity}.
\]

There exists a positive number \(C\), effectively computable in terms of
\(\omega(\alpha\beta)\) and the discriminant of
\(\mathbb Q(\alpha/\beta)\), such that, for positive integer indices \(n>C\),

\[
P\!\left(\Phi_n(\alpha,\beta)\right)
>
n\exp\!\left(\frac{\log n}{104\,\log\log n}\right).
\tag{7}
\]

The printed exponent is \(\log n/104\log\log n\); the fraction above makes
the denominator grouping explicit. The constant is **104**, and both
\(n>C\) and the displayed inequality are strict. The index domain is the
positive-integer domain of \(\Phi_n\) defined below. No coprimality, positivity
of the two integer parameters, reality of \(\alpha,\beta\), or ordering of
their absolute values is a hypothesis of the printed theorem.

The statement specifies the two dependencies of an effective threshold; it
does not supply a numerical value of \(C\) here. No threshold is computed in
this extraction. As an explicit domain convention, one may enlarge the
threshold to exceed 2, so that the integrality statement below applies and
the logarithms in the displayed bound are defined. This is a restriction to
the same sufficiently-large-index conclusion, not a small-index assertion.

## Definitions and notation

On manuscript p. 1, \(P(m)\) denotes the greatest prime factor of an integer
\(m\), with the convention \(P(1)=P(0)=P(-1)=1\).

On manuscript p. 2, for a positive integer \(n\), arbitrary complex
\(\alpha,\beta\), and a primitive \(n\)-th root of unity \(\zeta\),

\[
\Phi_n(\alpha,\beta)
=\prod_{\substack{1\le j\le n\\ (j,n)=1}}
(\alpha-\zeta^j\beta).
\]

Here \((j,n)=1\) means \(\gcd(j,n)=1\). The source states on the same page
that \(\Phi_n(\alpha,\beta)\) is an integer for \(n>2\) if
\((\alpha+\beta)^2\) and \(\alpha\beta\) are integers. That integrality
statement was read; its cited reference was not followed.

On manuscript p. 3, \(\omega(m)\) is defined for positive integers \(m\)
as the number of distinct prime factors. The theorem nevertheless writes
\(\omega(\alpha\beta)\) without assuming \(\alpha\beta>0\). To make this
notation explicit, this page uses the usual extension
\(\omega(m)=\omega(|m|)\) for nonzero integers \(m\), so that
\(\omega(1)=\omega(-1)=0\). This sign convention is an explanatory
extension of the printed definition, not an additional source hypothesis.
Likewise, greatest prime factors for negative integers refer to their absolute
values, and \(\log\) is rendered as the natural logarithm. The theorem's
discriminant is that of the field \(\mathbb Q(\alpha/\beta)\), not a
replacement parameter such as \((\alpha-\beta)^2\).

## Lucas and Lehmer conventions

The earlier sequence definitions impose coprimality conditions that Theorem 1
does not impose. On manuscript p. 1, Lucas parameters have
\(\alpha+\beta\) and \(\alpha\beta\) nonzero coprime integers and
\(\alpha/\beta\) not a root of unity. The Lucas integers are

\[
u_n=\frac{\alpha^n-\beta^n}{\alpha-\beta},\qquad n\ge0.
\]

For Lehmer parameters, \((\alpha+\beta)^2\) and \(\alpha\beta\) are
nonzero coprime integers and \(\alpha/\beta\) is not a root of unity.
For positive integer \(n\), manuscript p. 1 defines

\[
\widetilde u_n=
\begin{cases}
\dfrac{\alpha^n-\beta^n}{\alpha-\beta},&n\text{ odd},\\
\dfrac{\alpha^n-\beta^n}{\alpha^2-\beta^2},&n\text{ even}.
\end{cases}
\]

The naming as Lehmer integers continues on manuscript p. 2. These definitions
provide sequence context; the object bounded in Theorem 1 is
\(P(\Phi_n(\alpha,\beta))\).

## Coverage and use

Read status: **claims checked**, author-recorded, for Theorem 1's hypotheses,
conclusion, constant and effective-threshold dependencies, together with the
definitions above. Every retained source clause was compared with page images.
The explicit notation conventions are distinguished from the printed text.

| Inspected material | Manuscript page | PDF page (zero-based index) |
| --- | --- | --- |
| Title/version; Lucas and Lehmer definitions; \(P\) | 1 | 1 (0) |
| Lehmer naming; \(\Phi_n\), primitive root and integrality statement | 2 | 2 (1) |
| \(\omega\); Theorem 1 and display (7) | 3 | 3 (2) |
| Display (8) distinction and its following threshold sentence | 4 | 4 (3) |
| §5, “Proof of Theorem 1,” heading and page number only | 15 | 15 (14) |

The proof begins in §5 on manuscript p. 15. Only that heading and page label
were inspected there; no proof text or proof dependencies were read. Proofs
are **not verified**. Display (2) was not re-extracted. No independent
source-fidelity acceptance or claim tier is asserted.

The
[[research/g2_divergence/coset_minimum_reduction_l568/leads/periodic_conductor_order_import/_index|periodic conductor order import lead cites this large-prime-factor bound and records its order-bound limitation]].
Any proposed use must instantiate the parameters, satisfy the theorem's
hypotheses, and address the effective-threshold range. The cited lead's Stewart
paragraph explicitly says that this does not bound \(\operatorname{ord}_M(2^S)\).
This extraction does not audit that paragraph's order argument or supply the
missing bridge from a large prime factor to the order estimate being sought.

## Retained source-statement review

Separately, the
[[library/stewart_2013_divisors_lucas_lehmer/evidence/verify/theorem_1/_index|retained examination reports a scoped source-statement PASS]]
for Theorem 1/display (7), necessary explicit definitions and the designated
source-facing consumer prefix. Supplied grouping, sign, absolute-value,
logarithm and threshold-enlargement conventions were assessed as labeled
additions; their mathematical equivalence was not established. Proofs,
numerical thresholds, order/application arguments and claim tiers remain
outside that decision. The linked record fixes the exact reviewed snapshots
and all reading, metadata and application limits; the author records above
remain attributed historical statements.
