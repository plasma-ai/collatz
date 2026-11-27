---
name: theory/g0_cycles/L2969_unit_basis_closed_source_height/_proof
desc: "An index-one unit basis damps the same-source minimum term; coefficient, dyadic and valuation costs remain explicit."
tags: []
sources: []
created: 2026-10-28T00:58:36Z
updated: 2026-11-26T21:53:56Z
---

# theory/g0_cycles/L2969_unit_basis_closed_source_height/_proof

***

**Verification record.** This is a complete author-recorded argument,
tier 0, with finite author checks. No independent review, formal proof,
claim of priority or proof of L526 is asserted. The
[[research/g0_cycles/cyclic_lag_minors/closed_source_units/evidence/_index|portable exact evidence]]
reconstructs its stated controls. The general deductions use the written
proof; numerical experiments are not a universal premise.

Write mu*x_i+c=2^{e_i}x_{i+1} for one closed odd cycle,
with positive exponents, K phases, A=sum e_i, B_0=0 and
B_{t+1}=B_t+e_t. Extend x periodically and B by B_{t+K}=B_t+A.
Put D=2^A-mu^K and S_t=sum_{0<=u<t}mu^{t-1-u}2^{B_u}; S=S_K.
Then D*x_0=cS. For positive forcing and positive labels, D>0;
rotate to the minimum m=x_0. The target uses mu=3,c=1.
All signed and multiplier-five controls keep their native mu and c.
N_{2,3}(z)=|z|_infinity |z|_2 |z|_3 for nonzero rational z;
core_6(n) removes all factors two and three from |n|.
Use the full-phase notation and coefficient identity of
[[theory/g0_cycles/L2968_full_phase_algebra_cofactors/_index|L2968, including its affine cofactor formula (7.4)]].
When gcd(A,K)=1, write a_r for the theta-basis coefficient indexed by
r=(-At) mod K; sigma_t is L2968's signed affine sum. Here c>0 and
all labels are positive. The norms below concern the same minimum m.

## Integral units and the closed-source height bound

For gcd(A,K)=1, work in the declared theta power basis. If s divides K,

    U_s=theta^s-1,
    U_s^(-1)=1+theta^s+...+theta^(K-s).                 (7.5)

Their product is theta^K-1=1. Both multiplication matrices have integer
entries, so their determinants are exactly plus or minus one. This is
a genuine index-one change of the declared lattice, not an uncharged
denominator cancellation. For coefficient vectors its action is

    (T_s a)_r=2^[r<s] a_((r-s) mod K)-a_r.             (7.6)

Let rho=mu/2^(A/K), lambda=rho^(-K)>1, and

    W=sigma_K=S/mu^K,
    m=cW/(lambda-1).

For r=(-At) mod K the coefficient identity can be written

    a_r=m2^(-r/K)+E_r,
    E_r=c 2^(-r/K)rho^t
        [sigma_t-W(rho^(-t)-1)/(lambda-1)].             (7.7)

Both quantities inside the difference lie in [0,W]. Hence
abs(E_r)<=cW for positive forcing. This is an exact use of closure
and the same source minimum; it is not a bound on its largest label.
For a ballot word W<=K/mu. Without the ballot hypothesis the identity
and the bound using the actual W still hold.

For 1<=s<=K, the vector f_r=2^(-r/K) is an eigenvector of T_s, with eigenvalue
2^(s/K)-1. The infinity norm of T_s is at most three. Therefore

    max_r |(T_s^j a)_r|
      <= m(2^(s/K)-1)^j+3^j cW
      <= m(s/K)^j+3^j cW.                             (7.8)

The last inequality uses 2^z<=1+z for 0<=z<=1. More generally, for
any declared integral polynomial unit U and its multiplication matrix,

    max_r |(M_U a)_r| <= m|U(2^(1/K))|+cW ||M_U||_inf. (7.9)

The coefficient norm and every coefficient of U are retained; no
unbounded unit-group choice is hidden in this bound. Substitution of
the optional author-recorded
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921 upper bound on the minimum]]
into (7.8) with j=6 reduces its
minimum term from a constant times K^(17/3) to a constant times K^(-1/3)
when s is fixed. The other costs below remain. This is a real-height
improvement, not a strict two-prime estimate or a period bound.

All unit-transformed entries become integer linear combinations of
actual labels after the same entry clearing 2^H. For T_s^j the row
coefficient absolute sum is at most 3^j; in a ballot word the absolute
sum of the cleared actual-label coefficients in an entry is at most
3^j 2^(H+1). An n-minor has degree n, clearing 2^(nH), and raw
polynomial coefficient sum at most n![3^j 2^(H+1)]^n.

This is an explicitly charged extension to polynomial columns. A
transformed minor expands into a stated linear combination of original
minors. A strict norm of that combination does not imply that one of
the original untransformed minors has strict norm. Its own ordinary
norm floor follows directly from its integer-polynomial definition.

## Charged valuations and the conditional strict bound

Let p_t=B_t-ell_t. For (7.6) iterated j times, put r_k=(r-sk) mod K.
The k-th actual-label term has dyadic valuation

    p_(phase(r_k))+floor((r_k+sk)/K)+v_2(binomial(j,k)).

Let gamma_r be the minimum over k. The transformed coefficient has
valuation at least gamma_r; if the minimizing term is unique, equality
holds, since the actual labels are odd two-adic units. For a selected
minor, the minimum assignment sum of the corresponding entry gamma
values is a valid lower bound Gamma on its two-adic valuation. Any
extra cancellation must be proved or computed, not assumed.

If nu is a proved three-adic lower bound for that minor, (7.8) gives
the charged sufficient estimate

    N_(2,3)(Theta)
      <= n![2(m(s/K)^j+3^j cW)]^n 2^(-Gamma)3^(-nu).   (7.10)

This estimate by itself is not strict. On the first control with s=1,
j=2, its coefficient upper bound is about 13.2576, versus an actual
maximum about 1.4537, and the gamma values range from -32 to -17.
With j=6 the bound is about 1072.62 and the gamma range is -32 to -22.
The archimedean minimum term improves while the required local costs
remain substantial. Discarding these negative dyadic valuations would
give a false certificate.

For an affine cofactor in L2968's formula (7.4), the full ordered rows provide more
precise valuations, still from one source. An ordinary odd source must
have

    m = (2^A-cS)(mu^K)^(-1) mod 2^(A+1),
    m = cS(2^A)^(-1) mod mu^K.                        (7.11)

The first is the forward word with its odd endpoint. The second is
the complete backward suffix ending at the same minimum. Write
a=A_0/T,b=B_0/T with T supported on two and mu. Substitution of the
appropriate residue R into A_0 R+B_0 c forces its valuation up to
the precision plus v_p(A_0), and subtracting v_p(T) gives the charged
valuation of the minor (including c^(n-1)). The evidence implements
this rule and verifies that it gives the exact needed valuations for
the four selected large-word witnesses in the shared finite evidence.

These local equations also hold for the rational controls. They do
not determine q, even when several periods are used. Ordinary
integrality enters at the nonzero polynomial norm floor; closure and
positive forcing enter separately in (7.7).

For c=1, if the forced valuations are nu_2,nu_3, a same-source bound
m<=H_m suffices when

    (|a|H_m+|b|)2^(-nu_2)3^(-nu_3)<1.                 (7.12)

This is a quantitative conditional exclusion with the nonzero condition
still required. The cutoffs computed from the retained nonzero forms
are approximately 2257.140, 2257.090, 6605940.657, and 2259.012.
They exceed those particular rational minima. The qualified general
minimum bound from L2921 is far larger and does not make (7.12)
strict for these masks. A uniform closed-source cover by sufficient
cutoffs remains the exact missing input.
