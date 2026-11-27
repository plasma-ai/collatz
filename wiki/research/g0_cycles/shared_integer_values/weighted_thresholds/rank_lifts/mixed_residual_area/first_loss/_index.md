---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/first_loss
desc: Exact dependence alternatives and constant-forcing controls identify the first-loss gap; primitive common-profile exclusion is refuted and full-prefix repair remains open.
tags: []
sources: []
created: 2026-10-27T21:10:00Z
updated: 2026-10-27T23:37:07Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/first_loss

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/_index|..]]

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/first_loss/evidence/_index|evidence/]]: Exact replay of the terminal word box, dependence branches, congruent offset witnesses and two bounded primitive-content tests.

***

The target is exclusion of a nontrivial positive integer source with shared
rows 2^e_i*y_(i+1)=3*y_i+1. The
[[theory/g0_cycles/L2602_initial_mixed_residual_area/_index|initial-area lemma]]
gives a strict initial Gram determinant. Integer rank-gap profiles eventually
absorb, making that determinant zero. The open sufficient link is

    J_d>0 and all modulus-24d rank floors survive => J_(2d)>0.          (P)

Excluding the first loss only for ordinary integer unit sources is
target-equivalent; the rational-domain (P) is a sufficient proposed
strengthening. No weaker-keystone ruling or whole-target proof is claimed.
Both directions of normalized-area monotonicity are false on the witnesses
retained in the
[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/_index|parent construction]].
Those failures do not refute (P), since their areas stay strictly positive.

All proofs and finite tests on this page are author-recorded. The
[[theory/g0_cycles/L2603_mixed_residual_dependence/_index|dependence classification]]
is a proved reduction. The unit first-loss exclusion remains open; the primitive common-profile supplier below is refuted.

## Shared coordinates and the terminal identity

Use actual increasing order sigma, lower bound L=3, and

    (Av)_i=2^e_i*v_(i+1)-m*v_i, h0_sigma(j)=L+2j,
    a0=(y_sigma(0)-L)/2,
    aj=(y_sigma(j)-y_sigma(j-1))/2-1,
    (Pv)_sigma(j)=sum_(k<=j)v_k, B=AP,
    r_d=rho_d(a), b_d=(a-r_d)/d,
    h_(2d)=h0+2P*r_d, k_(2d)=(A*h_(2d)-c*1)/(2d).

Residues are least nonnegative integer residues of rationals, at moduli
coprime to their common denominator. Exact shared rows give Bb_d=-k_(2d).
For a nonnegative nonzero integer a, choose dyadic d<=max(a)<2d. Then
b_d=n is a nonzero binary vector and

    y=h_(2d)+2d*P*n,
    A*h_(2d)-c*1=-2d*B*n.                                (1)

The first absorbed dyadic modulus is 4d. A first area loss can occur earlier
with two nonzero dependent residuals. Multiplying (1) by arbitrary row
weights gives the same identity, not a second sign inequality.

| Last integer residual | d | sum_i(Bn)_i |
| --- | ---: | ---: |
| 3x-1 through 5 | 1 | 0 |
| 3x-1 through 17 | 8 | -1 |
| 5x+1 through 13 | 16 | -3 |
| 5x+1 through 17 | 4 | 0 |
| 3x+5 through 19 | 8 | 2 |
| 3x+5 through 187 | 128 | -3 |
| 3x+59 through 217 | 64 | 4 |

For positive Perron weights Phi and r=2^(sum(e_i)/K),
Phi(Bn)=(r-m)*Phi(Pn)>0 on a surviving nonzero profile with c>0.
The same positivity holds on the positive-offset controls. A negative sign
specific to exact c=1 has not been derived. No particular nonlinear row
weight has supplied it.

The finite terminal test covers all 87,380 words of lengths one through
eight with exponents one through four, reduced to 11,590 rotation
representatives for each of (m,c)=(3,1),(3,-1),(5,1),(5,-1). There are
respectively 1,3,2,1 positive distinct integer closures. The ordinary unit
case is only the trivial source, so the box supplies no sign evidence on a
nontrivial ordinary terminal domain. All required literal controls are also
checked separately, including the exponent-five control outside that box.

**Post-mortem.** The terminal equation retains integrality and shared
incidence but adds no inequality. The full mixed residuals retain more
information than either tested scalar projection.

## Exact dependence alternatives

Let F_(p,d)=B*(b_d-rho_p(b_d))/p for p=2,3, and let J_d be the Gram
determinant of these two integer vectors. Suppose the modulus-12d floors
survive and J_d=0. By L2603:

1. A zero quotient vector forces q=1. This is the ordinary branch that a
   proof must exclude, not a contradiction by itself.
2. For nonzero dependence write b2=lambda*b3. If lambda!=3/2, set
   beta=2lambda/(2lambda-3) and t=rho_3(b_d)-rho_2(b_d). Then
   b_d=rho_2(b_d)+beta*t, t is nonzero with one sign, and q divides Bt
   coordinatewise. In the positive unit case q<=2^(max(e_i)+1)*K.
   This bounds a rational denominator and does not exclude q=1.
3. The exceptional slope lambda=3/2 is exactly

       h_(4d)=h_(6d)=h_(12d),                            (2)

   with both quotient vectors nonzero. A common profile with zero tail is
   outside this nonzero clause.

The branch replay uses 17 retained sources and 392 bounded distinct unit
sources above one. Among 101 tested surviving states, 40 are independent,
57 have a zero quotient, and four are noncentral. They are 3x-1 through 17
at d=4, 5x+1 through 13 at d=8, offset-five through 19 at d=1, and
offset-59 at d=32, with beta=-2,-2,4,-2. No nontrivial unit dependent state
occurs in this finite test.

A proposed stronger supplier on (2) is Phi(y-h)<=0 for every positive unit
source above one. It is unproved. Testing the 392 bounded sources at the
65 scales d=2^j, 0<=j<=64, finds six equal-profile states. Each has a
strictly negative deficit certified by rational root intervals, and each
fails rank floors. This is weak finite evidence, not a uniform inequality.

## Constant forcing and unit congruences are insufficient

The small closed integer control is

    word=(1,1,2,4), c=1225,
    y=(511,1379,2681,2317), a=(254,433,468,181),
    F_(2,1)=(305,305,307,301), F_(3,1)=(204,204,204,192),
    F_(2,2)=(153,153,153,144), F_(3,2)=(102,102,102,96).

Thus J_1=22561200>0 and J_2=0 with nonzero ratio 3/2. Every rank floor
survives. The common profile is h_8=h_12=h_24=(7,11,17,13), with
A*h=(1,1,1,73) and c=1 modulo 24. This refutes propagation from connected
integer matching, positive constant forcing and these unit congruences alone.
It does not satisfy exact c=1. Its minimum is below c and its common content
gcd(c,y_0,...,y_3) is seven. The normalized unit source
(73,197,383,331)/175 fails its minimum floor.

Requiring the minimum to exceed the forcing does not repair that inference.
An exact control satisfying that extra requirement is

    word=(1,2,2,2,2), d=16777216,
    c=27179089921,
    y=(43547166379,78910294529,65977493377,
       56277892513,49003191865),
    h_(4d)=h_(6d)=h_(12d)=
      (60622507,191597057,143697793,107773345,80830009).

Here min(y)>c, c=1 modulo 12d, J_(d/2)>0 and J_d=0 with both vectors
nonzero. All floors survive. The common content is 101037509. Its unit
normalization is (431,781,653,557,485)/269, with minimum above one but
below the displayed minimum lift.

These examples have an explicit source: for a unit rational source n/q
satisfying (2), choose a sufficiently large positive k congruent to
q^(-1) modulo 12d. Then Y=kn and c=qk have the same residues and rank
order, and every floor eventually survives. If min(n)>q then min(Y)>c.
The shared factor k cannot be removed while silently preserving the unit
congruence and the same profile. Both displayed controls lack exact forcing
one and primitive content. They do not refute a unit-specific construction.

## Refuted primitive-content supplier and remaining gap

The tested central-branch proposal is:

    For a connected positive odd integer source A*Y=c*1 with m=3,
    c>0, min(Y)>c, gcd(c,Y_0,...,Y_(K-1))=1 and c=1 modulo 12d,
    equality (2) forces the common profile to equal Y.                  (C)

This assertion is false: the primitive offset-871429 source in
[[theory/g0_cycles/L2605_primitive_central_exclusion/_index|L2605]] meets
every hypothesis and has a nonzero common-profile tail at d=72619.
That scale is not dyadic, so the dyadic-only restriction is not refuted.
The [[theory/g0_cycles/L2604_constant_forcing_clearings/_index|clearing lemma]]
shows that the proposed common-divisor supplier only recovers the existing
denominator. The stricter total-residue-budget repair is
[[theory/g0_cycles/L2611_primitive_prefix_central_exclusion/_index|open]].

The first test reconstructs all 11,333 positive distinct nonintegral unit
closures in the bounded word box and takes their primitive integer offset-q
clearings. At scales with 6d<=max(a) it finds 756 central states, nine with
minimum above the forcing, and none unit-congruent. There are separately
2,156 eligible unit-congruent states, 78 with minimum above the forcing,
and none central. This is a finite domain, not a classification.

The second test follows odd seeds at most 2001 for offsets 25,49,...,601,
with a 3000-step and 256-bit guard. It finds 110 primitive cycles, two with
minimum above their forcing, and five eligible unit-congruent states on those
two. There is no central counterexample and no guard is reached. The search
does not enumerate all cycles of these maps.

**Post-mortem and continuation.** Primitive content does not repair
the all-scale common-profile exclusion. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/_index|joint prefix and cyclic-interval construction]]
retains additional full residual blocks from the same forcing. Its joint
area is strict on all five primitive witnesses; its noncentral
ordinary loss has d<8K. Terminal zero and general central loss remain
open. Neither L526 nor unit positivity propagation is proved or refuted.

## Controls, integrality and reproduction

The 3x-1 controls change the sign and minimum inequalities. The 5x+1 controls
change the multiplier and rank incidence. The trivial source uses L=1 and
has zero quotients from the start. Offset five, offset 59 and the two new
controls retain positive multiplier-three rows but lack literal forcing one.
Their normalized unit sources do not supply an ordinary integer countercycle.

Ordinary integrality supplies finite radix termination. Integral forcing
supplies the denominator divisibility, while primitive content alone does not
exclude the common-profile branch. Every actual value appears in both incident
equations. Rational residue integrality does not supply integer closure.
The finite-window scope of L2182 and specified linear projections of L2905
do not classify these source-conditioned nonlinear cuts.

The [evidence entry point](evidence/main.py) reconstructs the controls and
all reported bounded domains, with exact arithmetic and no private inputs.
Its [coverage page](evidence/_index.md) identifies each check and limitation.
Successful execution is neither independent review nor proof of (P).
Its bounded absence result does not supersede the explicit refutation of (C).
