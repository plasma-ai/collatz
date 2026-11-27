---
name: theory/g1_tower/L12594_fourfold_budget_disjunction/_proof
title: "A fourfold scale disjunction for the literal price budget \u2014 proof"
desc: |
  A polynomial-mass literal word has a sharpened budget at m or 4m; this alone does not align selected orders.
tags: []
sources: []
created: 2026-10-30T11:27:00Z
updated: 2026-10-30T11:27:00Z
---

# A fourfold scale disjunction for the literal price budget — proof

***

Put rho=2/3 and define literal coefficients by c_0=2^E_0-1 and
c_j=2^E_j-2^E_(j-1). Each nonzero c_j consumes at least one even letter,
so D_m<=E_(2m-3)<=E_(2m-1). If B(m) fails, then

    E_(2m-1) >= D_m > (1-epsilon/gamma)m-1+e_m/gamma
                              >= (1-epsilon/gamma)m-1.

The constant is -1; it is not replaced by -(1-epsilon/gamma).
At order 4m, the left side of B(4m) is bounded by

    gamma(E_(8m-3)-4m+1)
      <= gamma(8beta-4)m+O(log m).

Its right side is e_(4m)-4epsilon m=E_(2m-1)-4epsilon m, hence exceeds

    (1-epsilon/gamma-4epsilon)m-1.

The exact inequalities 3^125>2^198 and 3^200<2^317 imply
0.584<beta<0.585 and 0.415<gamma<0.416. Thus
`gamma(8beta-4)<0.283`, whereas for epsilon<=1/20
`1-epsilon/gamma-4epsilon>0.679`. The strict linear gap absorbs the
logarithmic error for all sufficiently large m. Therefore failure at m
forces B(4m).

For polynomial real prefix mass M_j=sum_(a<=j)c_a rho^a, positivity gives

    2^E_j=1+sum_(a<=j)c_a <= rho^(-j)(1+M_j).

Taking logarithms supplies the hypothesis. No ordinary realization is
needed for this combinatorial budget statement. Its use in an ordinary
source argument must still keep that one source and a nonzero integer value.

A disjunction of affordable scales does not place a merely cofinal selected
set at either scale. One must prove a finite selected price on the same cuts,
or prove an absolute bound below the original integer floor without this
budget. The displayed algebra, not a finite test, proves the result.
