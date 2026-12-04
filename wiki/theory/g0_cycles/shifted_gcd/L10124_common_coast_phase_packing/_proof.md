---
name: theory/g0_cycles/shifted_gcd/L10124_common_coast_phase_packing/_proof
title: "Two-sided determination and phase packing"
desc: "Exact context classes, ordinary phase counts, finite representatives and qualified period and complexity consequences."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Two-sided determination and phase packing

***

## Conventions and integrality

Set

    K=1551848006402113504948370330097145984603738386486617026684794267558205,
    a=3^266, b=2^422, alpha=a/b, beta=3a/(2b),
    s_i=422+w_i, w_i in {0,1}, r_i=s_i-156,
    Z_(i+1)=3^r_i Z_i/2^s_i+K.

Use the least period m of the cyclic word and let n count its ones.
Its complete affine composition is

    Z_m=(P0*Z_0+K*S)/Q0,
    P0=3^(266m+n), Q0=2^(422m+n), D=Q0-P0>0.

Thus Z_0=K*S/D. The denominator D is prime to six. As in the
[[theory/g0_cycles/shifted_gcd/L10120_common_coast_normal_form/_index|cyclic normal form]],
the unique term of least two-adic valuation in the cyclic intercept
forces v2(Z_i)=s_i. One integral phase forces all rotated phases integral:
the next affine value belongs to Z[1/2], while its closed expression has
odd denominator dividing D, so it belongs to Z. The same argument repeats.

Equal phase values have equal valuations and identical deterministic
futures; in a primitive word the values are therefore distinct. All
claims below about integer counts use this least-period convention.

## Two-sided residue classes

At each phase Z_i=K mod3^266. For a chronological radius-j window
(s_(i-j),...,s_i,...,s_(i+j)), passing the j preceding rows forward
fixes Z_i modulo

    M3=3^(266+sum_(h=1)^j r_(i-h)).

Start with residue K mod3^266 at the earliest phase. Each forward row
multiplies the modulus by its power of three; its denominator is a
unit modulo that modulus. This gives the stated residue recursively.

The exact valuations of the next j+1 inputs fix Z_i modulo

    M2=2^(1+sum_(h=0)^j s_(i+h)).

Start at the final input with 2^s mod2^(s+1), then invert each preceding
row as Z=2^s*(Z_next-K)/3^r in the dyadic residue ring. The extra bit
is essential for exact valuation. The Chinese remainder theorem gives
one least representative rho_w in [0,M_w), where

    M_w=M2*M3 >= Qmin(j)=2^(422(j+1)+1)*3^(266(j+1))
                          >2^((4218/5)(j+1)+1).

The last inequality is the exact integer comparison 3^1330>2^2108.
This residue construction also holds for rational cyclic values, whose
denominators are units modulo six; it does not assert their integrality.

## Phase packing and finite representatives

Two ordinary phases with the same window are congruent modulo M_w.
At most one of their distinct nonnegative values lies below Qmin(j).
If p_w(L) counts distinct cyclic factors of length L, then

    N(h):=#{i:Z_i<2^h} <= p_w(2j+1) <= 2^(2j+1)
    whenever 2^h<=Qmin(j).

For common reduced denominator q, the numerators instead lie in the
class q*rho_w mod M_w. Values in [0,M_w) have numerators in
[0,q*M_w), which contains at most q members of that class. This gives
q*p_w(2j+1). Replacing this q by one is invalid.

The executable check reconstructs both prescribed past and future rows
for every window at j=0,1,2,3. Each least representative has exactly
j+1 consecutive permitted inputs, then its next valuation leaves
{422,423}. The complete finite coverage is

    j                       0     1     2     3
    number of windows       2     8    32   128
    floor(log2 Qmin(j))    844  1688  2531  3375
    least rho bit length  845  1686  2526  3370.

If a phase of an ordinary cycle were below Qmin(3), it would equal its
least representative and leave the slice, a contradiction. Thus every
such cycle has minimum at least Qmin(3)>2^3375. This finite deduction
is unconditional; no statement for all radii is inferred from the check.

## Exact log-walk bounds

Write y_min=log2 Z_min and R=log2(Z_max/Z_min). The ordinary floor
Z_i>=2^s_i and exact comparisons a+K<b and 3a>2b make A-steps
decrease and B-steps increase. The comparisons

    3^1330>2^2108,
    (3a+K)^200<(2b)^200*2^37

give a downward step magnitude less than 2/5 and an upward magnitude
less than 37/200. Total upward and downward variations are equal in
a cycle. If their step counts are m_B and m_A, each variation is at
most min((2/5)m_A,(37/200)m_B). Consequently

    R <= gamma*m, gamma=74/585.

For 0<W<=R, traverse the two arcs from a minimum toward a first phase
at height at least y_min+W. Each upward crossing requires at least
floor(W/(37/200)) steps; traversing the other arc backwards requires
at least floor(W/(2/5)). Removing the shared minimum and allowing for
strict endpoints gives the safe bound

    N(y_min+W) >= floor(W/(2/5))+floor(W/(37/200))-1
                 >= W/gamma-3.

## The explicitly qualified analytic input

The remaining conclusions consume the
[[theory/g1_tower/L328_rhin87_effective_measure/_index|published logarithm estimate in L328]],
with the same qualification as L10122. That source theorem is not
re-derived here. Its specialization, with T=266m+n, is

    Lambda=(422m+n)ln2-T ln3 >1/(521*T^14).

Taking logarithms of the product of the cyclic equations also gives

    Lambda=sum_i log(1+K/(lambda_i Z_i))
           <=m*K/(alpha Z_min).

Since T<=267m and the exact check gives K*521*267^14/alpha<2^353,

    y_min<353+15 log2 m.                            (1)

The unconditional radius-zero representative exclusion gives y_min>844,
so (1) first forces m>2^32. Apply the general packing theorem at j=6,
without any enumeration at that radius. Qmin(6)>2^5906, and N(5906)<=8192.
If y_min>=5906, (1) is already stronger than the claimed period bound.
Otherwise the maximum must reach height 5906, since counting the whole
cycle below it would contradict m>2^32. The preceding walk bound yields

    y_min>=5906-(74/585)(8192+3)>353+15*301.

Hence m>2^301, with the stated published-input qualification.

Suppose p_w(L)<=cL for every L. Take j=floor(log2(Z_max)/(4218/5));
then Qmin(j)>Z_max and 2j+1<=log2(Z_max)/(2109/5)+1. Packing the
whole cycle gives

    y_min>=((2109/5)/c-74/585)m-2109/5.

For c=3334 the linear coefficient is 37/1950390>0. The checker
verifies at m=2^32 that its linear term exceeds 353+15*33+2109/5.
On each successive interval [2^k,2^(k+1)), the linear lower term
doubles while the logarithmic upper term increases by only 15.
Thus the inequality contradicts (1) for every m>2^32.

No ordinary cycle can therefore satisfy p_w(L)<=3334L for all L.
If r counts pairs of constant A and B runs, then at most 2r(L-1)
starting positions cross a boundary, and there are at most two constant
factors. Thus p_w(L)<=2rL and r<=1667 is excluded. Both letters occur
in any positive ordinary cycle, since the constant-letter cases cannot
close with the ordinary floors.

Finally m<=2^(log2(Z_max)/(2109/5)+1) and (1) imply

    R>=(2034/5)log2 m-3874/5.

These are necessary conditions and a stated complexity-class exclusion.
They do not say that p_w(L)>3334L at every L, or that unbounded
high-complexity switching is excluded.

## Controls, physical boundary and standing

Closed rational controls 00011,0^21 11,0011011,0^7 1^4 satisfy all
four checked context radii. All their phases lie below Qmin(0), so the
q=1 version of packing fails; their actual common denominators restore
the correct bound. The generic residue-count implication is also checked
on the unit cycle, q5/q13/q47 cycles, offset-five/59 clearings, the
3x-1 cycle (5,7), and the 5x+1 cycle (13,33,83). The path
169,32,48,72,108,162,243 is checked as nonclosed with its next
forbidden exponent; cyclic packing is not applied to it.

In the physical normal form Z=2^17*(3^82*u+N), complete ordinary
closure restores every bridge, coast and source row and u=2 mod243.
The resulting literal denominator would be five or one and G=14.
That restoration supplies the implication to the shifted-gcd problem;
it does not add an independent congruence to the closing divisor.

All proofs and finite checks are author-recorded, tier 0. Ordinary
integrality is used in the single-member residue packing; positivity
and the actual constants are used in the walk estimates. Only the
identified analytic conclusions consume the published Rhin input.
