---
name: theory/g0_cycles/L2979_three_component_profile_exclusion/_proof
desc: "A gap-free depth-one profile with at most three interval components is excluded under the explicit minimum bound, with a complete finite remainder."
tags: []
sources: []
created: 2026-10-28T15:00:00Z
updated: 2026-10-28T15:00:00Z
---

# theory/g0_cycles/L2979_three_component_profile_exclusion/_proof

***

The global minimum bound is an explicit hypothesis. Its use can be
supplied by
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921's qualified minimum consequence]]
only with that result's author standing and source qualifications.
No imported unrefereed bound is silently treated as an established
premise of this conditional theorem.

## Validity and actual shortcut coding

Put s=A-K and n_r=1_I(r). An odd exponent at residue r is

    e(r)=1+[r>=K-s]+n_r-n_((r+s) mod K).

Thus positivity is equivalent to
r in I and r>=s implying r-s in I. Restricting all of I to [1,s-1]
is sufficient but is not necessary when it has several components:
A=8,K=5,I={1,4} gives the positive word (1,1,1,3,2).

The shortcut circle has the exact odd-position set

    J=([0,K-1] minus I) union ((I+K) mod A),
    b_i=1_J(-Ki mod A).

Indeed the balanced odd row at floor(At/K) maps to residue At mod K;
a defect shifts that row left by one and its residue by K. Positivity
prevents collisions, and coprimality retains every shortcut phase.
If I has beta interval components, the indicator of J has at most
4beta+2 circular boundaries. Hence the number of length-L factors
is at most (4beta+2)L, with no additional roof or index factor.

## Closed maximum bound and infinite range

Gap-free totals with K>=17 satisfy exp(Lambda)<=2^27/3^17<21/20.
In the odd-row closed pin put
f_t=2^(-r_t/K-n_(r_t)), so 1/4<f_t<=1. Then

    x_t=exp(-P(t))*(m+(1/3)sum_(u<t)exp(P(u))),
    sum_(u<K)exp(P(u))=3m(exp(Lambda)-1),
    P(t)=t Lambda/K+log f_t.

Every odd label is below 4m exp(Lambda)<21m/5. All intermediate
shortcut labels are at most (3 max_odd+1)/2, and for ordinary m>=1
this is less than 7m. If m<H and 2^L>7H, then A>(4beta+2)L
forces two distinct ordinary labels congruent modulo 2^L and closer
than 2^L, a contradiction. This proves nonvanishing by primitivity
rather than omitting a determinant index.

For beta<=3 and H=(2^18433/3)K^(17/3), take
L=18435+6 ceil(log_2 K). If 2^r<=K<2^(r+1), r>=18, then

    14L<=14(18441+6r)<3*2^(r-1)<=3K/2<A.

At r=18 the strict comparison is 259686<393216. Afterwards the
right side doubles and the left rises by 84. This excludes K>=262144.

## Complete finite remainder

Gap-free totals force A=ceil(K log_2 3), and 2^A/3^K is a strict
record low among positive values at smaller odd totals. Otherwise
the smaller positive logarithm violates gap-freeness. Equality at a
smaller K would contradict coprimality. Exact powers scan all
1<=K<262144; there are 37 records, ending at (301994,190537).

For each record K>=17 use
[[theory/g0_cycles/L2976_closed_product_depth_mass_height/_index|the product-closure bound]]
H0=K2^A/(3D) and the least integer L with 2^L>7H0. Thirty records
satisfy A>14L. Apart from (2,1), the remaining totals are exactly
(5,3),(8,5),(27,17),(46,29),(65,41),(149,94).

In the field theta^K=2 put F=sum_t theta^(K B_t-At),
G=F/(theta^A-3). The actual phase identity and ordinary dyadic
integrality are supplied by
[[theory/g0_cycles/L2968_full_phase_algebra_cofactors/_index|L2968's full field construction]].
A telescoping boundary sum gives, with C=2(theta-1)/theta,

    CF=1-sum_(r in I)(theta^-r-theta^(-r-1)).

Choose gamma modulo D by Bezout so gamma^K=2, gamma^A=3.
Theta and C are units modulo the defect: a common divisor of
gamma-1 and D would divide both 2-1 and 3-1. Multiplying CF by
theta^(max I+1) gives

    P=1-theta^e1+theta^e2-...-theta^e(2beta-1)+theta^e(2beta),
    1<=e1<...<e(2beta)<=K.

An ordinary source forces P(gamma)=0 modulo D. The endpoint K,
and thus theta^K=2, is retained. Split the ordered 2beta exponents
into beta-tuples and define T(a)=sum_j(-1)^j gamma^a_j. Every zero
is exactly a pair satisfying

    T(left)=1-(-1)^beta T(right), max(left)<min(right).

The evidence enumerates every beta-tuple, retains all tuples for
each residue, and tests every matching pair. It reconstructs I
from the boundaries and checks the stated positivity condition.
There is no positive-word zero for any of the six totals and
beta=1,2,3. For K=94,beta=3 this covers all 814216767 ordered
six-exponent choices using two lists of 134044 triples. Nonpositive
zero words at the small totals are retained and rejected by their
actual exponents; no positive case is silently omitted.

If beta=0 then CF=1. Ordinariness would force D=1. For A>=3,
2^A-3^K=1 is impossible modulo eight for either parity of K.
The sole positive balanced ordinary case is (A,K)=(2,1), outside
the theorem. This finishes the finite remainder without a height
premise. It is a complete finite reduction after the analytic
infinite-range argument, not an inference from a sampled census.

Literal q-clearing replaces H by qH and the degree-one repeated
difference by q times itself. The evidence checks these offset
controls and all wrap positions, including I={1,25} at 65/41.
