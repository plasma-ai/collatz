---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/modular_remainder_selection/nested_windows
title: The automatic relation between nested forcing functionals
desc: |
  Adjacent-window forcing functionals differ by explicit boundary
  coefficients. On an overlapping kernel their relation holds for every
  anchor. Literal divisibility controls an evaluated integer and still
  needs supplied coefficient height; neither step constructs a selector.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# The automatic relation between nested forcing functionals

**Standing.** Elementary author calculation by Plasma AI. This tests
one possible alternative to the unpaid height step of the
[modular correction construction](_index.md). It is not a barrier
to other uses of the arithmetic of a fixed positive realizer.

Put alpha=128/243. For any polynomial Q of degree at most 2r,
write c_j=[QF]_j and P_r=sum_(j=0)^(2r) c_j X^j. For an arbitrary
rational number B define

```text
ell_r^B(Q)=243^(2r) (B Q(alpha)-115 P_r(alpha)).
```

The forcing functional uses B=A/2 for the SAME hypothetical
positive realizer at all levels. No hypothesis on B is needed for
the identity

```text
ell_(r+1)^B(Q)
 =243^2 ell_r^B(Q)
  -115 (243*128^(2r+1)c_(2r+1)+128^(2r+2)c_(2r+2)).    (1)
```

Indeed P_(r+1)-P_r consists of precisely the two displayed
boundary terms. Substitution gives (1) by cancellation of BQ(alpha).
For r>=2 and Q in Lambda_r, both boundary coefficients vanish,
so

```text
ell_(r+1)^B(Q)=243^2 ell_r^B(Q).                       (2)
```

Equation (2) holds whether or not Q belongs to Lambda_(r+1).
If it belongs to both kernels, the two zero-functional conclusions
from the forcing criterion are therefore compatible automatically.
The source and the anchor need not be realizable for this identity.

Thus merely identifying A across nested windows does not supply an
additional equation beyond the coefficient conditions in this test.
Subtracting (1) to eliminate the anchor removes it completely.
A useful replacement would need another arithmetic restriction on
the SAME source and realizer, or a quantitative bound on relations
that cross the two kernels. Neither follows from (1)--(2), and no
such restriction is proved here. In particular this calculation
does not rule out a nonlinear or global fixed-realizer argument.

## Evaluated divisibility does not pay coefficient height

The same distinction applies to a large divisibility of a literal
integer form. Suppose the fixed rational B=b/v, with v positive,
satisfies the 2-adic identity 115 F(alpha)=B. For integer Q in
Lambda_r, write QF-P_r=X^(3r+1)T, where T is a formal power series
with integer coefficients. Then

```text
I_r=v ell_r^B(Q) in Z,
I_r=115 v 243^(2r) alpha^(3r+1) T(alpha),
v_2(I_r)>=7(3r+1).                                  (3)
```

Here evaluation of T converges 2-adically. No real identification
of F(alpha) with B/115 is used. The ordinary real geometric bounds
give, with a constant K_B independent of r and Q,

```text
|I_r| <= K_B 243^(2r) H(Q),
K_B=v[|B|/(1-alpha)+115/(1-alpha)^2].                 (4)
```

For (4), use |Q(alpha)|<=H(Q)/(1-alpha) and
|[QF]_j|<=(j+1)H(Q), hence
|P_r(alpha)|<=H(Q)/(1-alpha)^2. Since 243<2^8, a supplied
bound H(Q)<=2^(c r) with c<5 makes (4) smaller than
2^(7(3r+1)) eventually. Equation (3) then forces I_r=0.
This is precisely the zero-functional step of the existing
sum-modulus consumer.

The divisible object is I_r, a single evaluated integer depending
on B. It is not the coefficient vector of Q, a column of the
correction matrix, or the denominators in Gamma_m. Neither (3)
nor its proof provides a coefficientwise division of those objects.
The height assumption in (4) is still an input. Thus importing
this scalar valuation as if it were primitive coefficient content
would not repair the missing height estimate. This observation
does not contest the scalar valuation or its literal consumer;
it identifies which arithmetic object that consumer controls.
