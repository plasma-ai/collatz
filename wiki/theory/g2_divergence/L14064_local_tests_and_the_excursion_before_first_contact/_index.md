---
name: theory/g2_divergence/L14064_local_tests_and_the_excursion_before_first_contact
desc: |
  Detect first contact from bounded observations at the ends
  and identify the limiting path in both survivor samples.
tags: []
sources: []
id: L14064
statement: |
  Take positive 1<x<=2^n n^512 without descent through n shortcut
  steps. A site is shared when reached at any date by a smaller
  positive start. Let S consist of starts with no site shared
  through n, and E of those in S whose first shared odd site
  exists and is the first odd site below x. For each epsilon>0
  there is a fixed M so that for all large n, membership in S
  can be decided up to epsilon times |S| errors using the first
  and last M of the n departure bits, the total number of ones
  and x modulo 3^M. For E the same holds with M additional bits
  after the n departures. For every fixed b>=0,
  even all n+b bits and x modulo any fixed power of three incur
  at least a positive multiple of |E| errors depending on b.
  Under the uniform law on either S or E, relative log_2 heights
  over n steps divided by
  sqrt((log_2(3)-1)n) converge as continuous interpolations to
  standard Brownian excursion. The joint limit with the scaled
  start is the product with a uniform law, even in conditional
  mean given the growing boundary observations below.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14061]
created: 2026-12-17T16:10:52Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14064_local_tests_and_the_excursion_before_first_contact

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14064_local_tests_and_the_excursion_before_first_contact/_proof|_proof]]: Localize smaller visitors and resample the middle.

***

Use the shortcut $T(x)=x/2$ at even inputs and $(3x+1)/2$ at
odd inputs. Write $J_i$ for the number of odd departures before
date $i$, $\ell=\log_2 3$, $a=1/\ell$, $h=H_2(a)$ and
$W=2^{hn}n^{510.5}$. Consider the population
$$
 D_n=\{1<x\le 2^n n^{512}: T^i x\ge x\ (0\le i\le n)\}.
$$
A site on the path from $x$ is shared if some integer in $[1,x)$
visits it at **any** nonnegative date. Write $H(x)$ for the first
shared date on the path from $x$, with value infinity in the
absence of contact. Use the two samples of
[[theory/g2_divergence/L14061_residue_coverage_in_height_intervals/_index|L14061]].
Take $S_n=\{x\in D_n:H(x)>n\}$ and its subset $E_n$ where the
first shared odd site exists and is the first odd site below $x$.
Both sizes have order $W$.

For each $\epsilon>0$ there is $M$ independent of $n$ such that
the following tests on $D_n$ err on at most $\epsilon W$ starts
for all sufficiently large $n$.

* For $S_n$ use $n,J_n,x\bmod3^M$ and only the departure bits in
  $[0,M)$ and $[n-M,n)$.
* For $E_n$ also use the departure bits in $[n,n+M)$.

For every fixed integer $e\ge0$ there is $c_e>0$ such that even with
all $n+e$ departure bits and $x\bmod3^D$, any test for $E_n$
makes at least $c_e W$ errors for all sufficiently large $n$
depending on $e$ and the fixed integer $D\ge0$.

Under the uniform law on either sample, linearly interpolate
$$
 \frac{\log_2(T^i x/x)}{\sqrt{(\ell-1)n}}
 \quad\hbox{at}\quad i/n,\qquad 0\le i\le n .
$$
These random functions converge weakly in $C[0,1]$ to standard
Brownian excursion. In particular, at $t/n\to u\in(0,1)$ the
limiting height is distributed as $\sqrt{u(1-u)}\|G\|$ for
$G$ a three-dimensional standard normal vector.

This determines the limiting visitor list transition in L14061.
Put $\chi=-\log_2(1-a)-h$. Suppose $t/n\to u\in(0,1)$.
At deadline $n$ the first $t$ departure bits are disclosed.
Each prefix selects a list of positive starts, allowed to include
$x$ itself. Success means that a visitor on the list reaches
$T^n x$ at any date. Let the list size $L$ satisfy
$$
 \frac{\log_2 L-h(n-t)-511\log_2 n}{\chi\sqrt{(\ell-1)n}}\to v.
$$
The optimal success probability tends to
$\Pr(\sqrt{u(1-u)}\|G\|\le v)$. No rate in this limit or conclusion
about a single infinite orbit is asserted.

## Growing observations at the two ends

Let $r_n=o(n)$, $d_n\ge0$ and $q_n\ge1$ be integers with
$r_n\ge0$, $q_n$ odd and $2^{d_n}q_n=o(n^{512})$. In either
sample reveal $J_n$, the first and last $r_n$ departure bits,
the $d_n$ bits starting at $n$ and $x\bmod q_n$. For any bounded
continuous functional of the interpolated path and $x/X$, its
conditional expectation given these data tends in $L^1$ to the
expectation under standard excursion times independent uniform
measure on $[0,1]$.

## Roadmap

The conclusion is about an average over observations. It does
not assert uniformity over individual observations of vanishing
probability or uniformity of $x\bmod q_n$. Indeed $x\equiv2\bmod3$
gives a smaller positive odd parent $(2x-1)/3$.
