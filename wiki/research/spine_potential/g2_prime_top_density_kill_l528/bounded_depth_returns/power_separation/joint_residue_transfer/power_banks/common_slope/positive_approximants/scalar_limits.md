---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/scalar_limits
title: "Scalar certificate counts and the limits of repetition interpolation"
desc: "A scoped target count does not decide actual-source coverage; exact lattice and nonanalyticity counterexamples preserve the remaining original-power gap."
tags: []
sources: []
created: 2026-10-28T07:20:00Z
updated: 2026-10-28T07:59:01Z
---

# Scalar certificate counts and the limits of repetition interpolation

***

These author-recorded arguments distinguish useful scalar facts from
the uniform supplier missing in the [whole sketch](_index.md).
Neither a formal-language count nor a failed analytic interpolation
refutes the accumulated original-power price.

## The scoped consumer dictionary

Let D={z>=4:v_2(z) in {2,3}}. An infinite literal future in D under
f_d(z)=(3^d z+2^d)/2^(d+1) would give a divergent shortcut Collatz
orbit. At an anchor x=z-1 of depth d, the next d shortcut steps
are odd and satisfy T^i(x)+1=3^i z/2^i for 0<=i<=d. Their depths
are d,d-1,...,0. The following even step reaches f_d(z)-1.

Every anchor is pd. For depth three, each later depth is at most
three, and its discounted value 3v_2(T^k(x)+1)-2k is at most
7<9 for k>=1. For depth two the first two subsequent depths are
one and zero; at k>=3 the discounted value is at most 3<6.
Thus the maximum is attained at the anchor. The anchors grow
by at least 9/8, and the intermediate odd steps increase x, so
the whole orbit tends to infinity. Consequently
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528 implies finiteness of every ordinary positive P5 future]].
The converse is not established here.

[[theory/g2_divergence/L4775_paid_switch_matching/_index|The conditional W6 slope]]
would give finiteness on the Z_N family only. An eventual
power-boundary bound still needs its remaining finite parameters.
[[theory/g2_divergence/L1016_p5_dyadic_joint_hit_criterion/_index|The full-hit criterion]]
and [[theory/g2_divergence/L4100_good_root_boundary_reduction/_index|the literal first-boundary reduction]]
have their stated scoped hypotheses. Membership in an endpoint
family with a repeated past does not imply an eventually
periodic future. The
[[theory/g2_divergence/L4782_fixed_family_boundary_sparsity/_index|fixed-family count]]
does not require that false identification.

The signed map 3x-1 uses its native coordinate z=x-1. Its z=4
anchor is positive, represents x=5,7,10,5 and fails strict growth.
In the literal quinary control,
14743768 maps first to 115185688, jumping dyadic bands from
23 to 26. The ternary bound 1<f_d(z)/z<2 and its every-band
consequence cannot be used unchanged for that control.

## A restricted scalar target count

Fix ordinary N>=20, write S_N=ln(N+1)+10 and
K_N=300 ln(2) S_N^2. Consider only this certificate class:
a word v of time t has a rational zeta in its departure cylinder,
alpha=1+22 zeta/7 is a two-adic unit multiplicatively independent
of 3, and the coarse two-logarithm estimate supplies

    v_2(3^N-alpha)<=300 h(alpha) S_N^2<t.            (1)

The [[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|published source statement supplies the valuation estimate used in this certificate]].
Its full proof is not reconstructed here. The following count is
elementary once this certificate definition is fixed; it does not
claim that every useful exclusion has this form.

For multiplicative height H, H(zeta)<=29H(alpha), so
H(zeta)<29*2^(t/K_N). There are at most 9H^2 rationals of height
at most H. Distinct departure words of equal time have disjoint
cylinders, since their first differing letter requires a different
depth. Hence at most 9*29^2*2^(2t/K_N) words at time t admit
such a target. Independence implies H(alpha)>=2, so t>K_N.

Let a_T count words of time T and let theta>1 solve theta^4=theta+1.
The recurrence a_T=a_(T-3)+a_(T-4) gives a_T<=theta^T. Counting
completions after an excludable prefix bounds the number at time T by

    9*29^2 theta^T sum_(t>K_N)(2^(2/K_N)/theta)^t
        <=C_0 theta^(T-K_N), C_0=4*9*29^2/(9/50).   (2)

Here K_N>20794 and the geometric ratio is less than 41/50.
The initial values at T=6,...,9 and the same recurrence give
a_T>=theta^(T-9) for T>=6. This also bounds the fraction covered
by this certificate class. No lattice experiment is a premise.

Equation (2) does not show that ordinary power words escape the
class. At a given time there is at most one actual word per N.
Over N in [X,2X] there are O(X) possible actual candidates, while
for T proportional to X the displayed upper bound, and even the
raw bound 2^(2T/K_N), are much larger than X. A small fraction of
the formal language can contain every relevant candidate. A large
formal complement need contain no word from the specified source.

There are also exclusions outside the class. At the same fixed
N=122420, Z_N is 40 modulo 128. For time seven and odd count five,

    E_23=172, 243*40+172=36 modulo 128,
    E_32=136, 243*40+136=0 modulo 128.

The fixed-source congruence excludes 23 and admits the actual
prefix 32. No certificate (1) has t=7<K_N. Dependent targets
3^j instead give exponent congruences by LTE; ordinary finite
source covers are also outside this count. Their remaining
source-height obligations are not made vacuous by (2).

Thus a theorem forcing every long actual word into a cheap
certificate class is missing. The count supplies no impossibility
theorem against such forcing by other paid source information.

## Exact minimum rational height in a cylinder

Searching coefficients i,j in [-3,3] of a Euclidean reduced
lattice basis does not necessarily minimize max(|p|,|q|) with
q odd. For word 2223, time 13, residue 6140, a reduced basis is

    b_1=(-16,4), b_2=(116,483).

The bounded search gives 471. In fact (404,411)=-18b_1+b_2 is
primitive, has height 411, and 404=6140*411 modulo 8192. It is
minimal: for odd 1<=q<=410, the least representative is
-4q-2048 when q=1 modulo 4, or 2048-4q when q=3 modulo 4.
The first absolute value exceeds 410 and the second is at least
420. At q=411, p=404 works. Similar failures occur at words
3223,3332,22223,32223; they do not refute (2).

An exact repair uses a Gauss-reduced basis with
norm(b_1)<=norm(b_2). At least one basis vector has odd second
coordinate, giving a feasible height H_0<=norm(b_2). For a
minimizing vector w=i b_1+j b_2, the angle bound sin(angle)>=sqrt(3)/2
implies

    |j|<=norm(b_1)*norm(w)/|det(b_1,b_2)|
        <=sqrt(2)/sin(angle)<=sqrt(8/3)<2.

It suffices to test j=-1,0,1. For each j, optimize
max(|ai+c|,|bi+d|) over the parity class giving odd denominator.
This convex piecewise-linear function is affine between its
coordinate zeros and the two crossings ai+c=+/- (bi+d).
An integer minimum lies beside one of these breakpoints. There
is no bound on i. Removing an odd common divisor preserves the
dyadic congruence. The [evidence](evidence/_index.md) checks this
repair against all smaller odd denominators for all 189 words
of times six through 24, and recomputes the census through 44.
All three fixed power prefixes retain their original N.
These are finite diagnostics, not source separation.

## Repetition is not a two-adic analytic variable

Keep N=5334230 fixed and put A=7*3^N+81, whose valuation is nine.
For the formal word 2^n followed by 3 the centred bank is

    S_N(n)=27*(A*9^n-72*8^n),
    2^(3n+4)*(Y_end+9)=S_N(n), Y=22z+7.

At actual n=2 its valuation is 13. Along n=2+2^k,

    S_N(2+2^k)-S_N(2)
      =27*(81A*(9^(2^k)-1)-72*64*(8^(2^k)-1)).

The two summands have valuations k+12 and nine. The difference
therefore has valuation nine for every k>=1, despite input
valuation k. This formula has no continuous two-adic extension
at n=2. The perturbed words are formal, not other actual futures
of this root. Restricting to one actual n provides no analytic
neighborhood.

For general u,v with data (t,o,E_u),(s,p,E_v), put
Q=3^o-2^t, R=3^p-2^s, c=22E_u-7Q, d=22E_v-7R and
Delta=Qd-Rc. The cleared u^n v bank is

    S_N(n)=3^p*[R*(7Q*3^N+c)*3^(on)+Delta*2^(tn)].

If Delta is nonzero, then along n_0+2^k its difference from
S_N(n_0) eventually has valuation v_2(Delta)+tn_0. The unit-power
term tends to zero in the difference; the nonunit-power term
does not. Independent actual realizers for n_0=1 are:

| u | v | t,o | N | Delta | jump valuation |
| --- | --- | --- | ---: | ---: | ---: |
| 23 | 32 | 7,5 | 698630 | -91080 | 10 |
| 223 | 2 | 10,7 | 419030 | 50688 | 19 |
| 233 | 2 | 11,8 | 698630 | 272448 | 17 |

Each comparison keeps its own original N. Dividing by a
three-power retains the nonunit base; dividing by a two-power
retains its reciprocal. Delta=0 removes the offending term and
returns the same-centre repeated-period case.

## Repairs and their precise remaining inputs

**Source-only interpolation.** For a fixed departure word,
alpha=1-22E/(7*3^O) lies in 1+8Z_2. Binary lifting and completion
show that k -> 9^k maps Z_2 bijectively onto 1+8Z_2 and
v_2(9^k-9^l)=3+v_2(k-l). If kappa is the unique root for alpha,
then v_2(9^k-alpha)=3+v_2(k-kappa). Counting one root does not
bound that distance at the original ordinary k=N/2.

For the fixed target alpha=-81/7, ordinary admissible exponents
10070, 57932630, 459939402480470 and
79904391811061489129284172630 give valuations of 7*3^N+81
equal to 12,24,48,99 and literal all-two future times 6,18,42,93.
Each row is a different source. They refute a bound inferred
from root count alone, not a source-dependent bound. The missing
input is a subcritical paid distance estimate on the words of
the same N.

**Auxiliary-place interpolation.** At prime five, both bases in
the displayed two-piece formula are units on each residue class
modulo four. The endpoint equation has a five-adic unit derivative
in Y and merely defines the graph Y=S_N(n)/2^(3n+4)-9. At the
same N=5334230 and formal n=4 this Y has two-valuation -7.
The graph has not supplied dyadic integrality or literal guards.
This defeats that repair, not every use of another place.

**Ordinary height.** Suppose an actual prefix of time T and odd
count O ends at y, followed by u^n with data (t,o,E), Q=3^o-2^t
and T'=T+nt. The positive centre F=Qy+E satisfies

    nt+2<=v_2(F)<=log_2(F).

The terminal centre is divisible by four and multiplication by
3^(on)/2^(tn) proves the first inequality. Each inverse centre
E/Q is at most four, and the prefix has y=(3^O/2^T)(z_0+sigma)
with 0<=sigma<4. Therefore

    2^(T'+2)<3^(O+o)*(z_0+8),
    T'<(3 log_2(3)/4)T+log_2(z_0+8)+o log_2(3)-2.

The multiplier exceeds one and the original Z_N source costs
N log_2(3)+O(1), not O(log N). This does not control unbounded
piece count. All available periodic fixtures, the first 128
blocks of both ordinary nonpowers and the literal quinary
prefix pass the one-piece instances. The signed centre at z=4
vanishes, so its nonzero-height premise fails.

**Rank and exceptions.** A fixed alphabet does not bound piece
count. Nor does a scalar rank-one group bound tuple rank: moving
one of k separated pulse positions changes only its coordinate
by 128/243, and these k ratios are multiplicatively independent.
This concerns the formal candidate family, not simultaneous
actual words of one N. An ESS solution count does not bound
exceptional coefficient heights. The fixed-run Subspace input
remains conditional, and the qualified near-unit ENS source is
not consumed.

In the common-slope bank a source-involving relation requires
coefficient height at least (805/3771)*3^N. The missing upper
bound after all paid bank-only quotients is not supplied by any
of these repairs. The [positive-approximation construction](_index.md)
replaces that exception question by a sign-and-height selection
question, with a complete explicit nonperiodic test and its
remaining adaptive gap.
