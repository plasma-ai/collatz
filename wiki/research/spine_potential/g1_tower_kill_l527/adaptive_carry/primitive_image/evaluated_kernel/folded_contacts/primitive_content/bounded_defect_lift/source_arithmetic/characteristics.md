---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/characteristics
desc: "The actual q^4 signed component, exact dyadic branches and descent to one original source."
tags: []
sources: []
created: 2026-10-28T19:06:50Z
updated: 2026-10-28T23:44:50Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/characteristics

***

For a binary sequence epsilon_i, put

    r=2/3, q=2^10/3^8, z0=2^38/3^27, z1=(32/27)z0,
    c0=-51/5, c1=(56/5)(32/27)^5,
    E_n=sum_(0<=i<=n) epsilon_i,
    f_n=r^E_n q^binom(n,2)(c0 z0^n+c1 z1^n),
    C=16r^7, h_k=sum_(j<k)f_j,
    Phi(Z)=sum_(n>=0) f_n Z^n, T(Z)=Phi(Z)-f_0.

[[theory/g1_tower/L3969_bounded_defect_coefficient_lift/_index|L3969 identifies these exact coefficients and their valuations]]
with the complete blocks `1^(7+5i+epsilon_i)0(11010)^(5+i)`.
After the complete prefix `1110`, the original two-adic source is
`xi=-(35+C Phi(1))/27`; the prefix coordinate is `(27xi+19)/16`.
The value `Phi(1)` in this source identity is a two-adic sum. Its real sum
must not be substituted for it.

## Exact signed component

Let sigma_n=(-1)^popcount(n) and

S(Q,W)=sum_(n>=0) sigma_n Q^binom(n,2) W^n.

This signed series is a component of the actual source, not the entire
source. Let U be the same series with every sign equal to one. TM gives
E_(2ell)=ell+t_ell and E_(2ell+1)=ell+1. Consequently its complete sum is

    Phi=sum_(u=0,1) c_u [((1+r)/2) U(q^4,r*q*z_u^2)
                         +((1-r)/2) S(q^4,r*q*z_u^2)
                         +r*z_u U(q^4,r*q^3*z_u^2)].

Thus the signed component's actual Gaussian base is Q=q^4. The exact
even/odd component identity is checked before the branch test; no identity
xi=S(Q,W) is asserted.
[[theory/g1_tower/L3972_signed_branch_function_zero/_index|L3972 proves the complete branch split and its affine function zero estimate]].
Its D=1 tests at b=4 and b=8 use Q=q^4, with exact normalized
determinant valuations 13440 and 217600. The same evidence checks the
complete source's even/odd decomposition before testing the branches.

A branch polynomial descends to the original one-source polynomial only
if it is invariant along the kernel of the original coefficient vector,
unless extra relations among the actual special values are supplied.
The complete source also contains the displayed unsigned components.
It is not permissible to identify it with a single signed branch.

The equivalent digit-valued form makes the two different shifts explicit.
Put G(Q,Z)=sum t_n Q^binom(n,2) Z^n and let Theta have every coefficient
bit equal to one. Then

    G(Q,Z)=G(Q^4,Q Z^2)-Z G(Q^4,Q^3 Z^2)
             +Z Theta(Q^4,Q^3 Z^2).

The even-index Gaussian exponent is
q^binom(2m,2)=(q^4)^binom(m,2)q^m; the odd-index exponent instead
contains q^(3m). An outer shift Z to QZ in the first G would give
Q^5 Z^2, not Q^3 Z^2, and is not an equivalent identity. If xi_alt
denotes the complete source for epsilon_n=n modulo two, then

    xi_TM=xi_alt+(C/81) sum_(u=0,1)c_u G(q^4,r q z_u^2).

[[theory/g1_tower/L3198_automatic_theta_independence/_index|L3198 rules out a finite rational linear shift closure]]
for a non-eventually-periodic finite-alphabet sequence at the formal
function level. This does not settle arithmetic relations among these
special values or prohibit a nonlinear construction. The
[[theory/g1_tower/L3979_guarded_image_value_rank/evidence/_index|literal-source interface checks]]
verify the cumulative exponents and both mixed identities coefficientwise.

The [direct one-source auxiliary construction](paid_repairs.md) imposes
descent at the outset. It repairs that finite construction problem while
leaving the cofinal primitive-price estimate open. Formal order of
vanishing, exact valuation at a fixed argument, and nonzero value at a
hypothetical positive integer are distinct obligations.
