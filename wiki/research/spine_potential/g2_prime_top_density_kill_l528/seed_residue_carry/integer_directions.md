---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/integer_directions
title: Integer-sensitive directions and paid two-circuit lifts
desc: An integer-root criterion admits mixed signs, and an exact unanchored inverse pays every supplied congruence direction; the actual divergent-H2 direction estimate remains open.
tags: []
sources: []
created: 2026-10-27T22:20:00Z
updated: 2026-12-09T06:46:49Z
---

# Integer-sensitive directions and paid two-circuit lifts

***

The target is [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]].
All results here are author-recorded. The argument still has an open
whole-target implication; it supplies neither a proof of L528 nor an
independently confirmed weaker keystone.

## Sketch and the exact open link

1. Assume one positive ordinary integer n has a divergent shortcut
   3x+1 orbit with cofinal bounded-depth present-dominated times (H2).
   Its least compatible residues eventually equal that same n.
   [[theory/g2_divergence/L4706_drop_charged_occupancy/_index|Distinct-state occupancy]]
   gives summable reciprocals, S_infinity<infinity and P_t=3^o_t/2^t
   tending to infinity, with x_t=P_t(n+S_t).
2. Admit primitive affine forms (A,B) with A>0 and either B>=0 or
   A>1. These have no positive integer root by
   [[theory/g2_divergence/L4711_integer_congruence_envelope/_index|L4711]].
   Mixed signs therefore need not be discarded.
3. **Open direction supplier.** Use actual ternary divergence and H2
   to supply such forms at cofinal eligible precisions M_i=s_i-1 with
   Q_i=2^M_i/(|A_i|+|B_i|) tending to infinity. Here an eligible s has
   tape bits 110 at s-2,s-1,s. If a coefficient budget is used, it
   must also be proved, not imposed as a free extra premise.
4. [[theory/g2_divergence/L4712_two_circuit_lifting/_index|L4712]] realizes
   every supplied form using two eligible endpoints and four original
   orbit columns, with exact content and literal price. For successive
   endpoints t<s the normalized price is at most
   160(n+1)^2(|A|+|B|)2^(-t/25).
5. The form evaluates to a nonzero integer at the same n, divisible
   by 2^M. Thus Q<=n, contradicting step 3.

Steps 1,2,4,5 are proved at their recorded standing. Step 3 is open.
The exact inverse removes a separate preimage-existence and price gap
for this construction. It cannot supply a small input direction. A form
known at another precision cannot be moved to an eligible endpoint
without accounting for any lost bits.

The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/changing_supports|anchored construction]]
remains a separate, more constrained version: it fixes the first
coefficient to one and uses bundled shallow-return supports. The four-column
inverse relaxes that coefficient and can use other columns on the same
original orbit. Comparisons below distinguish these cases explicitly.

## Why integer-sensitive forms change the arithmetic question

For a 2-adic source xi let Qplus_M maximize 2^M/(A+B) over A>=1,B>=0
with A*xi+B=0 modulo 2^M. L4711 proves that Qplus_M tends to infinity
exactly when xi is not positive rational. If one excludes only positive
integer roots instead, the envelope tends to infinity exactly when xi
is not a positive ordinary integer. For reduced positive xi=c/b with
odd b>1, the fixed form (b,-c) is allowed and has quality 2^M/(b+c).
For 1/5,7/5,1/7,13/11 at M=10 the tested qualities are respectively
512/3,256/3,128,128/3, all above their positive-cone rational caps.

Squaring (bX-c) also gives a positive polynomial on positive integers
when c/b is nonintegral, but the linear form already suffices. The
integer-source square bound Q<=n^2 remains valid. No degree increase
supplies an actual divergent-H2 certificate by itself.

A positive-cone bound does not force every proof on ordinary integer
orbits to settle all rational orbits. Extending its dynamical premises
to rational sources would require a separate argument. Likewise an
unrestricted envelope is an upper bound for a constrained bank, not
an attainment or price theorem for that bank.

There is a useful sufficient content test. If a raw image satisfies
a_0*n+b_0=2^L E at an integer reference n, with E nonzero and having
a power-of-two denominator, and v3(a_0)>v3(E), then

$$v_3(b_0)=v_3(g)=v_3(E),\qquad
 3\mid a_0/g,\qquad g=\gcd(a_0,b_0).$$

Indeed the two terms 2^L E and a_0*n have different ternary valuations.
Their difference b_0 has the smaller one. Thus an oriented primitive
leading coefficient retains a factor of three and cannot be one.
This proves integer nonvanishing without a positive constant term.
The algebra also holds for the control maps; it is no dynamical supplier.

The retained mixed-sign frontier has 408 distinct witnesses on thirty
banks. They are the deduplicated union of 568 proposed and earlier
witness records. Replaying all coefficients verifies full content,
guaranteed tape precision, rational formal selected values, original
source and literal price. The earlier positive witnesses persist at
no greater price. There are 371 instances of the displayed content
test. These are finite candidates, not optimal-price or cofinal claims.
For source 27 a retained mixed-sign form is (1215,-37), M=15,
Q=8192/313 and normalized price 359/128. Its selected value is 9 and
its primitive leading coefficient retains 3^5.

## Cheap local correction and the repair that survives it

At an eligible endpoint t, the circuit (3,-2) has primitive image
W_t=(p_t,b_t), where p_t=3^o_t and b_t=beta_t+2^(t-1).
Its normalized price is 16*2^(-t), but its quality is at most
1/(2P_t). On a divergent actual positive orbit the quality tends
to zero. Cheap correction alone therefore supplies no quality bound.

Adding this circuit to an anchored kernel preserves its first
coefficient. At an actual positive ternary endpoint its selected
value D_t=2x_t+1 is a ternary unit. It can cheaply make a selected
value a ternary unit, but retaining the entire prefix power p_t in
the primitive leading coefficient can be too expensive in height.

For two endpoints t<s, if the selected value is a ternary unit and
the leading coordinate is nonzero, the primitive leading coordinate
has absolute value at least p_t, giving Q<=2^(s-1)/p_t. The nonzero
condition holds for the admissible forms A>0 under consideration;
a pure constant image is not covered by this leading-coordinate bound.
If these are consecutive odd-run endpoints and both
runs have length at least two, write s-t=e+d and y=x_t/2^e for the
next positive odd start. Integrality gives 2^d<=y+1, so
2^(s-t)<=2x_t. This subcase has

$$Q\le x_t/P_t=n+S_t\le n+S_\infty.$$

This is a restriction on that pair and that selected content, not on
all H2 supports. The repair allows growing ternary content in the
selected value while retaining only part of p_t in the primitive image.
L4712 makes this repair explicit: with m=s-t and the positive odd
forcing numerator C,

$$W_s=3^{o_s-o_t}W_t+(0,2^{t-1}C),\qquad
 r2^mW_t+qW_s=p_t C(A,B).$$

The exact inverse and the reduction by d=gcd(r,q) account for every
odd and binary factor. They replace an unpriced solvability assertion
by literal integer coefficients. The remaining issue is the direction
of (A,B) after full content removal.

## Finite comparisons with unchanged original supports

The evidence selects the best retained quality in each listed case,
keeps its primitive form and original columns, and embeds the new
four coefficients to the same right endpoint L. The normalization
H/2^S uses the same original first column T on both sides. Only the
first-coefficient constraint is relaxed in this table.
Here M is the guaranteed bound read from that raw image and its full
content. A smaller new bound does not erase a stronger congruence
already known separately for the same primitive input form.

| Source or formal fixture | Old M | New M | log2 old H/2^S | log2 new H/2^S |
| --- | ---: | ---: | ---: | ---: |
| 27 | 15 | 12 | 1.487840 | 2.044394 |
| L4901, k=1 | 210 | 210 | 25.786046 | -84.991387 |
| L4901, k=2 | 283 | 283 | 39.261597 | -108.630835 |
| L4902 | 380 | 328 | 76.709709 | -160.731443 |

For 27 the price rises from 5744 to 8448 and three guaranteed bits
are lost. Its first coefficient is 3. The formal examples have first
coefficient zero. On the first L4901 fixture the literal price falls
to 167148411846808368701937216916431216 at unchanged precision;
the small normalized figure does not mean small integer coefficients.

The L4902 row loses 52 bits, so its quality is divided by 2^52.
Allowing extra full-tape columns 348,349,379,380 retains M=380 and
the original quality, at log2 normalized price -200.932670 measured
with the original T=42. This latter comparison changes the support
as well as the first coefficient. It is not a result for the old bank.

There are 273 exact two-circuit tests, including all three formal
fixtures, signed cycles, their positive 3x-1 mirrors and finite quinary
controls. Seventeen actual positive ternary tests check the exponential
price bound. The complete sources 1,3,21845,2^30 and rational 1/5
have fewer than two eligible endpoints, so this construction is
unavailable on them. Positive rational 1/7 has a nonvacuous test:
at M=298, (7,-1) has Q=2^295 and normalized price 17/2^295.
It is allowed on integers but vanishes at its rational source.

For 5x+1, source 1993 gives successive eligible values
x_2=12458,x_11=9505208 with x_11^5>x_2^8. This refutes the ternary
height bound in the quinary setting. The exact lifting algebra remains
valid there and makes no divergence claim. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/_index|evidence entry point]]
rebuilds all equations and prices without replaying a search.

## Rational phase and failed descent inputs

For xi=c/k>0 with odd k, let y_L be the integer T_(3,k) orbit of c,
and let r_L,C_L be the least seed residue and endpoint carry of its
binary tape. Once 2^L>c, put m_L=(k*r_L-c)/2^L. Exact identities are

$$0\le m_L<k,\qquad kC_L=y_L+3^{o_L}m_L,\qquad
 \epsilon_L=m_L\bmod2,\qquad
 m_{L+1}=(m_L+k\epsilon_L)/2.$$

The orbit term cancels identically when the carry is reduced modulo
two, because its parity is the next tape bit. Also
m_L=-c*2^(-L) modulo k. The seed output therefore has eventual
period dividing ord_k(2), independently of the size of y_L. A finite
phase state alone cannot bound the orbit part of the carry. Bounded
rational cycles can have exponentially large C_L.

Exact 10,000-step tests retain the original sources
1,3,27,21845,2^30 and 1/5,7/5,1/7,13/7. The latter controls have
detected complete cycles, permitting exact infinite-tail pd tests.
Formal fixture statistics inspect 200 additional bits and are only
finite-window counts; they prove no unknown infinite realization.
For negative ordinary n the eventual identities are
r_L=n+2^L and C_L=x_L+3^o_L, preserving the signed cycles.

A positive approximant b*xi=c modulo 2^M copies an ordinary T_(3,b)
history only when b is odd. At xi=17,M=5 the smallest pair (2,2)
has even b: the formal odd branch gives 4, while the actual even
branch at 2 gives 1. Dividing gcd(b,c) first loses its binary
valuation in precision; if positive precision remains, the reduced
denominator is odd. This does not invalidate the envelope proof.

For fixed odd k, a least positive numerator in a hypothetical
divergent-H2 class is odd. If c>k, smaller forward and odd inverse
sources also exclude c=k modulo 4 and 2c=k modulo 3. Thus the
possible residues modulo 12 are {3,7} for k=1, {3,11} for k=5
and {1,9} for k=7. The restriction c>k matters. These conditions
do not produce a decreasing successor at the allowed residues.
The rational height max(c,k) also need not decrease under a halving:
2/5 and 1/5 both have height 5. Ordering by (max(c,k),c) repairs
that particular comparison, but supplies no global descent.

The nonnegative dual tail P_t(S_infinity-S_t) is not divergence:
on the -5 cycle, n+S_infinity=0 while the tail is positive and
bounded. Formal forcing or periodic seed output must not be substituted
for actual real divergence of the retained positive integer.

## Remaining failure point and next test

The word recurrence makes b_t/p_t strictly increasing, with

$$b_t/p_t=S_t+1/(2P_t)\longrightarrow S_\infty.$$

On an actual stabilized source it simultaneously satisfies
b_t=-n p_t modulo 2^(t-1). No bound here couples this real limit
and the binary phase tightly enough to force an admissible small
direction. In particular, the lattice always contains the excluded
root vector (1,-n), and every independent congruence vector obeys

$$|\det((1,-n),(A,B))|=|An+B|\ge2^M.$$

A lattice argument producing one short vector can keep returning
that forbidden direction. Requiring two independent short vectors
would be unnecessarily strong on noninteger rational controls,
whose root vector (b,-c), b>1, is already admissible.

An individual constant-forcing numerator is also insufficient.
The intervening word 011 has m=3,k=2,C=19. The signed -5 orbit
has D=-19 at eligible endpoints and satisfies 8D=9D+19. The same
word occurs in the formal fixtures. Positivity, oddness or boundedness
of an individual C therefore gives no sign-sensitive infinite estimate.

The next test is to apply the actual pd horizon
(x+1)^3*27^J<=2^(3d)*32^J to successive two-circuit transfers,
retaining their phase and selected ternary content, and estimate the
residual primitive constant term. The unit-selected-value subcase has
the proved obstruction above. Allowing growing selected content while
leaving one factor of three is outside that obstruction and has exact
finite lifts. The missing estimate on its direction remains unknown.
Neither more coefficient search nor the paid inverse by itself fills it.

The [[theory/g2_divergence/L4713_selected_content_return_lift/_index|selected-content return family]]
realizes that partial cancellation on the two-block language with literal
price 3736 and full content 260*3^(2r+2). Its primitive quality is
bounded by n/m, where m is the positive ternary unit part. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/return_content|exact transfer and deficit tests]]
locate the remaining infinite estimate, without a general H2-to-language
reduction. The parallel
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/inverse_carry|inverse-carry construction]]
has paid source-phase successes and a complete local descent counterexample;
its eventual supplier remains open.
