---
name: theory/g1_tower/L10765_elementary_substitution_cofactor/_proof
desc: |
  Author proof of L10765, with integrality and control scope explicit.
tags: []
sources: []
created: 2026-10-28T21:43:06Z
updated: 2026-10-28T21:43:06Z
---

# theory/g1_tower/L10765_elementary_substitution_cofactor/_proof

***

Write $X_A=2^{\sum A}$ and $Y_A=Q^{|A|}$. Substitution in the two
composition formulas of L10762 gives

$$\begin{aligned}
C(AB,B)&=Y_B C(A,B),& C(BA,B)&=X_B C(A,B),\\
C(A,AB)&=X_A C(A,B),& C(A,BA)&=Y_A C(A,B),\\
C(B,A)&=-C(A,B).
\end{aligned}$$

For a resulting pair $(U,V)$, the integer $\gcd(S_U,\Delta_U)$ divides
$C(U,V)$ and is coprime to $2Q$. Every multiplier introduced by the
substitution is supported on primes dividing $2Q$. Consequently that gcd
divides the part of the initial $|C|$ coprime to $2Q$. The same reasoning
applies to $V$.

If $C=0$, the seed fixed points $\sigma S_A/\Delta_A$ and
$\sigma S_B/\Delta_B$ agree. Each affine block fixes that point, so any
composition fixes it. No block has multiplier one, since an odd power
$Q^u$ cannot equal a positive power of two.

For distinct equal-clock seeds, put $X=2^n$, $Y=Q^u$, $g=X-Y$ and
$E=S_A-S_B$. L10764 gives $0<|E|<XY/[2(Q-1)]$ and $C=gE$.
An output containing $r$ seed occurrences has

$$|\Delta|=|g|P_r,\qquad
P_r=\sum_{j=0}^{r-1}X^jY^{r-1-j}.$$

For $r\ge3$, $P_r\ge X^2+XY+Y^2>|E|$, so $|\Delta|>|C|$.
Integral closure would require $|\Delta|=\gcd(S,\Delta)$, contradicting
the cofactor divisibility. The Fibonacci replacement $(U,V)\mapsto(UV,U)$
is included by composition with a swap; arbitrary substitutions are not.

All these statements hold for either toll and for the natural five map.
For example, $Q=5$, $A=(1)$, $B=(4)$ have $C=14$, and $AB$ has
$S=\Delta=7$. The unequal-clock control closes at bank one, consistently
with the theorem. Identical equal-clock seeds may repeat an integer cycle.


## Verification record

Author-recorded complete argument for the statement above. The shared exact evidence checks the specified identities, fixtures, and finite domains. It is not an independent review or a proof by finite enumeration. The dependency roles on the claim card identify all imported mathematical premises.
