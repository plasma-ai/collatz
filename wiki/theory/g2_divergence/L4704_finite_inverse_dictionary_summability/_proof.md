---
name: theory/g2_divergence/L4704_finite_inverse_dictionary_summability/_proof
title: Proof of finite inverse-dictionary summability
desc: Exact inverse congruences give a sublinear endpoint count; bounded block lengths transfer reciprocal summability to every state.
tags: []
sources: []
created: 2026-10-27T15:31:26Z
updated: 2026-10-27T15:31:26Z
---

# Proof of finite inverse-dictionary summability

***

The hypotheses and notation are those of the
[[theory/g2_divergence/L4704_finite_inverse_dictionary_summability/_index|claim]].
This is a complete author-recorded argument, without an independent review.

For a concatenation w of k dictionary blocks, put
p=a^(o(w)), q=2^(length(w)). Its affine equation is

$$q y=p x+B(w).$$

Since q is invertible modulo p, every integer endpoint y of this word
belongs to the one class `q^(-1) B(w) mod p`. The number of positive
members of that class at most X is at most X/p+1. Different words may
overlap; a union bound remains valid.

Apart from the first k endpoints, each endpoint of the specified orbit
has a k-block history. Because these endpoints are distinct ordinary
positive integers, their count is at most the size of the union of the
corresponding integer residue classes. Summing over the m^k ordered
dictionary choices gives

$$N(X)\le k+X\left(\sum_{w\in D}a^{-o(w)}\right)^k+m^k.
\tag{1}$$

This is where one ordinary orbit enters: multiplicities of formal words
are only an upper bound, while repetitions of actual states are forbidden.

Suppose m>=2 and choose
`k=max(1,floor(log X/log(m/sigma)))`. For large X, the two exponential
terms in (1) are bounded by constant multiples of X^delta, where

$$\delta=\frac{\log m}{\log(m/\sigma)}<1.$$

Changing the floor changes only constants depending on D. For m=1,
choose k of order `log X/log(1/sigma)`, so that X*sigma^k is bounded.
This gives N(X)=O_D(log X).

Let y_j be the block-start states; shifting from block endpoints to starts
changes at most one term. The dyadic-shell estimate

$$\sum_j\frac1{y_j}
\le N(1)+\sum_{h\ge0}\frac{N(2^{h+1})}{2^h}$$

is finite by either counting bound. Let E be the maximum dictionary word
length. Each positive-sign shortcut step sends x to a value at least x/2.
Every state in a block starting at y_j is therefore at least y_j/2^E,
and that block contributes at most E*2^E/y_j to the sum of reciprocals.
Thus `sum_t 1/x_t` is finite.

Finally write P_t=a^(o_t)/2^t and S_t=B_t/a^(o_t), so that
`x_t=P_t(x_0+S_t)`. An even step leaves S unchanged. An odd step gives

$$\frac{x_0+S_{t+1}}{x_0+S_t}=1+\frac1{a x_t}.$$

Multiplying, and using `log(1+u)<=u` for u>=0, bounds x_0+S_L above
uniformly. The nonnegative sequence S_L is increasing, hence convergent.
This completes the proof for a=3 and a=5. Neither sign-free formal word
growth nor a changing sequence of positive realizers was used.
