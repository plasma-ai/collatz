---
name: research/spine_potential/g1_tower_kill_l527/periodic_structure/repunit_selection
desc: |
  Partial prime-power repunit construction, complete clock reduction, coefficient restrictions, exact controls, and the open growing-precision selection.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-12-24T10:51:36Z
---

# research/spine_potential/g1_tower_kill_l527/periodic_structure/repunit_selection

***

The target remains an unbounded native-depth family at every fixed valuation
floor. A sufficient construction uses a one-run seed and an equal-clock
partner; the partner's drop count may grow. Prescribing one inverse quotient
as a repunit exposes an exact arithmetic object while leaving full word
realization separate.

## Interface and current proof sketch

Put $Q=3^d>A=2^h$, $B=Q-A$, $H_0=2^e$, $H=H_0^2$, and toll
$s\in\{-1,1\}$. Set

$$s_1=(-1)^{e+1},\quad s_2=ss_1,\quad T=H_0+s_1,\quad
k=v_3(T)=1+v_3(e),\quad C=T/3^k.$$

For a half-period $u$ with $du>k$, let $Y=Q^u$, $X=A^uH$,
$M_u=3^{du-k}$, and $F_v=2vH-sH_0+s_2$. The held and open links are:

1. **Exact interface held.** Choose $v\ge1$ with $M_u\mid F_v$ and set
   $z=CF_v/M_u$. Then $Yz=s+H(2vT-s)$ has exactly binary valuation $2e$.
   Source integrality is $2vT\equiv s\pmod B$. The full prime cut allows
   $k$ not divisible by $d$ and does not change the multiplier on any edge.
2. **Exact size and clock held.** Impose the signed integer product clock
   and $z\le Z$ from L10773. They are equivalent to the endpoint $v\le V(u)$
   in
   [[theory/g1_tower/L10778_repunit_clock_selection/_index|L10778]]. At
   $d\ge\max(256,2h)$, the entire clock interval admits at most one
   coefficient $v_0$, found at its first clock. The size-admitted part of
   its constant segment is an interval; natively it is a suffix.
3. **Complexity restrictions held.**
   [[theory/g1_tower/L10779_repunit_coefficient_height/_index|L10779]]
   excludes split quadratics at $d\ge\max(256,2h)$ and gives
   $\ln(2v)>e/2^{22}$ at $d\ge\max(512,2h)$.
   [[theory/g1_tower/L10780_repunit_coefficient_complexity/_index|L10780]]
   excludes fixed prime support and bounded signed binary complexity.
   These restrictions still permit a wide coefficient interval.
4. **[GAP 1: growing-precision arithmetic selection.]** Select unbounded
   native $d$ at each fixed $h$, with a repunit exponent $e$ for which the
   forced least residue $v_0$ passes its exact upper size endpoint and bank
   congruence on at least one clock. No such rule or universal exclusion
   is held. Changing prime support and increasing signed complexity remain.
5. **[GAP 2: full partner.]** All admitted partners for fixed $e,v_0$ start
   at $n=(2v_0T-s)/B$. Follow that one deterministic odd orbit and test each
   admitted length for every letter at least $h$, total excess $2e$, and
   endpoint $(A^u z-s)/B$. The first-drop requirement
   $1+v_2(v_0)=hr$, $1\le r\le u$, is necessary but not sufficient.
6. **Conditional target consequence.** Full successes for unbounded $d$ at
   every fixed $h$ would prove
   [[theory/g1_tower/L10771_unbounded_depth_unit_toll_cycles/_index|L10771]],
   hence refute the sufficient supplier L3789 by its unit-toll consumer.
   They would also refute the pointwise-slack suppliers L8833 and L8843, by
   [[theory/g1_tower/pointwise_slack/L15005_unit_toll_cycles_against_slack_suppliers/_index|L15005]]
   (tier 0).
   They would not refute L527 or L3797 or construct one fixed-source orbit.

The sufficient subclass's relation to all possible cycles is unknown.
The decoder failure at an arithmetic endpoint does not exclude smaller
admitted lengths. An integer bank congruence and the numerator upper interval
are not substituted for numerator realizability.

## Why the full prime cut and lifted factors matter

A more restrictive factorization takes $Y_1=Q^{u_1}$,
$Y_2=Q^{u_2}$, $1\le u_1<u_2$, and prescribes $Y_1z_1=H_0+s_1$ with
both individual factors least modulo $H_0$. Exact product valuation forces
$Y_2z_2=F_v$ and $v\equiv-s_2\pmod{Y_1}$. This also forces
$e\ge3^{du_1-1}$, an artificial growth condition on this restricted method.
The full cut in L10778 removes the condition $d\mid k$. Allowing $z_2$ to
be any positive integer removes another unnecessary restriction.

Both changes are necessary to include the following exact controls:

| map | $d,h,e,u$ | $k,v,C,z_2$ | cycle banks | word |
| --- | --- | --- | --- | --- |
| negative three | $2,1,1,1$ | $1,1,1,3$ | $1,1$ | $(3,3)$ |
| natural five | $1,1,2,3$ | $1,4,1,5$ | $13,33,83,13,33,83$ | $(1,1,5,1,1,5)$ |

The first has $k=1$ not divisible by $d=2$. Both have $z_2>H_0$.
At large three-depth, however, L10778 derives $z_2<H_0$ from the actual
size filter. Relaxing that factor restriction helps finite examples but
cannot evade the large-depth estimate. The full-cut freedom in $e$ remains.

## A concrete representation of the remaining selection

For either three sign put

$$a_e=\frac{s(2^e+(-1)^e)}{2^{2e+1}}
=\frac s2\left((1/2)^e+(-1/4)^e\right).$$

Since its denominator is a power of two, its residue modulo
$M_u=3^{du-k}$ is defined. It equals
$(sH_0-s_2)(2H)^{-1}$, the forced coefficient class. Direct substitution
gives the recurrence

$$8a_{e+2}=2a_{e+1}+a_e.$$

At fixed precision $M=3^n$, the least residues $0\le r_e<M$ consequently
satisfy

$$8r_{e+2}-2r_{e+1}-r_e=c_eM,\qquad -2\le c_e\le7.$$

The bounds follow because the left side lies strictly between $-3M$ and
$8M$. All ten carry values occur in the retained exact tests, so a binary
or nonnegative carry assumption is false.

This recurrence is a representation, not a selection theorem. A credible
next attempt is to correlate its carries while precision rises with the
clock, producing actual residues below $V(u)$ and in the bank class.
Its first acceptance test is exact: a proposed carry substitution must
preserve the recurrence modulo the larger three-power, produce a positive
integer residue inside the computed interval, and satisfy the bank
congruence. Then its shared-bank orbit must pass the complete decoder.
A fixed-precision period or a count of small residues supplies none of
these growing-precision implications. No such substitution is held here.
The gap is unknown, not proved false by the finite tests.

The [[research/spine_potential/g1_tower_kill_l527/periodic_structure/coupled_selection|coupled selection analysis]]
gives the critical square coordinate, exact exponent-period precision and
two coupled-lift obstructions. L10782 shows that the whole residue image
is nonuniform and that a specific period lift preserves only logarithmic
precision. L10783 excludes direct norm powers from an admitted large-depth
input; L10784 excludes positive preservation of the whole divisible square
by the new coefficient's height. These restrictions do not exclude every
joint change of exponent and dense coefficient.

L10785 also permits odd excess and either repunit factor, including a
factor with zero prime valuation. Its arithmetic selection and full
return are separate open obligations. No transfer of the old coefficient
uniqueness or height theorem to that larger interface is assumed.

## Exact finite domains

The cycle controls use native three, negative three and positive five on
natural unit banks. Arithmetic filters and first-drop probes are checked
before full-cycle unit obligations. For five, a repunit sign exists exactly at even $e$;
when it exists the test uses the full five-adic valuation. Numerical
logarithms only propose interval endpoints, which are corrected by exact
integer inequalities. No clock inside the declared finite interval is
omitted, and the negative case $Q-1\le A$ is explicitly excluded as an
unbounded window rather than called empty.

The restrictive whole-block nearest-clock test uses $1\le d\le8$,
$h\in\{1,2\}$, $1\le u_1\le4$, both repunit signs, and
$e=r(q-1)q^{du_1-1}/(2\text{ if }s_1=1\text{ else }1)$ for odd
$1\le r\le63$. Keep $2\le e\le8192$, with $e\le128$ at $d=1$,
and $u_2>u_1$. Its 2332 repunit inputs admit 2009 nearest clocks
(797 native, 806 negative, 406 five). No exact product passes $Z$.
This is one finite test, not a complete interval enumeration.

The complete whole-block interval test instead uses $1\le d\le6$,
$h\in\{1,2\}$, $1\le u_1\le3$, both signs, odd $r\le15$, and
$2\le e\le512$. It checks all $u>2u_1$ in the signed clock interval:

| system | nonempty intervals | clocks | arithmetic admissions |
| --- | ---: | ---: | ---: |
| native three | 143 | 4739 | 0 |
| negative three | 99 | 1716 | 0 |
| natural five | 109 | 13625 | 0 |

The coefficient cap is below the first modulus in all 351 intervals.
The native off-nearest case $Q=3,h=1,u_1=1,e=2,s_1=-1,u=4,v=1$
passes its factor and bank checks but fails $Z$. The five case
$Q=5,h=1,u_1=1,e=2,u=3,v=4$ passes $Z$ and bank integrality but
has $z_2=5>H_0=4$. The latter is the control recovered by allowing lifts.
Four independently specified native/control cycles exercise the full
numerator decoder even though this restricted test admits none.

The relaxed full-cut test covers every $1\le d\le12$, $h\in\{1,2\}$,
and $1\le e\le128$, subject to $Q>A$, existence of a repunit sign,
finite clock interval and $du>k$. It allows lifted $z_2$:

| system | repunit inputs | nonempty intervals | clocks | arithmetic passes | full cycles |
| --- | ---: | ---: | ---: | ---: | ---: |
| native three | 2944 | 550 | 14096 | 0 | 0 |
| negative three | 2816 | 450 | 3395 | 1 | 1 |
| natural five | 1536 | 217 | 12779 | 1 | 1 |

All 1217 nonempty intervals meet the cap condition. The only full cycles
are the two exact controls displayed above. The shared starting-bank
implementation agrees with the separate full numerator decoder on them.
No new native cycle, unbounded family, or absence outside this domain follows.

The first-drop check tests $Q=3^d$, $1\le d\le8$, $1\le h\le4$,
$1\le e\le16$, both toll and repunit signs, and seventeen positive bank
residues in each case with $Q>A$ and $\gcd(H_0+s_1,Q-A)=1$.
There are 26962 integer-bank cases: 11332 first departures above the floor
and 15630 below it. The recurrence check uses $1\le n\le32$,
$0\le e\le128$ and both signs: 8256 modular cases and 129 rational
identities. These are exact tests of the formulas, not probabilistic
evidence for growing-precision selection.

## Standing and consequence of the failed repairs

The rational-factor repair fails by the split-branch theorem; a small
coefficient repair fails by the exponential height bound. Fixed prime
support and bounded signed complexity also fail by fixed-form Subspace
arguments. Their scope does not cover dense coefficients with changing
support. The partial prime-power cut removes the unnecessary whole-block
constraint, so merely cataloguing the preceding failures does not exhaust
this mechanism. The recurrence states a new exact selection problem but
has no proved constructive carry rule.

The held claims are author-recorded tier 0. Their published-premise
specializations and every exceptional case are on the claim proof pages;
finite probes and integer anchors run with the
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/_index|shared
evidence]]. No independent review is asserted. The all-$h$ native target,
arithmetic selection and full decoder remain open, with no universal
obstruction to changing parameters established.
