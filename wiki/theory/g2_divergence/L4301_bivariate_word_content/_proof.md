---
name: theory/g2_divergence/L4301_bivariate_word_content/_proof
title: Proof of L4301
desc: |
  Author-recorded proof of L4301, including its hypotheses and scope.
tags: []
sources: []
created: 2026-10-26T11:47:25Z
updated: 2026-10-26T11:47:25Z
---

# Proof of L4301

***

**Verification.** Complete author-recorded argument; no independent whole-statement review is retained.

The polynomial $A$ is squarefree in characteristic zero and factors as

\[
X^O-Y^L=\prod_{m\mid d}\Phi_m(X^o,Y^l),
\]

where $\Phi_m(U,V)=V^{\varphi(m)}\Phi_m(U/V)$ denotes homogenization.
Since $\gcd(o,l)=1$, the Laurent monomial $T=X^o/Y^l$ extends to a
unimodular Laurent coordinate system. In that system the displayed factors,
up to units, are the irreducible polynomials $\Phi_m(T)$. No factor of
$A$ is $X$ or $Y$, so passing to the Laurent ring loses no factor.

By construction,

\[
E(X,Y)=\sum_{(r,h)}X^rY^h C_{r,h}(X^o/Y^l).
\]

The remaining Laurent weight of a monomial is $rl+ho$. If two such weights
are equal, then $(r-r')l+(h-h')o=0$; coprimality and $0\le r,r'<o$
force $r=r'$ and $h=h'$. Thus distinct groups cannot cancel modulo
$\Phi_m(T)$. The latter divides $E$ exactly when it divides every group
polynomial. Squarefreeness proves the asserted gcd formula.

The product is monic in $X$ and lies in $\mathbb Z[X,Y]$. Gauss's lemma
returns the divisibility to that ring. Specializing gives the numerical
divisor. It is nonzero at $(3,2)$, since $3^O\ne2^L$, so the residual
quotient is defined and exact. This does not bound that quotient.

If $E=0$, the group list is empty and every factor is included. If the
word has a zero, $m=1$ is excluded: every nonempty group polynomial has
positive value at one. A group containing just one monomial excludes every
cyclotomic factor and certifies $G=1$.

On the retained adjacent-level and distinct-tail words the evidence computes
the complete product, not just a formal factor guessed from repeated blocks.
The resulting $G=1$ on those finite inputs is not a statement about all
cross-level words.
