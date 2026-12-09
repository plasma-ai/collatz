---
name: theory/g2_divergence/L4706_drop_charged_occupancy/_proof
title: Proof of drop-charged occupancy
desc: Dropping visits pay a distinct low arrival; non-dropping visits have an entropy-thin parity word.
tags: []
sources: []
created: 2026-10-27T17:11:09Z
updated: 2026-12-09T08:21:53Z
---

# Proof of drop-charged occupancy

***

Let k=m+1 and Y=2^(49m/50), with m>=98. A visit x_t in the shell either
has x_(t+s)<Y for some 1<=s<=k or stays at least Y through those k steps.

## Dropping visits

Charge a dropping start to its first such arrival t+s. One arrival has at
most k possible starts. Distinct arrival times have distinct positive integer
values below Y, so there are at most kY dropping starts. This is a bound on
one orbit; a density of admissible residues cannot replace it.

## Non-dropping visits

For o odd steps the exact multiplicative forcing identity gives

$$x_{t+k}=x_t\frac{3^o}{2^k}
\prod_{\substack{t\le i<t+k\\x_i\text{ odd}}}
\left(1+\frac1{3x_i}\right).$$

The product is at most exp(k/(3Y))<2. For the last inequality, already
Y>2^(m/2), and (m+1)/(3*2^(m/2))<1/2 at m=98 and decreases thereafter;
exp(1/2)<2. Comparing the endpoints gives

$$Y\le x_{t+k}<2^{m+2}\frac{3^o}{2^k},\qquad
\frac ok\ge\frac{49m/50-1}{(m+1)\log_2 3}\ge\frac35.$$

Indeed log_2 3<8/5, since 3^5<2^8, and
49m/50-1 >= (24/25)(m+1) for m>=98.

A length-k parity word determines one residue modulo 2^k. To see this
directly, the affine identity is 2^k x_(t+k)=3^o x_t+B; since 3^o is odd,
it determines x_t modulo 2^k. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Every shell value is smaller than 2^k,
so distinct values in the shell have distinct words. The number of words
with at least 3k/5 odd bits is at most 2^(k h(3/5)), where h is binary
entropy. This binomial-tail bound follows by assigning Bernoulli weight
p=3/5: every counted word has weight at least p^(pk)(1-p)^((1-p)k),
and the total weight is at most one.

The exact integer inequality

$$5^{50}<2^{69}3^{30}$$

is equivalent to h(3/5)<49/50. Thus the non-dropping count is less than
2^(49k/50)<2Y. Adding the two classes proves
N_m<=(m+3)2^(49m/50).

## Summability and forcing

For the finitely many smaller shells use N_m<=2^m. Summing the geometric
upper bounds gives an absolute C with

$$\#\{t:x_t<Y\}\le C Y^{49/50}(1+\log Y),\qquad
\sum_t\frac1{x_t}<\infty.$$

Distinct positive integers also imply x_t tends to infinity: a finite
interval can contain only finitely many states. The exact identity

$$n+S_L=n\prod_{\substack{i<L\\x_i\text{ odd}}}
\left(1+\frac1{3x_i}\right)$$

therefore gives a finite positive limit sigma=n+S_infinity. Finally
P_L=x_L/(n+S_L) tends to infinity.

For the positive 3x-1 map the multiplicative factors are
1-1/(3x)<=1, so the occupancy argument is stronger; its positive cycles
violate distinctness. For 5x+1 the critical odd fraction is
1/log_2 5<1/2. Non-dropping words are no longer an entropy-thin upper
tail. No quinary conclusion is inferred.
