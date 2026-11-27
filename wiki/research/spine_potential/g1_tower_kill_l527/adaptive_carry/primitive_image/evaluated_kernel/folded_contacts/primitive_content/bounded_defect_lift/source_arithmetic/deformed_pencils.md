---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/deformed_pencils
desc: Uniform exclusions for subcritical and shifted order-two pencils, finite exceptions and the unresolved critical content price.
tags: []
sources: []
created: 2026-10-28T23:44:50Z
updated: 2026-10-29T03:14:08Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/deformed_pencils

***

This tests one repair of the cofinal primitive-price link in the
[whole-source sketch](_index.md). Use the complete Thue-Morse source,
A_k(X)=27X+35+C h_(2k), and the matrix

    D_(N,a,lambda)(X)=det(lambda^binom(a+i+j,2) A_(a+i+j)(X)).

Both the original prefix and every earlier deposit are retained.
[[theory/g1_tower/L3980_deformed_pencil_price_bounds/_index|L3980 proves the exact prime faces, uniform root guard and scoped price bounds]].
The assertions are author-recorded at tier 0.

## What the deformation decides

For lambda=q^-u with u a nonzero half-integer below four,
the fully primitive gain satisfies

    H-log2||P||_1 < N(-20N^2+303N+89)/36 < 0, N>=16,

uniformly in every start a>=1. The proof uses an exact three-power
in the leading coefficient that full content coprime to six cannot
remove. Reducing or reversing this Gaussian power therefore fails at
growing order even when the start changes. This is a bound for these
pencils, not all original polynomial images.

For lambda>=1/q the slope and intercept matrices are positive definite,
so every root is negative. The guard survives the critical phase factor
r^(-gamma epsilon_k) for |gamma|<=4. Hence these families' unresolved
issue is price, not the existence of an all-order positive-integer guard.

At critical lambda=q^-4, order two has negative gain for every a>=3.
Choose instead kappa=epsilon_a-2epsilon_(a+1)+epsilon_(a+2) and
lambda=q^-4 r^-kappa. Its leading source mode cancels and its
primitive polynomial equals the critical gamma=1 polynomial at order
two. Its gain is negative for every a>=4. Thus translating the finite
order-two success to later starts does not produce a cofinal family.

## Finite exceptions and residual repairs

The [[theory/g1_tower/L3980_deformed_pencil_price_bounds/evidence/_index|108 exact parameter records]]
retain the complete gcd and source cutoff. They test independent prime
exponents as well as Gaussian powers and phase compensation.
At a=1,N=2,p=-39,ell=31, the first source-mode determinant cancels;
the next mode is 38 bits later. Its full primitive valuation is 529,
with 2^500<||P||_1<2^501 and C_6=1. At critical p=-40,ell=32,
the order-two valuation is 491 and 2^470<||P||_1<2^471.
These are genuine finite positive margins, not cofinal theorems.

The adaptive a=2 order-two exception has C_6=55, H=874 and
2^868<||P||_1<2^869. Uncompensated shifted pencils also have C_6=5
at critical power and C_6=11 at u=5. Universal trivial content is false.

For gamma=1,a=1, the pairs (H,b), with 2^b<=||P||_1<2^(b+1),
are (529,500), (3032,3096), (19086,21054) at N=2,4,8.
Gamma=-2,-1,2 loses at these three tested orders as well.
The order-four, eight and sixteen versions of the successful independent
exponent pair also lose. These finite failures do not prove a
growing-order upper bound in the critical or phase-corrected family.

## Exact residual bill

For u>=9/2, let m=a+N-1 and k_i=a+2i. The strict source face gives

    H=sum_i nu(k_i),       J=N[16m^2+37m+3].

Here H-J log2(3) can be positive, so the subcritical obstruction does
not apply. For fixed a,u, diagonal normalization gives

    log2||P||_1=(16+4u/3)log2(3) N^3-log2 C_6+O_a,u(N^2),
    H=(80/3)N^3+O_a(N^2).

Indeed the normalized eigenvalues lie between 1/10 and 19/10, giving
an O(N) determinant-log error, while the diagonal head constants are
bounded above and below. Subtracting the exact two- and three-content
and expanding the quadratic sums gives the displayed cubic term.
For fixed 1<=u<4 the analogous norm coefficient is
(64/3)log2(3), but the independent leading-coefficient obstruction
already closes that range. If u or a grows, use the exact prime-face
formulas; the fixed-parameter error is not a uniform assertion.

Independent exponents, for example (p,ell)=(-37,31), also lie outside
the proved subcritical exclusion and have positive cubic allowance in
the leading-coefficient comparison. Their actual remaining C_6 bill
is unproved. The singular u=0 pencil has rank-one slope and needs
its own affine analysis; it is not included by a limiting argument.

[[theory/g1_tower/L3981_two_prime_complete_price/_index|The uniform two-prime bill]]
also applies when the two prime exponents and start vary with order.
It retains the binary and ternary excess valuations and the complete
six-free content as explicit dividends. Its critical ternary Schur
formula requires residual valuation below ten; singular residuals
already give additional valuations 20 and 104 in exact examples.

[[theory/g1_tower/L3983_cofinal_critical_faces/_index|The dyadic residual recurrence and shifted parity rule]]
give an infinite selected family a=1,N=2^m+2 on which both prime
faces are exact. With l=log2(3), its full primitive gain is

    log2 C6-(64l-80)N^3/3+(67-21l)N^2
      +(13-107l)N/3+31l+V_N-E_N,
    0<V_N<N/100, N<E_N<2N.

All roots lie between -3 and -1 and actual source values are nonzero.
Only C6 remains unknown on this selection. A subcubic log2 C6 loses
eventually; this is a necessary price, not an upper bound on C6.
The next input there is a cofinal full coefficient-gcd estimate. Other
critical windows, supercritical exponents and the u=0 family retain
their own unproved prices. The [paid operator repairs](paid_operator_repairs.md)
record first tests of digit separation and universal finite-tail
normalization, with exact failures and no universal extrapolation. All these
named mechanisms have finite first tests above; none is declared false
beyond the stated inequalities. The [value-rank criterion](value_rank.md)
supplies an alternative formulation of the same arithmetic difficulty
for fixed images. [Arbitrary-H1 selection](selection_scope.md) remains
a separate requirement.
