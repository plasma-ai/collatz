---
name: tao_2019_almost_all_orbits/proposition_1_17
desc: |
  Tao Proposition 1.17: characteristic-function decay at primitive frequencies, uniform in depth and frequency.
tags: []
sources:
  - https://arxiv.org/abs/1909.03562v7
created: 2026-09-11T00:00:00Z
updated: 2026-10-05T06:03:24Z
---

# tao_2019_almost_all_orbits/proposition_1_17

***

Source: Terence Tao, *Almost all orbits of the Collatz map attain almost
bounded values*, arXiv:1909.03562v7, 16 July 2026. The
[held PDF](tao_2019_almost_all_orbits.pdf) is identified byte-for-byte on the
[source card](_index.md). All page numbers below are both printed and
one-based file pages. The 2022 publisher edition has not been compared.


## Source objects and conventions

As on page 1, $\mathbb N=\{0,1,2,\ldots\}$.
For $a\in\mathbb N+1$, page 4 defines the map
$\operatorname{Aff}_a:\mathbb R\to\mathbb R$ by
$\operatorname{Aff}_a(x)=(3x+1)/2^a$. Page 5 composes a tuple
$(a_1,\ldots,a_n)$ in chronological order, with
$\operatorname{Aff}_{a_1}$ acting first and $\operatorname{Aff}_{a_n}$ last.
Its offset is the function $F_n:(\mathbb N+1)^n\to\mathbb Z[1/2]$ in (1.5):

$$
F_n(a_1,\ldots,a_n)=\sum_{j=1}^{n}3^{n-j}2^{-a_{[j,n]}},
\qquad a_{[j,k]}=\sum_{i=j}^{k}a_i.
$$

The interval-sum notation is (1.6), for $1\leq j\leq k\leq n$;
$\mathbb Z[1/2]=\{M/2^a:M\in\mathbb Z,\ a\in\mathbb N\}$.
Definition 1.7 on pages 5–6 uses $\mathbf{Geom}(\mu)$, $\mu>1$, for the
positive-integer geometric law

$$
\mathbb P(\mathbf{Geom}(\mu)=a)
=\frac1\mu\left(\frac{\mu-1}{\mu}\right)^{a-1},
\qquad a\geq1.
$$

A superscript $n$ on this law denotes $n$ independent, identically
distributed copies, and $\equiv$ between random variables denotes equality
in distribution. Thus $\mathbf{Geom}(2)$ has mass $2^{-a}$ at $a\geq1$.

Page 9 defines the Syracuse random variable in (1.22):

$$
\mathbf{Syrac}(\mathbb Z/3^n\mathbb Z)
\equiv F_n(\mathbf{Geom}(2)^n)\pmod{3^n},
\qquad n\in\mathbb N.
$$

Reduction here is the ring homomorphism $\mathbb Z[1/2]\to\mathbb Z/3^n\mathbb Z$:
powers of $2$ in denominators are inverted modulo $3^n$. The object is a
random residue, not the orbit of a specified positive integer. Page 10
states that at $n=0$ its value is $0\pmod1$ with probability one.

## Statement

**Proposition 1.17, page 12, display (1.28).** For every fixed $A>0$ there
is a constant $C_A$ such that, for every integer $n\geq1$ and every
$\xi\in\mathbb Z/3^n\mathbb Z$ not divisible by $3$,

$$
\left|\mathbb E\exp\left(
-\frac{2\pi i\xi\,\mathbf{Syrac}(\mathbb Z/3^n\mathbb Z)}{3^n}
\right)\right|\leq C_A n^{-A}.
$$

The source writes the estimate as $\ll_A n^{-A}$. Section 2 on pages
13–14 defines $X\ll_A Y$ to mean $|X|\leq C_A Y$, and the paragraph
immediately after (1.28) expressly makes the constant uniform in both
$n$ and $\xi$, with dependence on $A$ permitted. No numerical value for
$C_A$ is supplied by the statement. The allowed frequencies are precisely
the residues not divisible by $3$; the zero frequency is not included.
There is no digit-block hypothesis in Proposition 1.17.

**Notation translation.** The source uses a negative exponential sign.
For the positive-sign notation $e_q(t)=\exp(2\pi i t/q)$ used by the named
consumers, the corresponding absolute-value statement follows by replacing
$\xi$ with $-\xi$, which is still in the stated frequency domain. This
only translates the sign convention; it does not identify a different
random variable with the source's $\mathbf{Syrac}$.

## Related source statements and consumption

[Proposition 1.14](proposition_1_14.md) gives the fine-scale oscillation
form. [Remark 1.18](remark_1_18.md) records the source's asserted
relationship between the two forms, with its scale-zero boundary explicit.
[Lemma 1.12](lemma_1_12.md) is the recursion for the same finite random
variables. These are source statements, not new results about a corpus model.

The [[../wiki/research/g2_divergence/b2/tao_consumption_map_l434/leads/headline_decay_pin/_index|headline_decay_pin
lead]] and [[../wiki/research/g2_divergence/b2/tao_consumption_map_l434/doors/character_sum_import/_index|character_sum_import
door]] ask for the frequency range, decay rate and uniformity pinned here.
[[../wiki/theory/g2_divergence/b2/L434_tao_consumption_map/_index|L434's T4 row]]
records a class random variable and a unit-scaling identity. Those are
consumer-side objects and claims. Any use of this proposition for them must
state the object identification and retain the scope of the consumer's own
warrant; this extraction does not independently establish a class transfer.
Inhomogeneous offset-word functionals remain unsupported by this import.
The [character-sum scope map](character_sum_scope.md) collects the named
consumer roles and the remaining source-to-class distinctions.

## Reading coverage and proof pointer

**Read status: claims checked; proof not verified.** The domains, tuple
order, law, independence, modular reduction, characteristic-function sign,
frequency restriction, ranges and constants above were compared against
page images 1, 4–6, 9–10 and 12–14. The actual bound and its uniformity are
on page 12; the absolute-value reading of $\ll_A$ is on pages 13–14.
The comparison is an author check, not independent acceptance.

Page 13 directs the proof to Section 7. That proof was not audited.
The bounded statement reading supports the absence of a digit-block
hypothesis in this proposition; it makes no assertion about every statement
elsewhere in the paper, other editions, or successor literature. It also
does not verify orbit-to-random-law matching, first-passage/restart, or any
Collatz application beyond the source's stated objects.
