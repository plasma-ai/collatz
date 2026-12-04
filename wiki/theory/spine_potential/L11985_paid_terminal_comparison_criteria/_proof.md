---
name: theory/spine_potential/L11985_paid_terminal_comparison_criteria/_proof
desc: "Author argument for L11985 at its stated scope."
tags: []
sources: []
created: 2026-10-29T13:45:00Z
updated: 2026-10-29T13:45:00Z
---

# theory/spine_potential/L11985_paid_terminal_comparison_criteria/_proof

***

[[theory/spine_potential/L11985_paid_terminal_comparison_criteria/_index|L11985]] states the precise claim.


Multipliers satisfy f_(h+t)(x)=f_h(x)f_t(T^h(x)). Split the defining
finite sum H_m at h. This proves the affine future identity for the
same original integer and the same common future clock; collisions
therefore have one common terminal variable.

For a finite polytope with vertices v_j, write u=sum_j lambda_j v_j,
lambda_j>=0, sum lambda_j=1. Every numerator and denominator is an
affine function of u, hence a linear homogeneous form in lambda after
absorbing its constant through sum lambda=1. If each coefficient of

```text
B product_M D_M(lambda)
 -sum_M N_M(lambda) product_(L!=M)D_L(lambda)
```

is nonnegative, the polynomial is nonnegative throughout the simplex.
Dividing by the positive product of denominators gives the claim.
This test is sufficient, not necessary. No independence of the ratios
is assumed.

For the second criterion, within group I a linear function of u is
maximized by placing all its available mass C_I at a coordinate with
largest positive coefficient, or by taking the zero vector if all
coefficients are nonpositive. Groups are disjoint, so their maxima
add. This proves the exact formula, including the case of a singleton.
The subtraction alpha(z)-eta d(z) occurs at the same actual state
before the positive part; ignoring the negative comparator coefficient
would be a different and generally more expensive rule.

Finally c=ab=(3/4)^(1/4)<1. The actual 1,2 cycle gives full values
g1=(1+b)/(1-c) and g2=(1+a)/(1-c). With z=c^j,

```text
(H_(2j)(1),H_(2j)(2))=(1-z)(g1,g2),
(H_(2j+1)(1),H_(2j+1)(2))=(1-z)(g1,g2)+z(1,1).
```

Thus every actual common-clock cycle tail lies in the stated bounded
triangle. The full cycle price and its forcing constants are present.
The native minus cycle 5,7,10 has multiplier (9/8)^(1/4)>1, so it
has no analogous bounded positive triangle. This algebraic criterion
does not supply a finite price for that expanding cycle.
