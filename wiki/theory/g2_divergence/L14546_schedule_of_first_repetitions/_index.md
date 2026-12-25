---
name: theory/g2_divergence/L14546_schedule_of_first_repetitions
desc: |
  The first positions of repeated words at different lengths
  constrain each other. Charging the union of the later copies
  bounds the logarithmic density of early repetitions and
  couples the lower and upper limits of the first positions
  divided by word length.
tags: []
sources: []
id: L14546
statement: |
  Assume the rational Subspace Theorem at infinity, 2 and 3.
  Use T(2v)=v and T(2v+1)=3v+2 on positive integers. From one
  fixed start write x_i=T^i x. Use either of two words.
  (i) If the parities are a concatenation of 101 and 110,
  each triple is one letter. Count equality or exchange of
  the two letters throughout a word. Set beta=ln 8/ln(9/8).
  (ii) If liminf (ln x_i)/i>0, use single parities with
  equality only and beta=ln 2/ln(3/2). If the odd frequency
  tends to alpha with 3^alpha>2 one can instead take
  beta=ln 2/ln(3^alpha/2).
  Let b(n) be the first zero-based start of a length-n word
  with an earlier match. Put A=liminf b(n)/n, B=limsup b(n)/n.
  Then A>=beta. If B is finite, A>beta and
  B>=A(A+1)/(A-beta). Always B>72.605617 in (i) and
  B>8.723411 in (ii). For t>beta let D be the lesser of
  1 and sup over beta<r<=t of ln(t/r)/ln((r+1)/(r-beta)).
  The sum of 1/n over b(n)<=tn in N<=n<=RN divided by ln R
  has successive upper limits first in N then in R at most D.
  The same holds from 1 to R as R tends to infinity.
  For all sufficiently large integers N, at one length n
  among 4N,6N,10N,15N all starts 0 through 4n in (ii) are
  distinct at that length. In (i) all starts 0 through 36n
  are distinct up to exchange at one such length, even for
  varying positive starts with only the first 555N triples
  prescribed to be 101 or 110 and (x+7)/2<=2^(5N/2).
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-24T05:48:52Z
updated: 2026-12-24T05:49:04Z
---

# theory/g2_divergence/L14546_schedule_of_first_repetitions

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14546_schedule_of_first_repetitions/_proof|_proof]]: Partition a prefix using earliest occurrences up to the
allowed exchange. Bound the union of later copies by the
height estimate for repeated summands. Merge those copies
and count the lengths each component represents.

***

**At arbitrarily large lengths $n$ the first $72n+1$ starts
in a hypothetical infinite word of triples give distinct
length-$n$ words even up to exchange of the two triples.**

## Statement

Assume the rational Subspace Theorem at infinity, 2 and 3.
Let $T(2v)=v$, $T(2v+1)=3v+2$ and $x_i=T^i x$ for a fixed
positive integer $x$. Record 1 for odd inputs and 0 for even.
Use either of the following conventions.

* **Triples.** Assume the entire word consists of triples
  $101$ and $110$ starting at zero. Each triple counts as
  one letter. Compare by equality or by exchanging the two
  letters throughout one of the words. Set
  $\beta=\ln 8/\ln(9/8)$.
* **Single steps.** Assume $\liminf_{i\to\infty}(\ln x_i)/i>0$.
  Each parity counts as one letter. Compare by equality alone.
  Set $\beta=\ln 2/\ln(3/2)$. If the fraction of odd inputs
  tends to $\alpha$ with $3^\alpha>2$, the conclusions also
  hold for $\beta=\ln 2/\ln(3^\alpha/2)$.

Let $b(n)$ be the least $j$ for which the length-$n$ word
starting at $j$ matches one starting at some $0\le i<j$.
Overlap is allowed. Write $\rho=\beta+1$ and put
$$
 A=\liminf_{n\to\infty}\frac{b(n)}n,\qquad
 B=\limsup_{n\to\infty}\frac{b(n)}n .
$$

**(1) Limits.** We have $A\ge\beta$. If $B$ is finite then
$$
 A>\beta,\qquad B\ge\frac{A(A+1)}{A-\beta}.
$$
In all cases $B\ge(\sqrt\beta+\sqrt\rho)^2$. This exceeds
$72.605617$ for triples and $8.723411$ for single steps.

**(2) Lengths with early matches.** For $t>\beta$ set
$$
 d(t)=\sup_{\beta<r\le t}
 \frac{\ln(t/r)}{\ln((r+1)/(r-\beta))}.
$$
For $R>1$ put
$$
 H_t(N,R)=\frac1{\ln R}
 \sum_{\substack{N\le n\le RN\\ b(n)\le tn}}\frac1n .
$$
Both $\limsup_{R\to\infty}H_t(1,R)$ and
$\limsup_{R\to\infty}\limsup_{N\to\infty} H_t(N,R)$
are at most $\min(1,d(t))$. The following bounds apply
with the base choice of $\beta$ for each clock.

| Clock | $t$ | Upper bound |
| --- | ---: | ---: |
| Triples | 18 | 0.003 |
| Triples | 36 | 0.30 |
| Triples | 72 | 0.99 |
| Single steps | 4 | 0.322 |
| Single steps | 8 | 0.90 |

For $\beta<t<(\sqrt\beta+\sqrt\rho)^2$ some fixed $R>1$
gives a length with $b(n)>tn$ in every sufficiently late
interval $[N,RN]$.

**(3) Four lengths.** For all sufficiently large integers $N$,
one of $n=4N,6N,10N,15N$ has the following property. For
triples, all length-$n$ words starting at $0,\ldots,36n$
are distinct up to exchange. This holds uniformly even if
the start varies with $N$, provided $(x+7)/2\le 2^{5N/2}$
and the first $555N$ triples are all $101$ or $110$.
For single steps the distinctness holds at $0,\ldots,4n$
on the fixed orbit, using only its first $75N$ steps.
The selected length can depend on the word.

## Scope

[[theory/g2_divergence/L13623_stammering_and_linear_complexity_two_block/_index|L13623]]
gives height bounds for a single stammer and lower bounds
for factor complexity.
[[theory/g2_divergence/L14402_factor_counts_and_initial_height/_index|L14402]]
counts factors at one proportional length. Here the first
matches at different lengths share a bound on the union of
their later copies. The conclusions give no effective
starting threshold. For single steps on a distinct orbit
with $\ln x_i=o(i)$, elementary divisibility already gives
$b(n)/n\to\infty$. The estimates do not treat every
oscillating growth rate.

## Standing

Author-recorded at tier 0. The [proof](_proof.md) derives
the union estimate and the schedule bounds. The numerical
comparisons use rational inequalities in the proof.

**Dependency roles.** The repeated summands proposition T3
in `paper/parts/p07_machinery/separation_lemmas.tex`
charges a generator once over all its occurrences. It uses
the [[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem]]
over the rationals. The partition adapts the first-occurrence
argument in [[theory/g2_divergence/L14402_factor_counts_and_initial_height/_proof|the proof of L14402]].
No conclusion of L14402 is assumed.

## How to verify

Check the overlap argument before sending the mesh size
to zero. The number of generators must remain bounded
while applying T3. For finite triples the last output
may be even. In (1) check the bound on the number of
intervals needed after truncation. In (2) keep $R$ fixed
while taking the first limit.

## Roadmap

For [[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|the open exclusion of an infinite word of these triples]],
a bound forcing early repeats at more lengths than (2)
allows would suffice. The counting argument gives no
such upper bound on the first repetition.
