---
name: theory/g1_tower/L10545_proportional_gap_taylor_line_cost/_proof
desc: "Finite shears have full span, but multiplier and dyadic divisibility impose a larger quadratic cost."
tags: []
sources: []
created: 2026-10-28T17:00:00Z
updated: 2026-10-28T17:00:00Z
---

# theory/g1_tower/L10545_proportional_gap_taylor_line_cost/_proof

***

This is an author argument about a specific attempted supplier for Q55,
not a refutation of Q55 or the fixed tape. It retains both source
components and the original integral source image N and quotient norm.
No fixed-base gcd theorem is needed for this barrier.

Use the safely scaled sources of
[[theory/g1_tower/L3693_proportional_gap_asymmetric_windows/_index|L3693]]
and the actual rank55 quotient of
[[theory/g1_tower/L3695_proportional_gap_integral_source_quotient/_index|L3695]].
The notation is F=Q(t), t^20=2, O=Z[t], q=t^26/a,
z0=t^295/a^11, z1=t^275/a^10, beta=a/2, a=3 or5,
h>=12, m=floor(18h/5), D=floor(h/6), k=2D+2.
K5 is the fifteen-dimensional descent space; S_A is its five-dimensional
trace annihilator. The finite tests also use h6, where the sources and
rank55 quotient are defined. Eta has either sign.

## The repair supplies nonzero directions

Let Theta_s,[n]=sum_(j=0..n-1) q^binom(j,2) z_s^j, with the empty sum
zero. The proposed finite shear on a source dual is

    Gamma_n=gamma0+Theta_0,[n] gamma1+Theta_1,[n] gamma2.

Project Gamma_n along the fixed annihilator S_A of the descent space.
Each of the fifteen rational coordinate functionals, after its full
denominator is cleared and its integer-coordinate gcd divided out,
is an actual primitive vector of Q. Its source coordinates have form

    (A, A Theta_0,[n], A Theta_1,[n]), A in K5.          (T1)

Unlike the zero full-source transfer eliminant, twenty-one consecutive
shears jointly separate all55 quotient-dual directions. To prove this,
suppose Gamma_n belongs to S_A for n=N,...,N+20 and put

    p_n=q^binom(n,2)z0^n.

Differences show p_n(gamma1+beta^n gamma2) in S_A for20 consecutive n.
Exactly,

    p_(n+10)/p_n=2^(13n+206)/a^(10n+155), beta=a/2.

This ratio is rational and beta^10 is not1. Combining the conditions at
n andn+10 gives gamma1 p_n and gamma2 p_n in S_A for ten consecutive n.
The residues of the t powers in p_n run over
E={0,3,8,11,15,16}, so these ten elements span a six-dimensional
Q-space. Multiplication by any nonzero element of F is invertible;
neither nonzero gamma1 nor nonzero gamma2 can send that six-dimensional
space into the five-dimensional S_A. Thus both vanish, and gamma0 lies
in S_A. This proves rational rank55 and hence real rank55 by scalar
extension. It makes no assertion about the sizes of the primitive rows.

## Exact divisibility cost for any two truncation lengths

More generally let n0,n1 be arbitrary nonnegative integers and let

    (A,B0,B1)=(A,A Theta_0,[n0],A Theta_1,[n1])

be a nonzero actual integral source in N with A in K5. Then A is nonzero.
Put L=m-2h, K0=L(L+21)/2+10. L3693's unique least multiplier term in every safe A source
gives A in a^K0 O; the subquadratic part of L10542 is not used. Define

    v=max(K0, tau_a0(n0), tau_a1(n1)),
    tau_a0(n)=max(0,(n-1)(n+20)/2),
    tau_a1(n)=max(0,(n-1)(n+18)/2).

The final term of each nonempty theta partial sum has a uniquely least
a-adic order. After multiplication by a^tau_as, its residue is a
monomial in t, a unit modulo a. Since B_s is integral, this forces
A in a^v O. This remains valid at a5 without treating O as maximal there.

Let n_h be the integer uniform dyadic remainder value in
[[theory/g1_tower/L10543_proportional_gap_first_source_null_cost/_index|the exact dyadic remainder estimate]]. Set

    tau_2s(n)=[26 binom(n,2)+b_s n]/20,
    b_0=295, b_1=275,
    u=max(0,n_h-tau_20(n0),n_h-tau_21(n1)).

The first omitted theta term is uniquely least dyadically. Because
R_s=A(Theta_s-Theta_s,[ns]) has value at least n_h for EVERY actual
integral source, v2(A)>=u. The norm of the nonzero algebraic integer A
therefore satisfies

    |Norm A| >= 2^(20u) a^(20v).                       (T2)

Two is totally ramified in F, and divisibility by a^v in all coordinates
contributes a^(20v). These primes are distinct. No ordinary theta value
or presumed irrationality is used in this lower bound.

For every real input representing the source class, the complete safe
coordinate bound gives

    max_sigma |sigma A|
        <=1600 k 2^Xmin ||Wy||_2.

Infimizing over the original input fiber and combining with (T2) proves
the exact lower bound

    log2 ||(A,B0,B1)||_Q
       >=u+log2(a)v-Xmin-log2(1600k).                  (T3)

It applies after every legitimate integer primitive division, since the
divided source must still belong to N. Output-only gcd division is a
different operation and is not controlled by this statement.

## The optimized rate misses the Q55 budget

Write alpha=log2(a), z_s=n_s^2/(2h^2),

    x=187/25, kappa=32/25, tau=8597/900.

For n_s=O(h), (T3) has leading lower coefficient

    alpha max(kappa,z0,z1)
       +(13/10) max(0,tau-min(z0,z1))-alpha x.          (T4)

Imbalancing z0,z1 cannot improve it. Since alpha>13/10 for a3 or5,
the minimum occurs at z0=z1=kappa. If a truncation grows faster than h,
its quadratic multiplier cost instead makes the norm grow faster than
h^2. Consequently every sequence of nonzero Taylor-line sources obeys

    log2 ||source||_Q
       >=[19357/1800-(31/5)log2(a)]h^2-o(h^2).         (T5)

At a3 the coefficient is about0.927121, above8/15. Even the elementary
upper bound log2(3)<8/5 gives the strict lower coefficient1501/1800,
still above8/15. Thus individually choosing and normalizing these
finite-theta source lines cannot supply the required short spanning set.
Allowing different cutoff lengths for the two sources does not repair
that cost. The a5 coefficient is negative; no a5 exclusion follows.

This is a cofinal barrier for (T1) and its unequal-cutoff extension.
It does NOT prohibit arbitrary combinations of different Taylor lines,
shared rational approximants, other mixed-grid auxiliaries, or the
actual quotient from having a short basis. Combinations that leave the
exact Taylor-line condition also leave the hypotheses of (T5).

## First tests

The exact finite construction at h6 scans n=0,...,56. Every row is
cleared and primitively divided in actual integral Q coordinates, and
its physical source is reconstructed to verify (T1). Twenty-one
consecutive shears have rank55 modulo 2^61-1, which certifies rational
rank55. The full scan has these descriptive log norms:

| a | smallest individual row | returned rank55 selection's largest row |
| --- | ---: | ---: |
| 3 | 594.82478 | 599.11963 |
| 5 | 838.61371 | 844.68559 |

The scan is a finite failure, not the proof of (T5). The local tests
check the exact dyadic and multiplier divisibility inequalities for all
855 source rows in each control. Eta reverses C but leaves these source
lines and the input norm unchanged. Known bounded-depth cyclic control
tapes are outside this growing family.

The failed link is now the ordinary price of these individual shear
directions, not their span or nonvanishing. The live remaining approach
is the fully arithmetic gluing-class estimate described in
[[theory/g1_tower/L10544_proportional_gap_arithmetic_dual_lifts/_index|the coupled dual-lift formulation]].
