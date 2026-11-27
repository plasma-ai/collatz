---
name: research/g0_cycles/shared_integer_values/coupled_pencils/pencils
desc: >-
  Full-power coefficient-content consumer, its exact five valuation, and a same-root 71 counterexample to two-state equality.
tags: []
sources: []
created: 2026-10-27T21:40:00Z
updated: 2026-10-27T22:30:54Z
---

# research/g0_cycles/shared_integer_values/coupled_pencils/pencils

The [[research/g0_cycles/shared_integer_values/coupled_pencils/_index|source definitions]] apply throughout. The consumer is [[theory/g0_cycles/L2522_coupled_pencil_consumer/_index|L2522]], the five-valuation calculation is [[theory/g0_cycles/L2527_two_state_pencil_five_valuation/_index|L2527]], and the same-root counterexample refutes [[theory/g0_cycles/L2523_two_state_pencil_exact_content/_index|L2523]]. The fixed correction and R_j are defined in the [[research/g0_cycles/shared_integer_values/coupled_pencils/shadows|residual formulas]].

## The coupled consumer: proved

For actual states h_0=sigma(f), h_(j+1)=sigma(2h_j), define

    Pcal_r = core(content_(T_1,...,T_(r-1))
             Res_X(F_+, P_h0 + T_1 P_h1 + ... + T_(r-1) P_h(r-1))).

Here content means the gcd of all integer coefficients, not the gcd of
values at integer parameters. The constant coefficient is the nonzero
upper resultant already supplied by L2507, so Pcal_r is positive.
Setting later parameters to zero proves Pcal_(r+1) divides Pcal_r.
For example Pcal_2 divides the gcd of the two upper observations.

Every Pcal_r retains the full true content g. In fact, modulo g,
F_+(3)=0 and P_hj(3)=0 for every j: the latter is 2^j N_0 modulo D.
Both polynomials in the resultant therefore have the monic factor
X-3 over (Z/gZ)[T_1,...]. Their resultant is zero over that ring, so
every integer coefficient is a multiple of g. No radical or
squarefree reduction was used.

For a prime p not dividing six, p divides the coefficient content
exactly when F_+,P_h0,...,P_h(r-1) have a common root over an algebraic
closure of F_p. Indeed, the reduced resultant is the product, with
anchor multiplicities, of linear forms

    P_h0(alpha) + sum_j T_j P_hj(alpha)

over the roots alpha of the monic anchor. A product in this polynomial
domain is identically zero exactly when one entire factor is zero.
This statement concerns coefficients even when the ground field is
small. It does not infer a zero polynomial from vanishing on F_p.

One possible replacement supplier is

    Jhat_r = gcd(C_2, Pcal_r),
    gcd(D,Jhat_r) < D   (or the stronger Jhat_r < D).

The consumer is proved; either uniform strict inequality is OPEN on
the full primitive normalized minimum-three literal source domain.
Either inequality implies the win; no equivalence or weaker
keystone standing with the win alone is asserted. The
[[research/g0_cycles/shared_integer_values/coupled_pencils/content_split|exact
content decomposition]] separates the win from the additional
non-completion condition without ruling out estimates of the certificate.

## First tests of the coupled consumer

`evidence/util/pencil_coefficients.py 13` computes the entire two-state pencil by exact
rational interpolation, checks every coefficient is integral, and
replays two values outside the interpolation grid. On the 12625
primitive sources in the stated K<=13 domain, Jhat_2<D in every case;
five full certificates strictly improve C_2. This is a finite test,
not a proof of the supplier. The 36-state neutral-zero witness gives
Pcal_2=g=833521; the 49-state rotation witness gives Pcal_2=25 and
C_2=g=5, so their intersection remains five.

All nine physical controls retain their full denominator in the
coupled consumer: the unit fixed point, the signed cycles through five
and seventeen, both 5x+1 cycles, both offset-five cycles, offset 59
and offset 47. Positive dissipative controls use their actual legal
stabilizations with their own multiplier and forcing. On the two
signed controls the positive-dissipation theorem does not apply; only
the algebraic consumer is tested, taking the actual integral quotient
as u, for which 2f-Mu=f. Their true denominators still divide every
pencil coefficient. The 27 transient has no cyclic anchor, so no
closing resultant is assigned to it.

The coefficient content really repairs root changes in the retained
lane construction. For the uniform five-power family ell=13*5^t,
t>=1, the full two-state pencil satisfies

    v_5(Pcal_2)=1,

whereas both separate upper norms retain 5^(t+1) and v_5(g)=0.
For completeness the uniform calculation is as follows. Modulo five,
the fixed correction C=2P-H_b has factors of degrees 1,1,5,9. The
linear factors are X+2 and X+3. On the other two factors, X/3 has
order dividing 5^5-1 and 5^9-1, respectively. Thus t is periodic
modulo five or nine in the relevant powers. Checking every class
proves neither factor can meet
(X/3)^(663*5^t+1)=1. Thus

    gcd(C,F_+) mod5 = X^2+1.

The true root X=3 is not a root of R_0. The only common root of
F_+,R_0,R_1 modulo five is X=-3. The anchor derivative is a unit,
so its lift alpha differs from -3 by a multiple of 5^(t+1).
Consequently R_0(alpha) has valuation at least t+1, while
R_1(alpha)=2R_0(alpha)-C(alpha)G_3G_ell has valuation exactly one.
All other anchor roots contribute a primitive linear factor to the
pencil. Multiplicativity of the polynomial Gauss valuation in the
unramified splitting extension gives coefficient-content valuation
one. The common factor H contributes no five. This proves the full
valuation, rather than merely a failed same-root witness.

For the 941 examples, exact modular polynomial gcds show no common
root of the two residual states and the upper anchor. Thus 941 is
absent from Pcal_2 in both retained examples. `evidence/util/compact_pencils.py`
tests eight five-power instances using compact formulas and both
941 examples; no enormous word or resultant is materialized there.
`evidence/util/fixed_root_algebra.py` retains the uniform finite-field calculations.

An initial fixed-factor repair also passed. Put

    p_star = B^2+AB+A^2 = 52024479480558217.

This is prime; the producer retains a Lucas certificate using the
complete factorization of p_star-1. Modulo this prime, C factors into
degrees two and fourteen. For each factor q of degree d, the exact
power of X/3 modulo q at exponent (p_star^d-1)/81 is a nonidentity
constant, respectively 18161628426330698 and 42152761486442918;
the power at p_star^d-1 is one. Every root of C therefore has a
nontrivial three-primary order. Since K+1=51ell+1 is prime to three,
no such root is an upper-anchor root. The exceptional geometric-sum
roots are only X=3, where R_0 is a unit modulo p_star. Hence the
residual two-state pencil misses p_star uniformly for all nonempty
second lanes with period coprime to three. This proves a D-part
deficit for that family, not the original full C_2 size bound.

## Same-root pollution survives the two-state repair: refuted input

The claim that coupling two actual states eliminates every surplus
prime is FALSE, even in the same lane family. A solved root equation
gives

    ell=17, second marks (6,13), K=867, E=1377,
    p=71, alpha=25, alpha/3=32 of order seven modulo 71.

The actual entry and second-state polynomials both vanish at alpha;
the upper anchor vanishes there as well. Their true full numerator
at three is 66 modulo 71. Thus 71 divides Pcal_2 but not g. This
uses one shared root, so it is not the previously known distinct-root
failure. `evidence/util/shared_root_search.py` solves the cyclic subgroup
equation and then materializes the complete word and legal carry.
It found the example at the first eligible correction root, among
five eligible small primes. It does not assert Pcal_2>=D.

Post-mortem: retaining one residue root removes the old unbounded
five-power construction, but the actual carry correction itself has
new common roots. The repair tested next uses the next actual carry
to eliminate this fixed correction, rather than imposing another
unrelated norm or an arbitrary second polynomial.
