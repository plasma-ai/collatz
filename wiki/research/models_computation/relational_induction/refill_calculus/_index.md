---
name: research/models_computation/relational_induction/refill_calculus
desc: "Original-price refill clauses, exact anchor decoders, and the surviving positive-anchor and interleaved-crossing gap."
created: 2026-10-27T21:58:31Z
updated: 2026-10-28T01:11:29Z
---

# research/models_computation/relational_induction/refill_calculus

[[research/models_computation/relational_induction/_index|..]]

[[research/models_computation/relational_induction/refill_calculus/evidence/_index|evidence/]]: Exact word witnesses, finite depth certificate, separate decoder oracles and declared residual screens for L8237–L8241.

***

This develops the
[[research/models_computation/relational_induction/_index|guarded relational induction sketch]]
at its original-price supplier gap. The target remains convergence of every
positive integer. A(m) says that m and 3m-1 co-orbit. Under A(t) for
positive t<m, a positive h<n=2m-1 that co-orbits with n closes the
induction call. Neither the later meeting point nor an auxiliary signed
anchor may replace this original n in the price comparison.

Universal existence of such a head is equivalent to the target. A finite or
recursively parameterized proof presentation with a decreasing trace is an
additional construction, not supplied by semantic equivalence. The forward
orbits of smaller sources form the initial meeting set; their backwards
closure also consists of known convergers. A finite relational derivation
connects n to one of those forward orbits. This does not establish finite
syntactic completeness of the proposed calculus.

## Held clauses and exact parameter boundary

Write V=OOOOEOOOEEE, rho=2187/2048 and

    r>=1, K=7r+1, w positive odd,
    2^(11r+3)w=47 mod 9,
    n=(2^(11r+3)w-47)/3,
    T_(OOE V^r)(n)=z=3^K w-17.

This is the even-m hard family from the main sketch. A native source
word with k odd letters has a formal inverse budget of k odd letters
when its original variable has no additional power of 3. Changing the
parameter changes that boundary: at z the coefficient in w has order K
at 3, while the native word from n has K+1 odd letters. At a refill
EO V^s the corresponding orders are K+7s+1 and K+7s+2. The base
family already fixes w modulo 9. A theorem confined to the coefficient
budget is not an obstruction to every clause on that base family.

The following are held at author standing:

- [[theory/models_computation/relational_induction/L8237_three_uniform_refill_mergers/_index|Three uniform refill clauses]]
  give h=2^(7r+19)w-1<n for r>=5 after EO V^s, s>=20;
  after EO V^19 EO V^s, s>=1; and after EO V^12 EO V^s, s>=5.
  They retain every guarded w, without extra ternary restrictions.
- [[theory/models_computation/relational_induction/L8238_exact_anchor_decoders/_index|Exact integer, dyadic-band and crossing decoders]]
  replace exponential free-word enumeration by native-residue reconstruction
  and a full carry check. They decide the stated domains, not all useful
  anchor bands or crossing depths.
- [[theory/models_computation/relational_induction/L8239_short_refill_odd_budget_obstruction/_index|The shortest-refill obstruction]]
  excludes all incoming heads below n at EO V for r>=15 with at most
  K+8 odd letters, allowing arbitrary even work. An extra native-formal
  letter measured from n, further ternary work and later meetings remain
  outside that obstruction.
- [[theory/models_computation/relational_induction/L8240_compound_refill_anchor_barrier/_index|The compound-refill barrier]]
  supplies an actual residual B^q EOE, B=EO V^5, q>=1, and excludes
  every nonpositive head anchor for r>=76 at all incoming clocks and
  crossing depths.
- [[theory/models_computation/relational_induction/L8241_two_odd_run_supplier_decision/_index|The complete two-odd-run decision]]
  exhausts that entire run class on actual residual integers and finds no
  supplier at the specified endpoints. Its run lengths are bounded by the
  source integer itself, not by a chosen search cutoff.

Every successful head remains an ordinary positive integer and is priced
against n. Signed rational anchors are algebraic coordinates only. This
calculus does not change the fixed original rank of other induction frames.

## Short refills and the sign-only shortcut

Let B_s=EO V^s and lambda_s=(3/4)rho^s. On a signed anchor a,

    a'=lambda_s*a-((35/2)rho^s-17).

With delta=17-a this is

    delta'=lambda_s*(delta+19/3),       delta_0=0.

Since s>=1 implies lambda_s>=6561/8192, the minimum after j
refills is attained by all s=1, and equals

    (41553/1631)*(1-(6561/8192)^j).

It exceeds 17 at j=5. Thus every five-refill chain has a negative
formal anchor. This is not a singular-head existence theorem.

The positive free E/O images of signed anchor 1 are exactly 2^(-b),
b>=0. Odd steps fix1 until the first even step. The first halves give
1/2 and 1/4; at or below 1/4 an odd step makes the value negative,
and a nonpositive value never returns positive. Hence the necessary
condition a<=1 is not sufficient for an anchor 1 identity.

At one refill the endpoint anchor is

    a_0(s)=17-(19/4)rho^s.

It exceeds 1 for s<=18; at s=19 it is positive with reduced odd
numerator greater than 1, also excluding every anchor 1 word. The exact
first-integer-layer decoder decides all images of anchors 1, {5,7,10}
and the eleven phases of the 17-cycle for each s=1,...,19. There is
no 1 or 5-cycle image; the only 17-cycle image is the original phase
p=17, with k(P)-k(Q)=0. An inverse path cannot newly enter a
signed cycle after this layer. Transient anchors and ternary crossings
are not ruled out.

At s=20 there are four1-images, with shifts18,19,20,21. The
complete priced anchor 1 test at r=15 closes exactly 34 of the 361
ordered pairs (s1,s2) in [1,19]^2: s1=19 with all s2, and
s1=12 with s2>=5. Their two seed witnesses give the unbounded
families of L8237. The other327 pairs are uncovered by this specific
clause class, not by the entire induction calculus.

Two actual sources refute negative-anchor sufficiency:

- r=80, w=955 and P=EEEEEOO give a_P=-7/128, every physical
  prefix above n, and no anchor 1 image under the exact decoder.
- r=80, w=253429360482828270853 and P=(EO V)^5 have a maximal
  last refill, negative anchor, every physical prefix above n, and no
  anchor 1 image.

The fixed point of the signed odd map is 1. A real sign or an attraction
heuristic cannot replace its exact arithmetic image predicate.

For constant s in {5,6,8,10,11,13,14,15,16,17,18}, repetitions
1,...,10 have no anchor 1 image, including unpriced images; repetitions
2,...,5 have no 5-cycle image either. The two exceptional constants12
and 19 are closed from their second repetition by L8237. Repeated B_1
has no 1-image through ten repetitions, but its physical coefficient
eventually contracts. None of these finite statements proves infinite
persistence or supplies a global trace.

A deterministic diagnostic uses2048 distinct length 40 words beginning
with E, generated by the evidence's fixed-seed procedure. At r=80,
616 pass its prefix coefficient non-descent screen:516 have negative
anchors, and 193 of those admit a priced1-image. The other100 have
positive anchors and none has a1-image. These are word-sample counts,
not densities or statistics along one infinite orbit.

## A residual after a maximal compound run

Put B=EO V^5 and use L8240's constants
A=3^36, D=2^57, d0=A-D, C=70*3^35-17D. The positive integer
M=d0*z+C loses57 binary valuation units per native B block, so
each maximal B run terminates. At its first defect j the exact guard
is v2(M)=57q+j. This local valuation supplies no descent across
different blocks or later exits.

For q=1,2,5, all 57 first-defect words were tested. Only j=1
gives physical descent in that declared test; none of the other56
has an immediate coefficient-priced known-cycle-anchor supplier. At six defects
j in {0,2,6,10,20,56}, first-integer anchors 1,...,128 give eight
images and no payer in each of the eighteen cases. These are immediate
supplier failures, not statements about all later continuations.

The retained hard residual is

    P_q=B^q EOE,       v2(M)=57q+2.

For every r>=15 and q>=1, its physical prefixes remain above n.
For r>=76, every paying incoming head must have positive anchor in
the original w coordinates, by the all-clock bound of L8240. The
positive-anchor sector has the
[[research/models_computation/relational_induction/paired_refill/_index|paired refill clauses]]:
original smaller heads through arbitrary native B runs, including a
complete seven-head bank after five blocks and a merger family at
unbounded altitude. Complete positive-anchor exit coverage remains open,
including rational anchors after arbitrary ternary crossings. The
nonpositive-anchor exclusion does not prohibit these positive-head clauses.

## Dyadic corridors and full ternary transport

The complete dyadic unit-band decoder gives these counts before the
first integer layer for P_q:

| q | 0<a_h<1 | 1<a_h<2 |
| --- | --- | --- |
| 1 | 0 | 0 |
| 2 | 0 | 3 |
| 3 | 11 | 19 |
| 5 | 11 | 19 |
| 10 | 11 | 19 |

Every resulting coefficient C_h exceeds C_n at r=15. Its ratio
then scales by rho^(r-15). Since a_h<2<47/3,

    h-n=(C_h-C_n)w+47/3-a_h>0

for every r>=15 and positive guarded w. The first integer layer has
no anchor 1 or 2 for these five q. Any later formal head of anchor 1
or 2 would already have passed one of them, since S(1)=1 and S(2)=1.
Thus the whole formal corridor 0<a_h<=2 is unpaid for these q and
all r>=15. Stabilization in q is unproved, and ternary-denominator
anchors after the formal boundary are not covered by this assertion.

For arbitrary positive rational anchors, the exact crossing decoder writes

    T_P(z)=(3^H w-N)/2^d,
    h=(2^a w-p)/3^s,
    2^a N+c_Q=3^H p,       k(Q)=H+s, |Q|=d+a.

It retains the full binary cylinder, ternary guard, carry, positivity and
original price. At r=15, q=1,2,5, s=1,...,6 and
0<p/3^s<=32, the complete coefficient-priced screen contains
1,427,280 candidates. At each q its only heads are

    (2^174 w-3107)/3^5,      (2^175 w-6457)/3^6.

Both already meet z before following P_q. Neither covers the finite
zero direction w=47*2^(-168) mod 3^S. The band is a declared
restriction, not a consequence of the price inequality. Larger positive
anchors, larger s, coefficients above C_n that pay for bounded w,
and crossings before denominator clearance are generally outside it.
For these tested q, H+s>=d, so the last possibility is absent here.

The two original
[[theory/models_computation/relational_induction/L8236_mixed_word_donor_substitutions/_index|L8236 substitutions]]
transport through every tested P_q as

    (2^177 w-25675)/3^7,     (2^179 w-99073)/3^8.

They preserve the original source guards n=273 mod 1458 and
M0=2^165 w=1915 mod 6561, respectively. Here M0 is the old source
parameter, not the compound carry M. These inherited guards also
exclude the zero direction. None is a new residual supplier.

The first local guard can never apply after the first native odd step:
odd T-steps give 2 modulo 3, and even steps preserve nondivisibility
by 3. Thus a later actual point cannot be273 modulo 1458. This does
not prevent applying the same substitution to the original source and
transporting its full word forward. The second local donor was tested
through all 57 defects and four-letter continuations at q=1,2,5;
its guard is empty in that finite domain. An untested later use remains open.

## Run suppliers and what would reopen the gap

The complete two-odd-run procedure in L8241 finds no smaller head at
the specified endpoints of all eighteen actual CRT sources with
r in {15,76}, q in {1,2,5} and S in {2,8,12}. The first source
is displayed on that claim. The S=8,12 cases are finite zero-direction
tests, not an examination of every complement class in the earlier
fixed-exit screens. More interleaved runs and later meetings are available.

Two additional cheap tests leave no supplier in their stated domains:
fixed shifts h=n-j with 1<=j<=256 and equal total clock for
r in {1,5,15}, q in {1,2,5}, after B^q followed by the empty
suffix, EOE, EE or O; and the homogeneous-carry tests with r in {1,5,15}, q in
{0,1,2,5}, after B^q followed by the empty suffix or EOE. A calibration of the latter is

    n=96u+69,       h=32u+23,
    T_(OEEEO)(n)=T_(OOOEE)(h),       u>=0.

Both word carries are 19. This valid identity already has physical descent
and does not supply the hard residual.

The exact open link is an original-price positive-anchor supplier, or a
composition of smaller A calls, across arbitrarily interleaved crossings
and native departures. The live repair couples the full crossing normal
form to a price-controlled anchor or guarded-run invariant. Its first test
is the complete declared crossing band above; finding only inherited clauses
does not refute the full mechanism. A sufficient anchor/depth bound or a
recursive decreasing trace is the missing theorem. Simply enlarging the
band or a word table is not that theorem.

For short EO V^s with s=2,...,19, the analogous all-even-work
formal obstruction or a paying transient head is also open. The shortest
case uses both a corrected integer phase and exact odd-depth information;
a crude phase minimum fails at unreachable small anchors. A uniform
denominator-layer/depth estimate could extend that repair, but is not assumed.

No strictly weaker keystone classification is asserted for the remaining
supplier gap. Universal positive coverage is equivalent to the target;
the restricted residual's strength relative to it is unknown. The native
3x-1 and 5x+1 controls retain their disjoint m=3 cycles. The decoders
have analogues for those maps and, by themselves, prove no convergence.

[[research/models_computation/relational_induction/refill_calculus/evidence/_index|The executable evidence]]
reconstructs all claimed finite certificates and states the scope of each
probe. No cached output or private scratch file is a premise.
