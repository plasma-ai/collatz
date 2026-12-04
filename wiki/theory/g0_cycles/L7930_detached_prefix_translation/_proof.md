---
name: theory/g0_cycles/L7930_detached_prefix_translation/_proof
desc: "An exact affine square root remains attached to its primitive source; retaining an exponent prefix gives a precise detached correction equation."
tags: []
sources: []
created: 2026-10-28T10:45:01Z
updated: 2026-10-28T10:45:01Z
---

# theory/g0_cycles/L7930_detached_prefix_translation/_proof

***

## Affine square root and its attached fixed point

Write c=3^t and T=2^a. The source return matrix is

Matrix rows below are separated by a semicolon.

    A_w=(c^2,d rho(w); 0,T^2),  d rho(w)=DM x_0.

Hence B=(c,D x_0; 0,T) satisfies B^2=A_w and fixes x_0 as an
affine map. If B were a literal native t-word matrix, its fixed-point
equation would be D x_0=d rho(v). The
[[theory/g0_cycles/L7900_cyclic_unit_rectification_identity/_index|ordinary cyclic consumer]]
then gives an actual return of x_0 after t odd steps. This contradicts
the source's primitive odd period 2t. Every rotated root has the same
obstruction at its own source value. The other real triangular root
(-c,M x_0; 0,T) also fixes x_0 and has the wrong multiplier for the
positive literal target. Formal sign change supplies no literal factorization.

Conjugating B by x maps to x+b gives
(c,D(x_0+b); 0,T). This is an integer matrix for integer b, but a
literal target still requires D(x_0+b)=d rho(v). Choosing an arbitrary
successful b is exactly another form of choosing a target.

## Retaining a source prefix

For two ordinary odd paths with the same first k exponents,

    y_j-x_j=3^j(y_0-x_0)/2^(sum_(i<j)e_i).

At j=k the difference is even. Since 3 is odd, y_0-x_0 is divisible by
2^(E+1). Conversely that divisibility makes every displayed prefix
difference an even integer. Write y_0=x_0+2^(E+1)m. The concatenated
cyclic word v closes exactly when

    D y_0=d[3^r rho(prefix)+2^E rho(u)].

The original prefix gives d rho(prefix)=2^E x_k-3^k x_0. Substitution
and division by 2^E give

    d rho(u)-(2^A x_0-3^r x_k)=2D m.

This proves necessity. Conversely the equation supplies the cyclic root.
It is positive since d>0, D>0 and rho(v)>0. Its integral initial value is
odd, and all rotated values are integral: from
2^v_i rho(rot(v))=3 rho(v)+D, divisibility by the odd D propagates
through the cycle. Their positive cyclic numerators give positivity and
oddness. Thus each stated exponent is the exact valuation and every edge
is ordinary. This also proves sufficiency without a rational substitution.

Let w be the source's remaining r-word, B_*=sum(w), h=B_*-A,
P=2^max(-h,0)x_0 and Q=2^max(h,0)x_t. The source tail gives

    n=d rho(w)+2^min(A,B_*)U,  U=P-Q.

For r=1 both tail numerators are 1 and min(A,B_*)>=1, so the condition
is exactly D|U. The same-source modes give M|U|<DS, since the absolute
difference of two positive weighted forcing numerators is less than their
sum. Primitivity gives U!=0: P=Q forces matching dyadic heights, then
x_0=x_t. Therefore D|U implies |U|>=D and hence S>M. This is a
necessary condition for this one-tail repair, not a universal bound on S.

For r=2, u=(p,A-p), the exact test becomes

    d(2^p-2^e_k)=2^min(A,B_*)U  (mod 2D),  1<=p<A.

No source-to-power-residue implication has been proved. Longer tails give
the same test with their full sparse numerator rho(u).

## Literal decoding and scope

The identity rho(v)=3^(t-1)+2^v_0 rho(tail), with odd rho(tail), gives
an exact decoder. Subtract 3^(t-1), require a positive residual, and take
its exact 2-adic valuation as v_0. Divide by that power and recurse, keeping
enough exponent budget for each remaining positive letter. At length one,
the numerator must be 1 and the remaining exponent positive. The procedure
is forced at every step and is therefore both necessary and sufficient.
Its failures are exact coefficient or exponent-budget failures.

At d=1 the acceptance divisor is full D. At general d it is only
D/gcd(d,D), so a native construction cannot be divided into a unit theorem.
In the odd-t, a<2t source domain, an accepted unit target has primitive
odd period p dividing t and shortcut period ap/t, both below 2t and 2a.
It avoids 1 because that cycle would give a=2t. No target can share a
source value, since deterministic ordinary cycles sharing a value coincide.

The argument supplies no tail existence theorem. In particular, allowing
r<=t-1 is already equivalent to availability of a target when a<2t:
both source and target contain an exponent 1, and rotations can align them.
The full-M closure remains necessary source data, not a proved forcing
mechanism for this numerator-selection step.
