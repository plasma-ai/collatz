---
name: theory/g1_tower/L8895_finite_prime_alphabet_h1_obstruction/_proof
title: "Proof: A finite prime alphabet fails on complete formal H1 words"
desc: "Constant even-run lengths force a residual root modulo every prime in any prescribed finite alphabet, while the formal word has tending pd depths."
tags: []
sources: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:20:00Z
---

# Proof: A finite prime alphabet fails on complete formal H1 words

***

Choose $g\ge1$ with $2^g\equiv1\pmod p$ for every $p\in S$;
for example take a common positive multiple of the $p-1$.
Set $d_j=j+\max(4,g)$ and $g_j=g$. With cumulative sums
$S_j=\sum_{i<j}d_i$ and $G_j=jg$, its complete source is

$$
 f(X)=1+\sum_{j\ge1}2^{G_{j-1}}(2^g-1)X^{S_j}.
$$

All nonconstant coefficients are divisible by every $p\in S$.
Since $S_j$ is quadratic in $j$ and $G_j$ is linear, the maximum
coefficient through degree $n$ has logarithm $O(\sqrt n)$.

Here is the full formal H1 check. At an odd position with $r$ odd
steps remaining in run $j$, the depth is $r$. The next odd run
starts $r+g$ steps later and has depth $d_j+1$. Present domination
requires comparison with that future point, hence

$$
 3r\ge3(d_j+1)-2(r+g),\qquad
 5r\ge3(d_j+1)-2g.
$$

Thus the depths of all late present-dominated odd positions tend to
infinity. An even position has depth zero and lies at most $g$ steps
before the next odd start; for large $j$ that start dominates it.
The discounted depth of future positions tends to minus infinity,
since elapsed time is quadratic in the run index and depth is linear.
Consequently each tail maximum is attained, so present-dominated
positions exist arbitrarily late. This proves H1 for the entire formal
word, not only for the odd-run starts.

Reduce the formal contact identity modulo $p\in S$.
Since $f\equiv1$, the polynomial $P(X,1)$ is divisible by
$X^{N+1}$ modulo $p$. Its degree is at most $L\le N$, so all
its coefficients vanish modulo $p$. Writing
$P(X,1)=\sum_{i=0}^L c_iX^i$ therefore gives

$$
 V(1)=\sum_{i=0}^L c_i2^i3^{L-i}\equiv0\pmod p.
$$

This argument includes $p=3$, because the clearing operation is
performed over the integers. A nonzero quadratic modulo $p$ with
root one is reducible; a lower-degree or zero image is not an
irreducible quadratic either.

The even prime cannot supply the desired alternative: for every
source with $f(0)=1$, formal contact gives $P(0,1)=0$, and
$V(1)\equiv P(0,1)\equiv0\pmod2$.
This barrier concerns fixed finite prime alphabets, not variable
primes or all methods of integer-root exclusion.

## Verification record

Author-recorded proof. Finite arithmetic checks supplement the stated
derivation; no independent verification or external value theorem is
asserted.
