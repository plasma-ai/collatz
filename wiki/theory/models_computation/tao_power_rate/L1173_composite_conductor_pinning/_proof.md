---
name: theory/models_computation/tao_power_rate/L1173_composite_conductor_pinning/_proof
title: Composite pinning and a bounded-gap successor estimate
desc: Full top rises fix a two-adic unit coefficient; first-passage atom bounds convert a bounded successor-conductor count into a polynomial crossing bound.
tags: []
sources: []
created: '2026-10-24T21:00:00Z'
updated: '2026-10-24T21:00:00Z'
---

# Composite pinning and a bounded-gap successor estimate

***

All statements are author-recorded. Write center_q for the representative
in [-(q-1)/2,(q-1)/2] when q is odd. Integer cores are nonzero.

## Full top rises are necessary

Use the actual entry conventions of
[[theory/models_computation/tao_power_rate/L1154_entry_budget_recurrence/_index|L1154's column-consuming recurrence]].
If e_i is an entry height, l_i its top, d_i=l_i-e_i its remaining depth,
N_i its conductor, and R_i its odd core, then

    R_i=h_i3^(N_(i+1))+2^(t_i)R_(i+1),
    t_i=l_(i+1)-l_i=g_i+d_(i+1),
    g_i=e_(i+1)-l_i>0.                                 (1)

Each h_i is odd and nonzero, and

    |h_i|<=epsilon[3^(N_i-N_(i+1))2^(-d_i)+2^(g_i)].

The white gap cannot be omitted from the exponent. For example, the
retained actual two-entry witness at n=40 and primitive frequency
11915311106062542881 has entries (1,3),(13,50), tops 43,63,
depths 40,13, cores -55105,41 and second conductor 16. Thus g_1=7 and

    -55105=-3^16+2^20*41.

But -55105-2^13*41=-390977 is not divisible by 3^16=43046721.
The exact word and its geometric replay are retained by the
[[research/models_computation/tao_power_rate/evidence/reached_energy/_index|actual staircase evidence]].
This example checks the distinction between the two exponents; the
correct recurrence (1) is not refuted.

## Fixed complete descriptions pin the conductor

Fix R_0 odd, positive t_1,...,t_k, offsets C_0=0,...,C_(k-1),
and integers h_i with h_1 odd. Let T_i=sum_(r<=i)t_r, T_0=0,
T=T_k>=3. Iterating the stated relations gives

    R_0=3^N m+2^T R_k,
    m=sum_(i=1)^k h_i2^(T_(i-1))3^(-C_(i-1)).          (2)

Although m may have an odd denominator, it is a two-adic unit: its
first summand is odd and every later summand is even. For two
admissible N,N', subtraction modulo 2^T gives

    v_2(3^(N-N')-1)>=T.

For any nonzero integer a,

    v_2(3^a-1)=1                 if a is odd,
                2+v_2(a)         if a is even.

For negative a, divide by the odd power 3^(-a). The identity for
positive a follows by extracting its odd part and repeatedly factoring
a difference of squares. Therefore N-N' is divisible by 2^(T-2).
This proves the residue-class assertion, including the one-point
consequence for intervals shorter than that modulus.

Fixing depths without the gaps does not fix m. The following algebraic
example has the same R_0=47513, h=(1,7), conductor offset two and
depths (2,2), but different gaps:

    N=8, gaps=(1,2):
      47513=3^8+2^3*5119,
       5119=7*3^6+2^4*1;

    N=10, gaps=(2,1):
      47513=3^10+2^4*(-721),
       -721=7*3^8+2^3*(-5831).

Every core is odd, yet 10-8 is not a multiple of 2^((2+2)-2)=4.
This is an algebraic counterexample to depth-only pinning; it is
not claimed to satisfy the black-entry size inequalities.

## A bounded-gap deep successor has few possible conductors

Fix n>=1, g_0>=1 integral, 0<epsilon<1/2 and an odd R prime to three.
Put

    t_n=ceil(log_2 n)+2,    H_0=epsilon(1+2^g_0).

For an admissible conductor and gap, write
r=center_(3^N)(R2^(-g))=2^dR', d>=t_n. Then

    R-2^(g+d)R'=h3^N,
    h odd and nonzero,    |h|<=H_0.                    (3)

The last inequality uses both |R|<=epsilon3^N and
|r|<=epsilon3^N. The first size hypothesis is essential.

For fixed h, reduce (3) modulo 2^(t_n+1), using g>=1.
Any two possible N then have difference divisible by
2^(t_n-1)>n. Thus each h allows at most one conductor in [1,n],
even when g and d vary. There are at most H_0+1 nonzero odd integers
of absolute value at most H_0. If H_0<1 there are none.
This proves the conductor count without counting the same conductor
again for each possible gap.

## First marked passage above a top

Here is an elementary proof of the passage estimates needed below.
Let b_i be independent with P(b_i=b)=(b-1)2^(-b), b>=2, and
S_j=sum_(i<=j)b_i. A column is marked when b_i=3, an event of
probability 1/4. Set

    tau=min{j:S_j>s},
    J=min{j:S_j>s and b_j=3}.

There are absolute C,c>0 such that

    sup_j P(J=j)<=C/sqrt(1+s),
    P(J>3s/10)<=C exp(-cs).                            (4)

For the atom estimate first consider tau. The characteristic function
of b has modulus (5-4cos t)^(-1), so Fourier inversion and a quadratic
bound near zero give

    sup_v P(S_j=v)<=C/sqrt(1+j).

For j>=s/8, conditioning on b_j therefore bounds
P(S_(j-1)<=s<S_j) by C E[b_j]/sqrt(1+s).
For j<s/8 the same event is contained in S_j>s, whose probability
is exponentially small in s by the geometric moment generating function.
Small s are absorbed into C.

If b_tau=3 then J=tau; otherwise J=tau+G, where G is the independent
geometric wait with success probability 1/4 after the stopping time tau.
Thus sup P(J=j)<=2 sup P(tau=j), proving the first bound in (4).

For the second bound, P(tau>11s/40) is exponentially small:
S_floor(11s/40) has mean approximately 11s/10, and its lower deviation
to s has a fixed Chernoff margin. On the complementary event,
J>3s/10 requires an additional geometric wait longer than s/40,
up to bounded rounding errors. Its tail is exponentially small too.
This proves (4) using the original independent increments.

## Applying the count after an actual long crossing

Condition on an actual starting black marked entry, its conductor N_0,
remaining depth s, and odd core R. Its future pair increments are still
independent with the preceding law, and

    |R|2^s<=epsilon3^N_0.

The displacement J in (4) is the first marked point above the old top.
If the next stopped black entry has gap at most g_0 above that top,
it is at most g_0/2 additional columns after J, since every pair
raises height by at least two. On J<=3s/10, its conductor N satisfies

    N_0-N<=3s/5+g_0,
    |R|/(epsilon3^N)<=3^(3s/5+g_0)2^(-s).             (5)

Since 3^3<2^5, the last expression is at most one for all
s above a constant times g_0. Formula (3) then applies to every
possible successor with depth at least t_n.

At most H_0+1 successor conductors are possible. Each fixes the
successor column and allows at most floor(g_0/2)+1 values for J.
Use the marginal atom bound in (4), without assuming independence
of the landing color or any later event. Adding the exponential
exception J>3s/10 proves

    P(next stopped black entry has d>=t_n and gap<=g_0)
      <= C_(epsilon,g_0)/sqrt(1+s)+C exp(-cs).          (6)

Enlarge the constant for bounded s. If the remaining horizontal
horizon excludes a successor, the event only becomes smaller.

## Limits and controls

The pinning lemma fixes the complete coefficient m in (2). It does
not count all h and gaps in a growing chain. The successor estimate
(6) is only polynomial in the previous depth; multiplying such
costs need not give an exponential cost in the full conductor.
Neither assertion proves the open sparse budget or joint mixing.

Negating every core and h preserves all counts. The integer pinning
argument also works at other odd bases, with the appropriate order
modulo powers of two, and supplies no rate for base five. In the
actual application it retains one primitive integer frequency and
ordinary integer cores. No single positive-integer orbit is constrained.
