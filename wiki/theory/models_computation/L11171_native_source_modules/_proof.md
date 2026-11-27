---
name: theory/models_computation/L11171_native_source_modules/_proof
title: "Complete native modules: proof"
desc: "The endpoint identity, full module basis, differential value and complete primitive price."
tags: []
sources: []
created: 2026-10-29T06:00:00Z
updated: 2026-10-29T06:00:00Z
---

# Complete native modules: proof

## Complete native identities

Let a be 3 or 5, b be 1 or -1, and let x_j be a positive integer path of the
literal shortcut map, with e_j=x_j modulo 2. Write o_j=sum_(i<j)e_i.
Then both representations are exact:

```text
2*x_(j+1)=x_j+F_j,       F_j=e_j*((a-1)*x_j+b),
y_j=x_j/a^o_j,
2*y_(j+1)=y_j+f_j,       f_j=b*e_j/a^o_(j+1).
```

The first has growing integral corrections. The second has small rational
corrections, but all odd denominators a^o_(j+1) remain. In either case put
z_j=x_j or y_j, c_j=F_j or f_j, and

```text
E_M(X)=sum_(j<M)c_j*X^j,
x0+E_M(2)=2^M*z_M.                                    (N1)
```

The original is x0 in both representations, not the terminal z_M. Every
z_j and c_j belongs to Z_(2), the rationals with odd denominator. Equation
(N1) retains the whole correction sum and complete endpoint. Normalization
does not replace that endpoint by a unit or remove its ordinary height.

## Full module and useful differential

Over Q[X] define

```text
V_M={(A,P): A*E_M-P=0 modulo X^M,
              x0*A(2)+P(2)=0}.
```

An exact basis is

```text
U=(1,E_M-z_M*X^M),  V=(0,(X-2)*X^M).                  (N2)
```

To check spanning, write P=A*E_M+X^M*B. By(N1) the source condition is
z_M*A(2)+B(2)=0. Subtract A*U; the remaining second component is
X^M*(B+z_M*A), whose bracket is divisible by X-2. Thus the full basis
has determinant X^M*(X-2), including the actual endpoint.

Use polynomial row additions until the two leading positions differ,
ordering a term by degree then column. Each cancellation lowers the larger
leading term, so reduction terminates, retains the determinant, and gives
pivot degrees delta0+delta1=M+1. For its two rows(A1,P1),(A2,P2), form

```text
C=A2*A1'-A1*A2',  D=A2*P1'-A1*P2'.
```

Differentiating both contact equations cancels E_M', giving
C*E_M-D=0 modulo X^(M-1). Differentiate the determinant and substitute
P_i(2)=-x0*A_i(2) to get

```text
G(C,D):=x0*C(2)+D(2)=-2^M != 0.                      (N3)
```

This differentiates the digit-series variable, not the original integer.
Reduce(C,D) by the full basis. Subtracting members of V_M preserves(N3)
and contact M-1; its component in pivot position j has degree below delta_j.
Let D0 clear every coefficient denominator, let g be the entire coefficient
content, and set t=D0/g. The primitive integer pair(A,P) then satisfies

```text
Z=x0*A(2)+P(2)=-t*2^M != 0,
2^(M-1) divides Z,
2*t is a positive integer.                            (N4)
```

For divisibility, A*E_M-P=X^(M-1)*Q has coefficients in Z_(2).
Equation(N1) shows G(A,P) lies in 2^(M-1)Z_(2). Since G is an ordinary
integer, ordinary divisibility follows. This proof also covers the fully
cleared odd-normalized representation; no odd denominator is silently free.

The safe full polynomial bill is

```text
B_poly=x0*sum_i |A_i|*2^i+sum_i |P_i|*2^i >= |Z|.
```

To pass to the primitive original affine form, set alpha=A(2), beta=P(2),
h=gcd(alpha,beta), (u,v)=(alpha/h,beta/h), and

```text
K=M-1-v2(h),
u*x0+v != 0,  v2(u*x0+v)>=K,
B_orig=x0*|u|+|v| >= |u*x0+v| >= 2^K   when K>=0.    (N5)
```

Polynomial primitive content and original affine content are distinct.
The constant-ratio beta<1 height bound cannot be copied: evaluation here
is at 2 and costs up to2^d at degree d. An odd factor of h can refund
ordinary height; its two-part also reduces guaranteed precision. A shared
scalar must not be charged twice in a homogeneous native comparison.
