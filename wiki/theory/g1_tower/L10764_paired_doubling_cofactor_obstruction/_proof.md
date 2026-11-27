---
name: theory/g1_tower/L10764_paired_doubling_cofactor_obstruction/_proof
desc: |
  Author proof of L10764, with integrality and control scope explicit.
tags: []
sources: []
created: 2026-10-28T21:43:06Z
updated: 2026-10-28T21:43:06Z
---

# theory/g1_tower/L10764_paired_doubling_cofactor_obstruction/_proof

***

Put $X=2^n$, $Y=Q^u$, $E=S_A-S_B$, and $T=S_A+S_B$.
Composition and induction give

$$2S_{U_r}=T\prod_{j=0}^{r-1}(X^{2^j}+Y^{2^j})
          +E\prod_{j=0}^{r-1}(Y^{2^j}-X^{2^j}),$$

with the sign before the second product reversed for $V_r$. The return
denominator is $X^{2^r}-Y^{2^r}$. Its factor
$M_r=X^{2^{r-1}}+Y^{2^{r-1}}$ is odd and coprime to each difference
factor $Y^{2^j}-X^{2^j}$ for $j<r$. Indeed, a prime common to the sum and
one difference would make the ratio $X/Y$ have a power equal to both
$1$ and $-1$ modulo that odd prime. Since $X,Y$ are coprime, this is
impossible. Thus

$$\gcd(S_{U_r},M_r)=\gcd(S_{V_r},M_r)=\gcd(E,M_r).$$

Every positive-letter seed satisfies

$$0<S_A\le\frac X2\sum_{i=0}^{u-1}Q^i
       <\frac{XY}{2(Q-1)}\le\frac{XY}{4}.$$

The same bound holds for $S_B$. Therefore $|E|<XY/4$, while
$M_r\ge X^2+Y^2\ge2XY$ for $r\ge2$.

Finally $E\ne0$. At fixed length and sum the numerator determines the
word. For length greater than one,
$v_2(S_w-Q^{u-1})=K_0$; division by $2^{K_0}$ then recovers the tail
numerator. Recurse, and recover the last letter from the fixed sum.
Thus equal numerators would imply $A=B$. The full factor $M_r$ cannot
cancel when the seeds are distinct, proving the assertion for both signs.

This excludes this substitution even when its seeds vary with depth. It
does not exclude choosing a fresh complement independently at each level.


## Verification record

Author-recorded complete argument for the statement above. The shared exact evidence checks the specified identities, fixtures, and finite domains. It is not an independent review or a proof by finite enumeration. The dependency roles on the claim card identify all imported mathematical premises.
