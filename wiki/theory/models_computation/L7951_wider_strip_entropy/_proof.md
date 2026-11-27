---
name: theory/models_computation/L7951_wider_strip_entropy/_proof
desc: |
  Independent swaps in a rotation word give positive strip entropy;
  recurrence embeds the variants into a finite native record word.
tags: []
sources: []
created: 2026-10-27T13:35:37Z
updated: 2026-10-27T13:35:37Z
---

# theory/models_computation/L7951_wider_strip_entropy/_proof

***

Write $L=\log_2 a$ and choose
$0<d<d'<\min(\delta,1,L-1)$. All heights in the proof may be translated
by a constant; their range and increments are unchanged.

## Independent swaps

Start a mechanical walk in $[0,L)$, taking bit 0 when its current height is
at least 1, and bit 1 when it is below 1. Its increments are respectively
$-1$ and $L-1$, so it is rotation by $-1$ modulo $L$. Since $a$ is an odd
integer greater than one, $L$ is irrational.

At each height $h\in(1,1+d)$ its next two bits are 01. The original
intermediate height is $h-1\in(0,d)$. Replacing 01 by 10 changes this
intermediate height to $h+L-1\in(L,L+d)$ and leaves the final height
unchanged. Both two-step paths stay in $[0,L+d)$. Two eligible sites
cannot be adjacent: after the first zero step the base height is below
1. Consequently any subset of the eligible sites can be switched
independently, and different subsets give different words.

The rotation visits $(1,1+d)$ with frequency $d/L$. For completeness, for
each nonzero integer $r$ the average of
$\exp(2\pi i r(h-j)/L)$ over $0\le j<q$ tends to zero: its sum is a
geometric progression with ratio different from one and bounded numerator.
Trigonometric approximation above and below of an interval indicator then
gives its interval length divided by $L$ as the frequency. This is a fact
about a fixed irrational rotation, not a distribution hypothesis about a
Collatz orbit.

Thus the first $q$ letters have $t_q=dq/L+o(q)$ eligible sites whose two
letters are wholly inside the block. Switching them gives $2^{t_q}$
distinct words with common start and end height. Their ranges are less
than $L+d<L+\delta$, proving the language-count assertion.

## Factors of one finite word

Choose a starting phase avoiding all cutpoints of the finite base block.
There is an open interval about that phase on which the base word and all
the selected eligible sites persist. The base rotation visits that interval
infinitely often. Choose $2^{t_q}$ disjoint visits, separated by at least
$q+1$ steps, and at each insert a different variant. After each insertion
the height equals the base height again. Between insertions use the base
walk. This finite construction stays in $[0,L+d)$ and contains every
variant as a length-$q$ factor.

After the last insertion, continue the base walk until its height lies in
$(1+d,1+d')$, which is a nonempty interval within $[0,L)$. Replace its
next zero bit by a one and stop. The final height lies in
$(L+d,L+d')$, strictly above every previous height. The whole range is
less than $L+\delta$. This proves the asserted finite-word factor bound
and the strict maximum simultaneously, for every sufficiently large $q$.

## Native positive endpoints

For the resulting word $w$ of length $m$ with $k$ ones, affine composition
has the form

$$
T_w(x)=\frac{a^k x+r_w}{2^m},\qquad
r_w=c\sum_{j:w_j=1}2^j a^{\#\{i>j:w_i=1\}}.
$$

Choose any positive integer $y$ satisfying
$2^m y\equiv r_w\pmod{a^k}$. Such integers form a nonempty arithmetic
progression since 2 is invertible modulo $a^k$. Then
$x=(2^m y-r_w)/a^k$ is integral and has exactly the word's native
parities: inductively reducing the affine identity modulo 2 forces its
first parity, and division by that step leaves the same assertion for the
remaining word. The map preserves the nonpositive integers, so a positive
endpoint forces all its native predecessors to be positive.

The strict final height maximum says that for every nonempty suffix $v$,
$a^{k(v)}>2^{|v|}$. For $c=1$, the positive additive correction in each
suffix gives $y>x_i$ immediately, for every positive endpoint in the
class. For $c=-1$, the inverse value at a suffix of length $s$ is

$$
x_i=\frac{2^s y+R_s}{a^{k_s}},\qquad R_s>0.
$$

Taking $y>\max_s R_s/(a^{k_s}-2^s)$ in the same arithmetic progression
therefore makes every predecessor strictly smaller than $y$. This realizes
the word for either sign. Selecting this endpoint is an existence proof;
it supplies no bound for a separately prescribed endpoint.
