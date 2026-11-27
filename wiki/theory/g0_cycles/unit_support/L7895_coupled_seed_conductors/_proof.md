---
name: theory/g0_cycles/unit_support/L7895_coupled_seed_conductors/_proof
desc: |
  Equal-budget blocks satisfy an exact two-conductor integrality test; a one-seed class is obstructed modulo 7 and short rotations clear only part of it.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/unit_support/L7895_coupled_seed_conductors/_proof

***

The branch composition for a word $u$ is $(Yx+C_u)/X$.
Thus $C_{uv}=YC_u+XC_v$, with conductor $X^2-Y^2$.
Since $X$ is a power of 2 and $Y$ a power of 3,
$\gcd(X-Y,X+Y)=1$. Reduction modulo these two factors gives respectively
$X(C_u+C_v)$ and $X(C_v-C_u)$. The factor $X$ is invertible modulo
both, proving the exact divisibility criterion. Positive conductor and
positive numerators ensure positivity; odd numerators and odd conductor,
plus rotation, give ordinary odd states once divisibility holds.
For offset $c$, multiply the numerator by $c$ and cancel its gcd with each
coprime factor. This proves the offset variant.

For a rotation after a prefix of length $\ell$ and sum $F$, the carry
identity gives $2^FC_v\equiv3^\ell C_u\pmod{X-Y}$.
The sum condition therefore implies
$(X-Y)\mid(2^F+3^\ell)C_u$, equivalently
$d\mid2^F+3^\ell$. It remains only a necessary condition; the other
conductor must also cancel.

## The one-seed obstruction

Suppose $k=45,A=72$ and every $a_i\equiv1\pmod3$. Over $\mathbb F_7$
each source branch is $G(x)=(3x+1)/2$. After rotating the single inserted
2 to the end, every permutation has the same affine composition. Its
source numerator is congruent to $3^{45}-2^{45}=5\pmod7$, and

\[
 2^{72}-3^{45}\equiv2,\quad
 2^{74}-3^{46}\equiv0,\quad
 C_{\rm seeded}=3C_{\rm source}+2^{72}\equiv2\pmod7.
\]

A rotation multiplies the seeded numerator residue by a unit, because its
conductor is zero modulo 7. Hence every one-seed ordering is nonintegral.
The class is not empty as a class of words: take 36 ones and nine fours.
It has $2^{72}>3^{45}$ and
$17^{46}2^{74}\le52^{46}$, but $17^{47}2^{76}>52^{47}$.
The mean $(72+2B)/(45+B)$ increases with $B$, so $B\ge2$ cannot
normalize to a nontrivial ordinary unit cycle. This does not construct an
ordinary source cycle in the class.

## What coupled cancellation does and does not supply

Take $u=(1^{36},4^9,2)$ and let $v$ rotate its first three ones to the end.
Then $C_v\equiv-C_u\pmod7$. The shared evidence checks that the whole
factor 7 of $X-Y$ cancels from the concatenation's reduced denominator.
The complete moduli are

\[
 X-Y=10026527811826079758855,\quad
 X+Y=27752404051131081950713.
\]

The sum and difference residues are respectively
$7804243428851976780730$ and $24590900456389168337387$, both nonzero.
The remaining denominator is $7950292887534301669472826144202378229580389$.
Here $d=X-Y$, while $2^3+3^3=35$, so the necessary rotation condition
already rules out full cancellation. Clearing one named prime is insufficient.

Cancellation of nonintegral blocks is nevertheless real. For $u=(1,2,2)$
and $v=(2,2,1)$ one has $X=32,Y=27,C_u=23,C_v=37$.
At offset 59 each individual normalization has denominator 5, but $uv$
is the ordinary cycle $(361,571,443,347,275,221)$. Its equations and prime
support are checked exactly. The sum clears 5 and the offset clears 59;
this gives no unit-source selector. General changed-block conductors are
also treated in L7887; the equal-budget factorization here is derived directly.
