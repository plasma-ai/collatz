---
name: theory/g2_divergence/L14334_binary_followers_on_shorter_intervals
desc: |
  An elementary Fourier estimate counts binary followers in
  intervals of relative length down to exp(-W), with W larger
  than every fixed sublinear power of the word length. It does
  not exclude a fixed start following binary digits forever.
tags: []
sources: []
id: L14334
statement: |
  For S(x)=x+floor(x/8) let F_n consist of the integers
  0<=x<8^n with S^j(x) mod 8 in {0,1} for 0<=j<n. Put
  W(n)=n exp(-100000 sqrt(ln n)). For x uniform on F_n let
  mu be the law of (ux+v)/8^n modulo one, with u odd and v
  integral. Uniformly over all such integers u,v, for some
  absolute c>0 and all sufficiently large positive integers n,
  |mu_hat(t)|<=exp(-c (ln n)^2) for integers 1<=t<=8^(n/2)
  and the sum of |mu_hat(t)| for 1<=t<=ceil(exp(4W(n)))
  is at most exp(-c (ln n)^2). Here mu_hat(t) is the integral
  of exp(-2 pi i t y) against mu. Uniformly over circle intervals
  I with length |I|>=exp(-W(n)), the count of x in F_n with
  (ux+v)/8^n mod 1 in I is 2^n |I| (1+O(exp(-c (ln n)^2))).
  For all sufficiently large integers m and all integers
  0<=h<=W(m)/3 the number of x in F_(m+h) with 2<=x<8^m
  is 2^m 4^(-h) (1+O(exp(-c (ln m)^2))). The implied
  constants are absolute. [map: S(x)=x+floor(x/8)]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T00:42:34Z
updated: 2026-12-23T01:03:31Z
---

# theory/g2_divergence/L14334_binary_followers_on_shorter_intervals

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14334_binary_followers_on_shorter_intervals/_proof|_proof]]: A short polynomial relation at the real place leads to
relations of successively smaller degree by divisibility at
two. This forces many intervals with nonzero weighted sum.
One such interval between two strips identifies a frequency.

***

**The fraction of binary followers in each interval of length
at least $e^{-W(n)}$ agrees with the interval length up to a
relative error smaller than any fixed inverse power of $n$.**

## Statement

Put $S(x)=x+\lfloor x/8\rfloor$. A start follows binary digits
for $n$ steps if the last octal digit of $S^j(x)$ belongs to
$\{0,1\}$ for $0\le j<n$. Write $F_n$ for these starts in
$0\le x<8^n$. Use natural logarithms and set
$$
 A=10^5,\qquad W(n)=n\exp(-A\sqrt{\ln n}),\qquad
 T=\lceil\exp(4W(n))\rceil .
$$
For $x$ uniform on $F_n$, let $\mu$ be the law of $(ux+v)/8^n$
modulo one. Write $\widehat\mu(t)=\int e^{-2\pi i t y}\,d\mu(y)$.
The following estimates hold with some absolute $c>0$ and absolute
implied constants, uniformly for odd integers $u$ and integers $v$.

For all sufficiently large integers $n$,
$$
 \max_{1\le t\le8^{n/2}}|\widehat\mu(t)|\le e^{-c(\ln n)^2},
 \qquad
 \sum_{1\le t\le T}|\widehat\mu(t)|\le e^{-c(\ln n)^2},           \tag{1}
$$
with integral frequencies. Uniformly for intervals $I$ in
$\mathbb R/\mathbb Z$ of length $|I|\ge e^{-W(n)}$,
$$
 \#\{x\in F_n\mid (ux+v)/8^n\bmod1\in I\}
            =2^n|I|\big(1+O(e^{-c(\ln n)^2})\big).              \tag{2}
$$
For all sufficiently large integers $m$, uniformly over integers
$0\le h\le W(m)/3$,
$$
 \#\{x\in F_{m+h}\mid 2\le x<8^m\}
             =2^m4^{-h}\big(1+O(e^{-c(\ln m)^2})\big).          \tag{3}
$$

## What it says

For any fixed $b<1$, $W(n)/n^b\to\infty$, whereas $W(n)/n\to0$.
Thus the intervals in (2) can be shorter than $e^{-C n^b}$
for every fixed $0<b<1$ and $C>0$. Multiplying by the inverse
of an odd step modulo $8^n$ turns a progression into a cyclic
interval, so (2) counts followers on any such progression of
length between $8^n e^{-W(n)}$ and $8^n$.

## What it does not give

The sum in (1) starts at frequency one. The result allows spatial
translations but gives no such sum on an arbitrary translate
of the frequency range. It gives no relative estimate down to
$e^{-\delta n}$ for fixed $\delta>0$. Even at the shortest length
in (2) the expected count grows exponentially. One exceptional
integer following binary digits forever would not contradict it.

## What was on file and what is new

[[theory/g2_divergence/L14056_short_intervals_for_binary_followers/_index|L14056 (1)]]
bounds the Fourier sum on an arbitrary progression of odd step
and length $\lfloor e^{C n^b}\rfloor+1$, omitting a largest
term. Its interval count uses fixed $0<b<1$ and gives relative
error $O_{a,b,C}(n^{-a})$ for each fixed $a>0$. That argument
uses a theorem on sums of $S$-units in fixed dimension. Here a
polynomial of degree at most $18$ in one variable and a descent
in that degree give an elementary bound on the number of
intervals with nonzero weighted sum. This permits the longer
frequency sum from one and the smaller intervals in (2).
The counts in
[[theory/models_computation/burst_compression/L13722_folded_tapered_three_step_counts_and_centered_power_exceedance/_index|L13722 (a,b)]]
concern starts following the corresponding shortcut parity
blocks forever.

**The search behind "new".** A search on 2026-12-23 covered
the ledger, theory, research and library pages for binary
followers, short intervals, $9/8$ followers, $\mathrm{floor}(M/8)$,
$\mathrm{floor}(x/8)$, Fourier estimates for followers and
expressions of the form $8^n\exp(-C n^b)$. The comparison is
internal. No outside literature search was made.

## Standing

Proved at tier 0, recorded by Plasma AI. The argument comes
from a working text on finite binary followers. Separate Astra
readers, independent of the writer and of the author of this
card, checked the polynomial construction, the degree descent
and recovery of a frequency between two marked strips. The
proof here derives all three estimates, including the residue
formula and the numerical inequalities. No independent
verification record is filed.

**Dependency roles.** The proof is elementary and self-contained.
The linked results describe related questions and methods.

## How to verify

In the [[theory/g2_divergence/L14334_binary_followers_on_shorter_intervals/_proof|proof]],
check the common denominator for both signs of the aligned
exponents. In the descent track the first nonzero coefficient
of the truncated product and the powers of two lost on reversal.
In the frequency count verify that the recorded gap has nonzero
weighted sum and has a full marked strip at each end.

## Roadmap

[[theory/g2_divergence/L13773_block_collision_reduction_of_the_two_block_problem/_index|L13773]]
identifies survival from one fixed integer $x\ge2$ with the
existence of a positive shortcut orbit in the language of
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960]].
For that question a lower bound tending to infinity for the
least member of $F_n$ above one would suffice. The counts here
allow this member to stay bounded.
