---
name: research/g0_cycles/dyadic_hole_lifting/reset_height/bounded_runs
desc: "Uniformly bounded runs do not repair rational height control; grouped ordinary words are excluded, but guarded switching defeats the count-only core."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-12-04T04:00:22Z
---

# research/g0_cycles/dyadic_hole_lifting/reset_height/bounded_runs

[[research/g0_cycles/dyadic_hole_lifting/reset_height/_index|..]]

[[research/g0_cycles/dyadic_hole_lifting/reset_height/bounded_runs/evidence/_index|evidence/]]: Complete grouped-block remainder, exact bounded-run rational controls and the fixed guarded switching counterexample.

***

The target is [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
The [[theory/g0_cycles/L2917_local_maximum_carry_graph/_index|complete
descent-state consumer]] still needs a whole-source language and
height comparison. The [[research/g0_cycles/dyadic_hole_lifting/reset_height/_index|reset
and run-quotient formulation]] supplies the exact coupled integer
system for the isolated-one alphabet. All deductions here have
author standing only.

## The attempted bounded-run repair

Put P=(1,2), E=(2), and, locally in this construction,

    U=P^3 E, V=P^2 E.

Every P-run has length two or three, every extra E-run length one,
and physical twos occur in runs of length at most two. At a cut
y=(x+5)/6, the block maps are

    U(y)=(2187/2048)*y+1/4,
    V(y)=(243/256)*y+1/4.

The repair would infer polynomial height control from these bounded
runs, a bounded minimum, small complete reset and all real quotient
guards. [[theory/g0_cycles/L2924_bounded_run_rational_height/_index|L2924
refutes that implication]]: primitive U^r V^t rational sources can
have bounded minimum above any prescribed floor, arbitrarily small
reset, every real quotient above one, and

    M/m>(2187/2048)^(K/17).

The mechanism is the concatenation of an expanding affine block
F(y)=a*y+b and a contracting block G(y)=c*y+d, with a>1,
0<c<1 and b,d>0. Writing u=b/(a-1), v=d/(1-c), the fixed
point of F^r G^t has

    y=(u+v)*(1-c^t)/(1-a^r*c^t)-u.

An irrational slope ratio permits a fixed small positive logarithmic
defect while r grows. The concrete U/V construction proves the
physical guards and primitivity; the general affine observation
alone makes no claim about languages forbidding these concatenations.

## Ordinary divisibility repairs the grouped family

Set Delta=2^(11r+8t)-3^(7r+5t)>0 and C_t=256^t-243^t.
The exact fixed-point identity is

    13*(139*y+512)*Delta=15552*2^(11r)*C_t.

An ordinary cut has integer y; since Delta is prime to 15552,
it forces Delta|C_t. [[theory/g0_cycles/L2925_grouped_block_cycle_exclusion/_index|L2925
proves Delta>C_t uniformly]], using the explicit logarithm bound
and all 2047 finite representatives below its tail. It excludes every
grouped word, not merely the sampled rational controls.

This argument does not reduce arbitrary U/V interleavings to their
two block counts. A proposed extension would keep the same core
C_T when the total number of V blocks is T. Its rational form,
gcd(Delta,rho)|C_T, fails even with all the real guards retained.

## A guarded primitive switching witness

Start with the exact retained
[run list](../evidence/assets/run_quotients.json), and swap the
adjacent entries starting at the four disjoint zero-based indices
3,5,10,66. Replace each resulting entry j by P^j E. The
[evidence](evidence/_index.md) reconstructs this one fixed input,
with no discovery search. It verifies:

- The physical word is primitive, with sixty U and seventy-six V
  blocks, K=800 and A=1268.
- Every exact physical phase is a positive rational odd unit; the
  minimum is strictly between 9235 and 9236.
- Every run quotient (x_i+5)/(6*8^j) is at least three. At all
  resets q=1, s is one or two, and the terminal quotient exceeds one.
- With rho the full numerator at the initial cut,
  gcd(Delta,rho)=12965=5*2593, whereas gcd(Delta,C_76)=65
  and C_76 modulo 2593 is 726. The prime 2593 therefore lies
  outside the proposed grouped core.
- The reduced denominator Delta/12965 exceeds one.

These exact statements refute the proposed rational extension.
They neither produce an ordinary countercycle nor refute a theorem
restricted to integer cyclic solutions. The physical word's
primitivity is checked explicitly; a repeated presentation would not
meet that hypothesis.

## The remaining whole-source gap

For arbitrary isolated-one words decomposed into P^(r_i) E^(t_i),
ordinary closure is equivalent to the full cyclic positive integer
system

    4^(t_i)*8^(r_(i+1))*z_(i+1)
      =3^(2r_i+t_i)*z_i+(4^(t_i)-3^(t_i)),
    z_i=(x_i+5)/(6*8^(r_i)).                     (Q)

The [[theory/g0_cycles/L2926_isolated_one_block_descent/_index|literal
block descent]] supplies a positive ordinary target of smaller primitive
block count for all isolated-one binary sources, including arbitrary
W_2/W_3 switching. On that subalphabet its map is
(1753x+4313)/2916; every source block becomes a one-block literal word.
This excludes the class from a globally least-block countercycle.
The target may leave the class, so it does not prove that every integer
solution of (Q) is impossible.

**[GAP]** Direct exclusion of all integer solutions of (Q) and a useful
complete language/height bound remain open. Bounded runs repair neither rational height nor
the order-sensitive cancellation in the switched numerator. A
successful repair must use the actual coupled integer kernel, or
construct a different literal ordinary target with a fixed strict
rank decrease. Consecutive ones and exponents above two also remain
outside this subclass.

[[research/g0_cycles/binary_circuit_tower/_index|The pages on the binary circuit tower report restricted cases of this exclusion for the same alphabet]],
with the blocks P^4 E and P E in the place of U and V and the
coordinate y-1. They are reports, and they leave one irregular
excursion.

The unrestricted context/height supplier is equivalent to L526
when coupled to the exact representation and consumer: it excludes
every countercycle, while L526 makes the source domain empty.
Its proposed tool is complete reset-labelled context spacing with
ordinary quotient arithmetic. No strictly weaker keystone is asserted.

The first tests of both repairs are complete: the infinite family
defeats bounded-run rational height control, and the fixed primitive
witness defeats the count-only core extension. They leave the
integer-specific switching problem open at its exact scope.

The [complete evidence](evidence/_index.md) also replays three grouped
rational controls and seven signed or multiplier-five cycles. The
positive 3x-1 cycles have the opposite logarithmic sign; multiplier
five changes the affine maps; negative 3x+1 cycles violate positivity.
None is excluded by transporting the positive-unit argument.
