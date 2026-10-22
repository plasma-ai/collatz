---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/simultaneous_output_selection
title: Simultaneous integral outputs after polynomial relations
desc: |
  Bounded shifts supply a short correction space inside the actual
  joint-division lattice. Its quotient has exactly the local determinant
  multiplicity as dimension. The escaping integral class still needs
  a uniform height estimate.
tags: []
sources: []
created: 2026-10-21T17:15:01Z
updated: 2026-10-21T17:19:59Z
---

# Simultaneous integral outputs after polynomial relations

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/simultaneous_output_selection/account|account]]: The actual smaller quotient has a paid correction space. Exact
finite outputs refute a minimum-degree bound and support
keeping degree freedom. The uniform escaping-class minimum is open.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/simultaneous_output_selection/evidence/_index|evidence/]]: Replays four polynomial repairs and the exceptional-five control,
saturates two entire normal-degree output planes, and verifies
full short spans in larger degree slices of the same literal sources.

***

**Standing.** Author investigation by Plasma AI. The shift-growth and
correction arguments below are author-recorded. The uniform escaping
height estimate is open. No independent verification or solution of
L528 is claimed.

The target is the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/degree_budget/_index|actual-degree
weighted consumer]]. The construction prices the integral output after
polynomial presentation relations have been removed. Its main question
is whether the resulting class lattice contains a sufficiently small
class whose evaluation leaves the fixed source line.

## Fixed source and intended implication

Fix one hypothetical infinite positive literal source with symbols
`0 -> 222`, `1 -> 322`, actual individual depths and one even shortcut
after each depth. Use the anchor `Z=y+1` and fix `A=217-128Z_0`.
Write

~~~text
S_j=sum_(i<j) eta_i, b_j=(2/3)^S_j, F=sum b_j X^j,
x=512/729, C=729X-512, F_2(x)=A/217,
r=ceil((2s-1)/3), N=3r+1, d=2r, n=d+1,
a=d+ceil(r/2), m=min_(0<=k<=d)(S_(a-k)-S_(d-k)),
L_k=2^[S_a-S_(a-k)]3^[S_(a-k)-m],
Q_u=sum L_k u_k X^k, P_u=trunc_d(Q_u F), R(u)=(Q_u,P_u),
A_N={(Q,P) in Q[X]^2: QF-P=0 mod X^N},
H_p=n^(4p)3^(pr).
~~~

The subscript on `F_2` specifies the 2-adic evaluation. It is not
identified with the real value. The index s is normal:
`det(b_(i+j+1))_(0<=i,j<s) != 0`. Lower degrees always mean zero
padding in this original centered lift.

At unbounded such levels of this same source, the consumer forces
`AQ(x)-217P(x)=0` for every integral centered pair of actual degree
D whose norm is at most `K n^c 729^(d-D)H_4`, with K,c fixed
across levels. Its strict exponential margin is `3^18<2^29`.
Finite cylinders with changing anchors do not imply that condition.
[[theory/g2_divergence/L777_uniform_weighted_order_height/_index|L777 supplies
the normal indices and source identity]],
[[theory/g2_divergence/L778_centered_weighted_short_span/_index|L778 supplies
the original integral lift and counting estimates]], and
[[theory/g2_divergence/L783_weighted_root_division/_index|L783 supplies
integral joint division with contraction 217]]. All three have
author tier 0. The original-sign modular consumer, its same-prime
full and untrapped jumps and its low-collision condition remain
separate. L683 is not assumed.

For r at least 128, set

~~~text
h=ceil((d-s)/2), t=floor((d-s)/2), epsilon=h-t,
D_0=d-h=s+t, H_mid=n^7 3^ceil(7r/4).
~~~

Let S be the entire set of integral original-centered pairs in
`A_N[D_0]` with norm at most H_mid. Put `U=span_Q S`,
`M=Q[X]U`, and `U_j=sum_(i=0..j) X^i U`. The definition of
U_j is unchanged if X is replaced by Y=2X. Let kappa be the
codimension of U in `A_N[D_0]`, and write the determinant of M
as a nonzero rational constant times `X^N D_mid`, with
`delta=deg D_mid`. The lower-degree count gives

~~~text
rank_(Q[X]) M=2, delta<=kappa<=t,
3^t H_mid<=H_2, D_0+t=d-epsilon.
~~~

The elementary qualification argument is given below. Under the
fixed-source forcing condition, U evaluates with rank one. Put
`e=v_C D_mid`, so `1<=e<=delta`. This is its own multiplicity;
no bound for the multiplicity of the larger full H_2 span is used.

The exact rational output space and its integer lattice are

~~~text
V={R in A_N[D_0+t-e]: C^e R in U_t},
J_e={u in Z^(D_0+t-e+1): R(u) in V}.
~~~

An off-line member with norm at most
`K n^c 729^(epsilon+e)H_4` would close this local weighted
exclusion. An output of final degree at most `D_0-1` instead
receives `K n^c 729^(h+1)H_4`. Neither condition is asserted.
Even a completed local exclusion would leave the full P5 and
L528 composition open.

## The held output link

[[theory/g2_divergence/L965_simultaneous_output_quotient/_index|L965]]
proves the following assertions at author tier 0. Put

~~~text
W=U_(t-e), M^sat={R in A_N: C^e R in M}, D_mid=C^e E.
~~~

The increments `dim U_j-dim U_(j-1)` decrease to two by
`j=kappa-delta+1`. Since `t>=kappa>=delta>=e`, the final e
increments are two. Consequently

~~~text
W=V intersect M, V/W is naturally M^sat/M, dim(V/W)=e.
~~~

For any R_0 in U with `Q_0(x)!=0`, an explicit class map is

~~~text
theta(V)=det(R_0,V)/(X^N E) modulo C^e,
Gamma=theta(J_e), escape <=> theta(V)(x)!=0.
~~~

This quotient removes all polynomial relations. Its correction
space belongs to the actual smaller J_e: it is spanned by
`(2X)^j R`, R in S, `0<=j<=t-e`, whose centered norms are
at most `H_corr=3^(t-e)H_mid`. Every class already belonging
to Gamma, with quotient gauge B, has an integral lift of norm
at most `B+(dim W)H_corr/2`. No integral presentation in a
selected basis is required. The correction term is paid by a
polynomial multiple of H_2.

Every rational class has a representative of degree at most
D_0-1. An integral class need not have an integral representative
of that degree with controlled height. Rounding along W can raise
the degree to `D_0+t-e`; that output receives only
`729^(epsilon+e)H_4`. The larger `729^(h+1)H_4` allowance
is available only for an actual final degree at most D_0-1.
No second prime-three saving is charged after that degree credit.

The [[theory/g2_divergence/L965_simultaneous_output_quotient/_proof|proof]]
includes the complete lower-degree qualification, the exact class
map, its integer-kernel construction and this degree limitation.

## Remaining arithmetic test

The proposed proof route is to compute or control the actual
integral image Gamma after exact polynomial relations, construct
an escaping class within the paid gauge, and apply the correction
estimate with the final lift's degree. The output lattice must be
intersected with the integers before any class is normalized. Scalar divisibility
of a functional and a rational presentation do not supply that
membership. The exceptional-prime control remains applicable.

The prescribed one-event polynomial repairs test that the
construction does not charge the irrelevant constant-only
`M^e` presentation cost. Finite tests cannot establish the
fixed-source uniform estimate. The status of that estimate and
the next discriminating test are stated with the evidence below.

## Minimum-degree compression fails its finite allowance

The first proposed quantitative specialization was to construct
an escaping integral output in the entire minimum-degree plane
`A_N[s]`, exploiting its largest actual-degree allowance. This
is stronger than the required output construction. Its finite
K=1,c=0 version can be decided by saturating that plane before
pricing any basis or presentation.

[[theory/g2_divergence/L966_output_degree_separation/_index|L966]]
gives the exact comparisons in the original centered coordinates:

| Literal prefix | Entire degree-s nonzero minimum | Paid allowance at degree s | Larger short slice |
| --- | --- | --- | --- |
| r=129,s=194 | between `2^1463` and `2^1466` | between `2^1554` and `2^1555` | degree 226, rank 66, norms `<2^41` |
| r=171,s=257 | between `2^2183` and `2^2187` | between `2^2027` and `2^2028` | degree 298, rank 84, norms `<2^50` |

At r=129, two independent normal-degree outputs have independent
evaluations and fit the allowance. This prices the actual output
on the same literal prefix as the failed global scalar-map
control. The global map need not be small on every short input.

At r=171, **every** nonzero integral output of degree s exceeds
the finite allowance. An explicit primitive splitting describes
the full lattice, including every prime; exact Gauss inequalities
give the lower bound. Changing the two rational normal generators
cannot evade it. On this same source, the 84 retained rows in
degree `D_0-1=298` have norms below 2^50, span the whole
slice, fit their own actual-degree allowance and have evaluated
rank two. Keeping that degree freedom repairs the finite failure.

Both examples' entire H_mid spans are the full D_0 slice,
so their actual e_mid is zero. Their positive literal finite
cylinders have prefix-dependent anchors. Thus neither is a
forced-line example, an original qualifying-window counterexample,
or a lower bound for J_e under its stated antecedent. For any
formal e between one and t, however, their full shifted spans
contain C^e times the displayed low-degree outputs. This checks
the rational membership operation without inventing a positive
e_mid for these sources. No finite failure at K=1,c=0 refutes
the eventual fixed-K,n^c target.

## Checked controls and standing

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/simultaneous_output_selection/evidence/_index|exact
evidence]] first recovers all four one-event repairs at e=1,2,4,8.
It preserves their source order, original centered integrality,
actual output degree 195 and off-line evaluation, and pays the
total polynomial-map and output norms. It also checks the actual
physical-Q degree/order failure and the whole seed-line
exceptional-five implication. The two output comparisons then
reconstruct the complete normal planes and verify every retained
larger-slice row. These are author checks, not independent review.

L965 and L966 are author tier 0. The fixed-source consumer and
the source/order/lift inputs remain at their stated author standing.
No outside theorem or novelty claim is used. The outer U/I.5/SM
premises remain candidate-author premises; this construction supplies
neither the original-sign `E_r<r/10` condition nor the same-prime
full and untrapped jumps. It does not settle L528.

## Post-mortem and revised proof sketch

**Presentation pricing.** Constant-only cancellation charges M^e
on the one-event inputs. Its failure is algebraic: it discards the
polynomial relation that gives an actual quotient of size O(M).
The checked repairs retain that relation and pay the total output.
The selected-pair bilinear route survives; smallness on every
short input remains an unnecessary additional requirement.

For pairs ordered as (Q,P) and `phi_T(R)=det(T,R)/X^N`,
the exact orientation is

~~~text
phi_T(R_0)R_1-phi_T(R_1)R_0=-det(R_0,R_1)T/X^N.
~~~

This agrees with the explicit negative polynomial repair. The
sign has no effect on the norm, degree or escape bounds.

**Minimum-degree compression.** This attempt maximizes the degree
credit but leaves only a two-dimensional integer lattice. The
r=171 certificate shows that its true minimum remains too large
after complete saturation. The cause is the sparse integral
intersection, not an unreduced choice of generators. The replacement
keeps the available coefficient freedom: the degree-298 slice of
that same source has 84 independent very short integral outputs.
The finite route choice therefore favors direct selection with
degree freedom. It does not justify another normal-basis search.

**Quotient geometry without an arithmetic bound.** Exact polynomial
relations reduce the rational output question to e dimensions and
prove a cheap integral correction once a class belongs to Gamma.
They do not bound the size of an escaping class of Gamma. Nor
does a rational representative of degree D_0-1 make the
low-degree integral image have small index. Trying to infer either
estimate from dimension alone leaves a real gap. There is no
counterexample here to the full uniform output mechanism.

The revised sketch has four links. The entire lower-degree family
and its allowed shifts are qualified. L965 identifies its actual
output quotient and proves the short correction space. The missing
link is an all-prime estimate for one escaping class, or a direct
integral output, paying the degree of its final lift. Only then may
the actual-degree consumer be applied at unbounded levels of the
same fixed source. The full L528 composition is a separate step.

The next discriminating question is quantitative: does the fact that
U contains **every** H_mid-short integral pair bound the least
escaping class of the actual Gamma, with quotient gauge plus its
paid correction below `K n^c 729^(epsilon+e)H_4`? An alternative
is to control the low-degree integral image and its lifts within
`K n^c 729^(h+1)H_4`. An argument must use that whole-family
hypothesis or give a checked sufficient subset; the quotient rank
and a chosen generating presentation do not supply it. The uniform
minimum has not moved quantitatively in these tests.

**Slack.** The requested supplier is sufficient for the local
weighted exclusion, with no proved converse. One escaping output
on an unbounded subsequence suffices; a uniformly short basis,
every aligned level and K=1,c=0 are stronger demands. Any fixed
polynomial factor is allowed, and the final degree can vary.
Within this chosen output route, passing to Gamma with its paid
correction reformulates the remaining height problem. It is not
an equivalence with the local exclusion or L528. The next owner
must attack that arithmetic estimate or change the primary
mechanism, rather than count another rational identification as
its solution.

## Mechanisms not in this map

- **Real separation from the negative source line.** A different
  supplier would prove, at unbounded aligned levels of the fixed
  source, an integral paid pair with Q(x) nonzero and
  `|Q(x)F_R(x)-P(x)|<F_R(x)|Q(x)|`, where F_R is the positive
  real sum. This would force P(x)/Q(x)>0, incompatible with
  A/217 for a positive literal start Z_0 at least two. The first
  test is a certified geometric-tail enclosure for this inequality
  on the retained source prefixes, with arbitrary binary tails;
  the [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/reciprocal_series|reciprocal-series
  dual control]] already obstructs an all-level nonnegative-numerator
  requirement. This is a proposed analytic
  supplier, not an identification of F_R with F_2. It is not
  pursued here because the tested construction concerns integral
  output classes and supplies no such real separation estimate.

- **Transfer of valuation/height accounting from the G1 program.**
  A possible transfer is a telescoping bound on the index of the
  low-degree zeroth-jet image in `Gamma_0=ev_x Gamma`, retaining
  the contribution of every exceptional prime. Write Gamma_low,0
  for that low-degree image. The theorem to attempt is
  `log[Gamma_0:Gamma_low,0]<=6(h+1)log 3+O(log n)` with constants
  fixed for the source, together with a paid short lift of a
  primitive nonzero low-degree zeroth jet. An index estimate alone
  would not settle output height; controlling every higher jet is
  unnecessary for one escape. The prime-three part would compensate
  the already priced degree change, not give a second gain.
  A first test is the exact image for the four polynomial
  repairs, including their full C-primary relations and all prime
  costs. This is a suggested transfer of an accounting strategy,
  not a G1 theorem assumed here. It is deferred because no local
  source charge giving that index bound has been established,
  and its source-level valuation argument is separate from the
  output construction tested above.
