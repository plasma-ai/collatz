---
name: theory/g2_divergence/native_remainder/L9152_binary_shadow_denominator/_proof
title: Proof of L9152
desc: The last nonmatching binary symbol fixes the ternary valuation and separates denominator relief from the still-open joint-height price.
tags: []
sources: []
created: 2026-10-28T13:20:00Z
updated: 2026-10-28T13:20:00Z
---

# Proof of L9152

***

Write $c_i=172-36s_i$ and $\lambda=243/128$. Expand the two endpoint
recurrences backwards. The difference $z_N-z_{N-L}$ is the sum of
a term $r(\lambda^N-\lambda^{N-L})$, the last $N-L$ matched-index
deposit differences

$$
\sum_{k=1}^{N-L}\frac{243^{k-1}(c_{N-k}-c_{N-L-k})}{128^k},
$$

and a remaining sum of deposits all divisible by $3^{5(N-L)}$
in the rationals with denominator prime to three. The initial term
also has valuation at least $5(N-L)$, since the source is an integer.
If $m=m_L<N$, the first nonzero difference occurs at
$k=m-L+1$. Its deposit difference is $\pm36$, of valuation 2.
Its valuation $5(m-L)+2<5(N-L)$ is strictly below every other
nonzero term, proving the endpoint formula.

Let $j=N-L$, $p$ be the periodic point of the suffix, and $a$ its
pullback through the prefix. Then

$$
a-r=(128/243)^j(p-z_j),\qquad
p-z_j=-\frac{128^L(z_N-z_j)}{243^L-128^L}.
$$

For $m<N$ this gives denominator exponent
$h=5j-v_3(z_N-z_j)=5(N-m)-2>0$ for $a$.
The remainder transformation $(13a-c_0)/128$ retains that exponent.
Each of the $O$ actual output ones removes one factor of three until
none remain; zeros and division by two remove none. The exponent is
therefore $\max(h-O,0)=\max(K+3-5m,0)$.

If $m=N$, the prefix is consistent with a periodic word of period $L$.
Its pulled-back shadow is the appropriate periodic phase; its reduced
denominator divides $243^L-128^L$, which is prime to three.

Every inverse prefix block preserves the denominator away from three.
In the remainder map multiplication by 13 can cancel precisely
$\gcd(q,13)$ of the prime-to-three denominator $q$, and no other factor;
subsequent native steps preserve that core. For a constant suffix the
periodic point is $-c/115$, in lowest terms, and $\gcd(115,13)=1$.

Thus $115\cdot3^{\max(K-2,0)}$ is one available denominator bound.
Selecting another suffix can remove five units of count debt per
matching block, at the cost of that suffix's periodic denominator.
This is an exact denominator statement. Its numerator is an additional
constraint, and no independence theorem or impossibility of SH follows.

The arithmetic uses $243=3^5$ and $v_3(36)=2$. It is a finite
recurrence identity, not by itself an integrality mechanism distinguishing
the control maps.
