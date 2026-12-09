---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/pade_images/orbit_scope
desc: |
  A positive integer ramp bank would give an H1 divergent orbit;
  an elementary plateau inequality excludes only sufficiently long plateaus.
tags: []
sources: []
created: 2026-10-27T02:30:00Z
updated: 2026-12-09T06:46:49Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/pade_images/orbit_scope

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/pade_images/_index|..]]

***

## Why the ramp is a necessary test

Use the positive 3x+1 shortcut map, q=3/2, unit gaps and depths
d_j=d+ceil(j/h). The compatible bank is

    rho_(h,d)=-3^(-d) H_h(2q^(-d)).

If this bank were a positive ordinary integer, the full tail
congruences would make every successive reset bank an odd ordinary
integer. Each recurrence has positive numerator. Thus the tape is
realized by one positive orbit, with its complete fixed prefix; separate
finite realizers are not used. This is the bank construction of the
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/_index|normalized-tail reduction]].

Let tau_j be odd-run starts, and B_t=3a_t-2t with
a_t=v2(x_t+1). Along starts, with Delta d=d_(j+1)-d_j in {0,1},

    tau_(j+1)-tau_j=d_j+1,
    B_(tau_(j+1))-B_(tau_j)=3 Delta d-2(d_j+1)<0.

Within an odd run, a drops by one per step and B drops by five.
Consequently every run start is present-dominated. To check H1 one
must also bound all other pd times. A pd offset r in this odd run
must dominate the following start, hence

    5r <= 2(d_j+1)-3 Delta d,
    a_(tau_j+r)=d_j-r >= 3d_j/5-2/5.

The intervening even exit is not pd, because the following odd start
has larger B. All late pd depths therefore tend to infinity. This
conclusion uses all pd times, not merely a selected subsequence.

At run starts put U=x+1. The recurrence is
U_next=(q^d_j U+1)/2. Its multiplier is at least 9/8 once d_j>=2,
so the start values diverge. Within each odd run values grow; the
even exit is twice the following start. The entire orbit diverges.
Thus L527 implies that no such bank is a positive integer. The same
proof works for any nondecreasing depth tape with increments zero or
one and depths tending to infinity, including a suitably initialized
square-root-depth tape. No converse to L527 or independently confirmed
strict weakening is asserted.

## A whole-prefix one-plateau bound

Let ell consecutive transitions have unchanged depth D and unit gap,
and let u be their initial positive integer bank. The recurrence and
fixed point are

    m_next=(3^D m+1)/2^(D+1),
    m*=1/(2^(D+1)-3^D).

Iteration gives m_ell-m*=(3^D/2^(D+1))^ell(u-m*). Since
m_ell and m* are dyadic integers, v2(u-m*)>=ell(D+1). For
D>=3 the fixed point is negative, so u!=m*. Multiplying by its
odd denominator and taking ordinary size yields

    2^(ell(D+1)) <= (3^D-2^(D+1))u+1 <= 3^D u+1.

Count transitions rather than states: m_D consecutive entries of
depth D supply m_D-1 internal unchanged-depth transitions, unless
the final edge is separately specified unchanged.

To retain the full prefix, start at a fixed depth at least two and
write S_j for the sum of the preceding j depths. For
U_(j+1)=a_j U_j+1/2, a_j=q^d_j/2>=9/8, divide by the product
of the multipliers. The additive corrections sum to at most
(1/2)sum_(t>=1)(8/9)^t=4. Therefore

    U_j <= (U_0+4) q^S_j 2^(-j).

At the plateau start U_j=2^D u. Writing L=log2(3) gives

    log2 u <= (L-1)S_j-j-D+log2(U_0+4),
    ell(D+1) <= (L-1)S_j-j+(L-1)D+log2(U_0+4)+1.

For geometric plateau lengths m_D asymptotic to a positive constant
times b^D, S_j/(m_D D) tends to 1/(b-1). The displayed inequality
is impossible for b>L. Constant or polynomially growing lengths do
not violate this test. They remain among the residual slow schedules;
this argument is not a growing-term S-unit theorem.

The necessary condition u!=m* preserves the sign control. For the
3x-1 map at D=2 and unit gap, m*=1 is a positive cyclic bank and
the numerator witnessing nonzero distance is zero. The plateau bound
does not exclude it. No cycle is removed by dropping multiplicity or
the fixed-point root.
