---
name: theory/g2_divergence/native_remainder/L9161_binary_repetition_price/_proof
title: Proof of L9161
desc: Congruent repeated binary blocks give a linear factor-complexity lower bound and exclude a full Thue-Morse code for one ordinary source.
tags: []
sources: []
created: 2026-10-28T20:43:00Z
updated: 2026-10-28T20:43:00Z
---

# Proof of L9161

Equal length-$m$ digit blocks have equal affine deposits. Iterating
$q u_{i+1}=p u_i+d_i$ and subtracting gives
$$
q^m(u_{i+m}-u_{j+m})=p^m(u_i-u_j).
$$
Coprimality of $p,q$ proves $q^m\mid u_j-u_i$.
The positive ordinary path is strictly increasing, so that difference
is a nonzero positive multiple of $q^m$.

Since $d_i\le107<p-q=115$,
$$
u_{i+1}+1<\lambda(u_i+1),\qquad \lambda=243/128.
$$
Among the $P(m)+1$ blocks starting at $0,\ldots,P(m)$, two coincide.
Their later start $j$ is at most $P(m)$, so
$$
q^m\le u_j-u_i<u_j+1\le\lambda^{P(m)}(u_0+1).
$$
Logarithms and division by $m\log\lambda$ give the claimed liminf.

For the Thue-Morse substitution $0\mapsto01$, $1\mapsto10$, take
$m=2^k$. Every aligned block of length $m$ is one of the two $k$-fold
substitutions. Every length-$m$ factor lies inside two consecutive
aligned blocks. The four choices of adjacent symbols and $m$ offsets
give $P(m)\le4m$.

The $4m+1$ starting positions through $4m$ lie in the first $5m$
digits. Pigeonhole and the preceding bound already give on this prefix
$$
u_0+1>\frac{q^m}{\lambda^{4m}}
       =\left(\frac{q^5}{p^4}\right)^m.
$$
Here $q^5=2^{35}>3^{20}=p^4$. Letting $m=2^k$ tend to infinity
excludes the full code for one fixed positive integer.

The evidence reconstructs the least positive source residues for prefixes
of lengths $5m$, $m=2,4,8,16,32$, and checks the divisibility and height
bounds exactly. Their bit lengths are $68,140,279,559,1119$.
These are separate finite witnesses, not an infinite source selected
anew at each length.

Ordinary integrality supplies the nonzero multiple of $q^m$.
An arbitrary rational or formal branch does not satisfy this spacing
step. General binary words can have exponential factor complexity,
so the conclusion does not supply GE_bin, arbitrary-H2 extraction,
or a Mahler Z-number implication.
