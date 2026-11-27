---
name: theory/g1_tower/L3224_odd_saturated_primitive_images/_proof
desc: "Factorization-free odd saturation and full-prefix primitive image lifts. Proof."
tags: []
sources: []
created: 2026-10-27T21:00:00Z
updated: 2026-10-27T21:00:00Z
---

# theory/g1_tower/L3224_odd_saturated_primitive_images/_proof

***

The quotient $\mathbb Z^2/L$ is finite. Multiplication by
$Q=2^{\nu_2(\det L)}$ kills its two-primary subgroup and
is an automorphism on its odd subgroup. Its image is precisely
the odd subgroup, which is precisely the set of classes killed
by some odd integer. Taking preimages proves

$$
\operatorname{OddSat}(L)=L+Q\mathbb Z^2.
$$

This remains true when $L$ has common dyadic coordinate content.
For a row basis $B_0$, the condition $mv\in L$ is exactly
that both coordinates of $mvB_0^{-1}$ are integral.
This proves the least-multiplier formula and its oddness.
For nonzero $v$, $\gcd(mv)=m\gcd(v)$, proving the primitive-vector identity.

The full-prefix formula is direct substitution of
$x_D=(aM+b)/2^t$ into $\alpha_D=-3^D(x_D+1)/2^D$.
It evaluates every row at the same original integer $M$.
If the resulting pair is divided by $d=\gcd(A,B)$, its
nonzero evaluation loses exactly $\nu_2(d)$ bits.
Zero evaluations remain zero. The stated ternary guard gives
$AM+B\not\equiv0\pmod3$ for every integer $M$.

Odd saturation can be computed by the HNF of the two rows of
$L$ together with $(Q,0),(0,Q)$, without factoring its odd
determinant. Its HNF basis is $(a,b),(0,d)$ with $a,d$
powers of two and $ad=Q$. The sublattice with $3\mid A$
has basis $(3a,3b),(0,d)$, on which the remaining guard is
$3\nmid B$.

These statements concern ordinary affine coefficient height.
They do not bound the polynomial coefficients of an odd lift
or identify this height with the charged quotient norm in L3214
or L3218. Such a comparison needs a separate proof.
