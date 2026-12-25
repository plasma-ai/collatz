---
name: theory/models_computation/tao_power_rate/L14549_long_repeats_before_descent/_proof
desc: |
  Count inverse words in short blocks with revealed bits fixed.
  The conditional entropy loss excludes a repeated interval.
  Interpolate polynomials on typical height intervals to bound
  divisibility at each prime.
tags: []
sources: []
created: 2026-12-24T05:54:10Z
updated: 2026-12-24T05:54:10Z
---

# theory/models_computation/tao_power_rate/L14549_long_repeats_before_descent/_proof

***

For [[theory/models_computation/tao_power_rate/L14549_long_repeats_before_descent/_index|L14549]]
use the notation of the card. Entropies are in bits. The
arithmetic input is the maximum norm bound of L14301.

## 1. Inverting a prefix with revealed intervals

Consider a segment of $t=O(m)$ departures with random word
$W$ and endpoint $Y$. Suppose it is split at deterministic
dates into a bounded number of pieces, each with marginal word
entropy $l-o(m)$ for its length $l$. For a prescribed union
of $o(m)$ intervals containing $r$ positions let $U$ give
their letters. We claim
$$
                    H(W\mid Y,U)\le\nu(t-r)+o(m).              \tag{1}
$$

Fix an integer $K\ge1$. Split at piece boundaries and both ends
of each revealed interval. Tile free stretches by length $K$
blocks, leaving $o(m)$ untiled bits at fixed $K$. Reveal those
bits and each free block count $j$ at entropy cost at most
$t\log(K+1)/K+o_K(m)$, where $o_K(m)/m\to0$ for fixed $K$.

With these data, $Y$ and $U$ fixed, read the bits backwards.
A zero gives $E:z\mapsto2z$. A one gives $E$ followed by
$O:z\mapsto(z-1)/3$. The known letters give singleton choices.
Each free block has $\binom Kj$ choices with $K$ letters $E$
and $j\le K$ letters $O$. No concatenation has adjacent $O$'s.
The inverse formula in
[[theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_index|L14301]]
requires the offset to equal $Y$ modulo three to the power
of the total odd count, by integrality of the starting state.
Use unit weights there. Each fixed letter costs a factor one.
The maximum norm bound gives log count per list at most
$$
       o_K(m)+\sum_{\rm free\ blocks}
                   \max\{0,\log\binom Kj-\theta j\}.           \tag{2}
$$
The total inverse length is between $t$ and $2t$, so uniformity
at fixed $K$ suffices, using the trivial count at bounded lengths.

The entropy deficits from $K$ of the free blocks sum to $o(m)$
by subadditivity within each original piece. Each deficit is
relative entropy from uniform bits. Thus replacing the expectations
of the summands in (2) by fair block expectations costs $o_K(m)$
in total. Indeed if the deficits are $a_i$, Pinsker and Cauchy
bound the cost by $O(K\sum_i\sqrt{a_i})=o_K(m)$.

Under uniform bits $j$ has mean $K/2$ and variance $K/4$.
The summand is at most $\nu K+\theta|j-K/2|$, with mean at
most $\nu K+\theta\sqrt K/2$. Averaging (2) and adding the
count information gives
$$
 H(W\mid Y,U)\le\nu(t-r)+
 t\left(\frac{\theta}{2\sqrt K}+\frac{\log(K+1)}K\right)
 +o_K(m).
$$
Take the upper limit after subtracting $\nu(t-r)$ and dividing
by $m$, then send $K$ to infinity. This proves (1).

## 2. Propagating entropy

Let $H(x)=m-o(m)$ and put $h_t=m-\nu t$. For the dates of
part 3 we have $h_t\ge\delta m$. All states use $O(m)$ bits
since $Tz\le2z$. At zero, $\log x=m+o(m)$ in probability.
Indeed probability bounded away from zero below $2^{(1-\alpha)m}$
for fixed $\alpha>0$ would lose linear entropy on conditioning
on that event.

Suppose at date $t$ we have
$$
 H(Y_t)=h_t+o(m),\qquad
 \log Y_t=h_t+o(m)\ \text{in probability}.
$$
For fixed $\kappa>0$ any next $l\le h_t-\kappa m$ letters
have joint entropy $l-o(m)$. Restrict to $Y_t\le2^{h_t+o(m)}$
with probability $1-o(1)$, choosing a deterministic error by
convergence in probability. The discarded event costs $o(m)$
bits including the indicator. Equal words force the two inputs
congruent modulo $2^l$, since their difference is multiplied by
$3^J/2^l$ for $J$ ones. Thus each word leaves at most
$2^{h_t-l+o(m)}$ inputs on the retained event. Subtracting
the conditional entropy of the input proves the assertion.

Advance to the required date in a bounded number of pieces
of length $l\le\delta m/4$. In each piece its word $W$ has
just been shown to have entropy $l-o(m)$. Its count satisfies
$J=l/2+o(m)$ in probability. For any fixed deviation proportional
to $m$, the fair word probability is exponentially small by
the binomial tail. Positive limiting probability would cost
linear entropy. On the high probability event
$\log Y_t\ge h_t-o(m)$ all sites on the piece remain exponentially
large by $Tz\ge z/2$. Consequently
$$
       \log Y_{t+l}-\log Y_t=\theta J-l+o(1)
$$
there, by summing $\log(1+1/(3z))$ at odd departures.
This gives concentration at $h_{t+l}$ and the corresponding
upper entropy bound by counting the typical values.

By (1) on this single piece with $r=0$,
$H(W\mid Y_{t+l})\le\nu l+o(m)$. Since the endpoint and
word determine the input,
$$
 H(Y_{t+l})\ge H(Y_t)-H(W\mid Y_{t+l})
             \ge h_{t+l}-o(m).
$$
This closes the induction. Apply (1) to the entire prefix
with these pieces. This proves part 3.

## 3. Matches

If an exponential saving fails for single starts, there is
a subsequence with at least $2^{m-o(m)}$ exceptions. For
ordered pairs the corresponding bound is $2^{2m-o(m)}$.
Fix both dates, length $L$ and sign of a witness losing at
most a polynomial factor. Sample uniformly on this family.
In the pair case each marginal has entropy $m-o(m)$ and
the mutual information is $o(m)$, by the joint entropy and
the cardinality bound on each marginal.

Take $r=\lfloor\nu\epsilon m/8\rfloor$. On one path, if
the lag $p$ is below $r$, replace it by $p\lceil r/p\rceil$.
The first $r$ letters agree at the new lag up to the iterated
sign, since the last shift before comparison is below $r$
and $2r\le L$. The two $r$-words are now disjoint. For larger
lags or across paths simply take the first $r$ letters of
each copy.

Write $U,V$ for the resulting words in order of starting
dates, and $t$ for the start of $V$. Then $t\le N-L+r$,
so $h_t\ge\nu(L-r)$ exceeds $r$ by a linear margin. Part 3
and Section 2 apply with a sufficiently small fixed positive
date margin depending on $\epsilon$. Thus $H(V)=r-o(m)$.
Across paths this contradicts the mutual information bound
since either word determines the other. On one path $U$
lies in the first $t$ letters. Since $V$ is determined by
either $Y_t$ or $U$,
$$
                 H(U\mid Y_t)\le H(U)-H(V)=o(m).
$$
Part 3 therefore yields
$$
 \begin{aligned}
 H(x)&\le H(Y_t)+H(U\mid Y_t)+H(W_t\mid Y_t,U)\\
     &\le m-\nu t+\nu(t-r)+o(m)=m-\nu r+o(m),
 \end{aligned}
$$
again a contradiction. This proves part 1.

## 4. Large divisibility

First take one test at fixed dates, all data allowed to
vary with $m$. If there is no uniform exponential saving,
take the large family of pairs as in Section 3. For every
exception there is a prime $p\in S$ at which the value is
divisible by $p^{2h}$ with
$$
 h=\left\lfloor\frac{\epsilon m}{2|S|\log p}\right\rfloor,
 \qquad
 k=\min\left\{\lfloor h/d\rfloor,
       \left\lfloor\frac{\delta m}{2\log p}\right\rfloor\right\}.
$$
This includes zero. Fix a witnessing prime losing at most
a factor $|S|$ in cardinality.

A univariate polynomial of degree at most $d$ with a unit
coefficient at $p$ takes values divisible by $p^h$ only in
a union of at most $d$ classes modulo $p^k$. Otherwise
interpolate at $d+1$ qualifying representatives in distinct
classes. Every Lagrange denominator has valuation at most
$d(k-1)<h$, so all polynomial coefficients would have
positive valuation.

View $F$ as a polynomial in its second variable. One
coefficient polynomial in the first variable has a unit
coefficient at $p$ by primitivity. Either its value is
divisible by $p^h$, restricting the first input to at most
$d$ such classes, or the specialized polynomial has common
$p$-valuation less than $h$. Divide out that common power.
Divisibility by $p^{2h}$ before division still requires
at least $h$ digits afterwards, restricting the second
input to at most $d$ classes for each such first input.

By part 3 the pair of states is in a box with sides
$2^{h_t+o(m)},2^{h_{t'}+o(m)}$ with probability $1-o(1)$.
Both log lengths exceed $k\log p$ by a linear margin.
Thus qualifying pairs in this box number at most
$O_d(p^{-k})$ times its volume. The omitted event costs
$o(m)$ bits. This contradicts joint entropy
$h_t+h_{t'}+o(m)$ since applying a function separately
to each input cannot increase their mutual information.
This proves a uniform exponential saving for one test.
A union bound over $O(m^2)$ date pairs and up to $2^{cm}$
tests per pair proves part 2 by taking $c$ below one
third of the single-test exponent and reducing it further
for part 1 if necessary.

## 5. A pair of actual numerators

Let $X=(4/3)^n$ and
$m=\lceil\log(X(18n+1))\rceil=2\nu n+O(\log n)$.
A start with $n$ odd departures in $2n$ shortcuts ending
at $y\le18n+1$ satisfies
$$
                   4^n y=3^n x+B,\qquad B\ge0.
$$
Hence $x\le Xy\le2^m$ and $2n\le N$. For a threshold
$\alpha n$ apply parts 1 and 2 with $\epsilon=\alpha/2$
for large $n$, since $m<2n$. A failure on either single
arm costs at most $2^{(1-c)m}2^m$ pairs. For the date
lists take any exponent in $n$ below $2\nu c$ and sum
also over $y$. The number of exceptional pairs is at
most $O(n\,2^{(2-c)m})$. The weight $3^n/16^n$ equals
$3^{-n}X^{-2}$, proving the application.

When testing the actual numerators at date zero, substitute
$4^ny-3^n Z$ and $4^ny-3^n Z'$ first. Use part 2 only on
nonzero polynomials after removing their integer content.
For example the difference $B'-B=3^n(x-x')$ forces a
factor $3^n$ for every pair, regardless of the digits.
