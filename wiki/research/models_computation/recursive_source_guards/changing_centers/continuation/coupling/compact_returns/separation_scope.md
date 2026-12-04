---
name: research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/compact_returns/separation_scope
desc: "Nonexact height bounds, essential periodic exceptions, and precise survivor-set limitations."
tags: []
sources: []
created: "2026-10-29T17:30:00Z"
updated: "2026-10-29T17:30:00Z"
---

# research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/compact_returns/separation_scope

***

All deductions here are author-recorded. Height means logarithmic rational
height, with the fraction reduced. Keep one positive L5511 original
A=121033243190+125524238436*j, j>=0, throughout any native transition.

## Nonexact separation

At a native cut2^t*x_t=3^(A+o_t)+C_t, C_0=-10. An O changes C to
3C+2^t and E preserves it. Thus C is prime to3 and odd for t>=1.
The critical center Y_t=-C_t/3^o_t satisfies

    v2(3^A-Y_t)=t+v2(x_t),
    o_t*log3<=h(Y_t)<=t*log6+log11.

The latter follows from |C_t|<=11*2^t*3^o_t and o_t<=t. Positivity
gives Y_t!=3^A. Using [[../library/yu_1999_padic_logarithmic_forms_ii/_index|Yu (1999), Theorem 1]],
for a rational2-adic unit Y!=3^A and A>=3,

    v2(3^A-Y)<K0*log3*max(h(Y),log2)*log A,
    K0=1.1e9.

The parameter substitution is K=Q(zeta_3), p=2 inert, d=2,e_p=1,
f_p=2,q=3,u=1,kappa=2,theta=2,n=2,omega_3(2)=1, alphas(3,Y),
exponents(A,-1), B=A. The field conditions(1.2),(1.9) hold and Xi
is nonzero. The explicit constant calculation is also displayed in
[[theory/models_computation/source_elimination/L10038_compact_return_rank_growth/_proof|the periodic-return proof]].
The theorem statement and settings(1.3)-(1.10) were checked against the
published PDF's printed pages338-339 on2026-10-29; setting(1.2) was read
in the held transcription. The source proof was not independently audited.

A minimum over *all* rational centers with valuation at least t includes
Y=3^A, of fixed height A*log3 for every t. It cannot have a positive
lower bound growing without limit in t. Excluding that exact center is
essential. For t>=4 every remaining admissible Y is9 modulo16, hence
not +/-1 and of height at least log2. The corrected lower bound is

    t/(K0*log3*log A)<h_min_nonexact(t)<=h(Y_t).

This is a bound on one center. It does not identify that height with a
cumulative signed price. Summing critical heights over all O updates,
for example, costs at least o_t*(o_t+1)*log3/2.

Absorb the known denominator into the exponent instead: with M_t=-C_t,

    t+v2(x_t)<K0*log3*max(log|C_t|,log2)*log(A+o_t).

This retains possible numerator cancellation. A source-specific upper
bound on this numerator during arbitrary unpaid continuation is unknown.
Neither of these lower bounds rules out a mixed signed charge using
more of the actual source and the full affordable bank.

## Periodic centers and clocks

A rational periodic point y_w of period p, shadowed after t0, has
pulled-back center Y=Y_t0+2^t0*y_w/3^o_t0. Its height is at most
(2t0+p)*log6+log22. If Y!=3^A then the same theorem bounds a shadow
length l by t0+l=O((t0+p+1)*log A). The exact case cannot be omitted.

The ordinary positive source3^4-10=71 reaches1 at65, with o=37 and
C=420491770248316829. The1,2 cycle has pullback
(2^65-C)/3^37=81=3^4. Its remaining periodic shadow is infinite and
the logarithmic form is zero. This is not an L5511 original, but it
refutes positivity alone as a justification for a nonzero periodic form.
Negative or nonintegral cycle points cannot equal a positive integral
source iterate. Other positive integer cycles must be paid or excluded,
not silently removed by logarithmic separation.

The elementary bound x_t<n implies t>log2((3^A-10)/n); it concerns raw
value. Canonical-rank bounds must retain the pending E count v2(x_t).
Neither is a bound on the clock of every cheaper-head meeting, or on
proof length or digit inspection. An aperiodic block order can contain
arbitrarily long periodic stretches, by taking growing constant runs.

The five retained ordinary first-center lifts k4,5,7,11,19 have exact
valuations128,130,130,131,129 and k=2+v2(A-2). Their native mismatches
are replayed in the linked evidence. The excluded A=2 has source-1 and
Q*3^2-P=2^k. No post-exit payment is inferred from these valuations.

## Exceptional-set scope

For a fixed bank B, let K_B be the2-adic parameter set avoiding its
formal mergers. This is not automatically the full affordable-head
unpaid set. Let j*=-(A0-2)/DA. Then A(j*)=2, and

    r1=2+v2(A_j-2)=4+v2(j-j*).

During the all-O initial run no negative offset d can satisfy d+b_s=o_s,
since b_s<=s=o_s. For ordinary j>=0 the proximity is at most
log2(A_j-2)-2. This excludes one negative anchor, not the entire set.

[[theory/models_computation/source_elimination/L10030_nonidentity_germ_avoidance/_index|L10030 supplies a closed uncountable blocker]]
for all nonidentity germs with c in{1,5,7,10} and arbitrary integer d.
The parameter isometry carries it into K_B for every subbank of those
germs. Parameters eventually reaching rational periodic orbits form a
countable set: rational periodic points and finite inverse words are
countable, and the parameter map is injective. Consequently K_B is
not contained in that rational-type set. This refutes the narrow-bank
classification, not ordinary-parameter exclusion. It does not cover
extra constants such as17 or25 without another argument.

[[theory/models_computation/source_elimination/L10016_haar_affine_absorption/_index|L10016 gives Haar absorption for every integral relative state]],
also after conditioning on the four forced initial O letters. For
z=3^d*Y-c relative to x=Y-10, the unshifted initial state is e=d and
Crel=10*3^d-c if d>=0, or Crel=10-c*3^(-d) if d<0. Thus any bank
containing a globally affordable fixed germ has a Haar-null unpaid set
at that result's author standing. The c10,d-1 entrance is such a germ.
Haar-nullity supplies no pointwise statement for a prescribed ordinary j.

Finite-time survivors are not the cylinders intersecting the infinite
survivor set. For a countermodel, remove nonzero alpha with v2(alpha)=k
at time2^k and never remove0. At time t the survivors are
2^ceil(log2(t+1))*Z_2, of measure comparable to1/t and with about2^t/t
surviving depth-t classes. Their intersection is{0}, of dimension0.
Heavy finite tails do not prove near-full dimension of the limit set;
finite samples also give no asymptotic survival law.

Containing a truncated bank of offsets |d|<=D does not give containment
relative to every affordable offset. At a fixed horizon T every negative
offset that could formally merge lies in[-e_T,-1]. Complete scans for
three48-block Thue--Morse tests after OOOO, using c10,7,5 and that whole
interval, find no merger through148,340,532 respectively. Exact original
inputs are retained. These are separate finite lifts, not membership of
an infinite grammar in K_B or positive aperiodic exclusion. All three
ordinary-positive block obligations remain separate and open.
