---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/carry_lifting
title: "Source-dependent carry lifting and its price gap"
desc: "Complete two-block admission, coordinated native transfers and an unrestricted-odd tail classification leave affordable actual-cut selection open."
tags: []
sources: []
created: 2026-10-29T07:10:00Z
updated: 2026-10-29T10:41:35Z
---

# Source-dependent carry lifting and its price gap

***

## Target and complete consumer

For shortcut T(n)=n/2 on even n and T(n)=(3n+1)/2 on odd n, a
canonical rank is a positive even integer R with 3 not dividing R;
its physical head is R-1. The target is termination of every positive
integer. The proposed consumer is exact merger induction:

1. [GAP 1 proved.] If n+1=2^i*3^v*w, i>=1 and gcd(w,6)=1,
   the canonical head 2^(i+v)*w-1 reaches the odd n in v odd steps.
   An arbitrary positive input first sheds its finite initial even run.
2. [GAP 2 proved conditionally on the supplier.] If every canonical R>2
   has a canonical Q<R and clocks t,l with
   T^t(R-1)=T^l(Q-1), strong induction on R, starting at R=2,
   proves termination. The original price is Q<R even when the meeting
   or a companion exceeds R.
3. [GAP 3 open.] Supply that merger for every R. Conversely Collatz
   gives Q=2 and a common future 1, so this supplier is equivalent to
   Collatz. It is not a strictly weaker keystone. The tools acting on
   it are native word compilation, source-dependent carry lifting and
   selection of an actual cut; the priced selector remains missing.
4. [GAP 4 proved as decoding.] With H=x+1, inverse E(H)=2H-1 and
   O(H)=2H/3 retain every partial O run and require the whole O divisor.
   Starting (u,beta,d)=(1,0,1), E gives (2u,2beta+d,d) and
   O gives (2u,2beta,3d); the endpoint is (uH-beta)/d. Positivity,
   evenness, ternary unit, both clocks and original price remain required.
5. [GAP 5 partial.] Guarded native words pay their exact source classes.
   Their complete complement is not covered. The lift below repairs
   native admission but does not extend the paying coverage.
6. [GAP 6 conditional.] A covered companion has a finite remaining
   hitting clock. Continuing it consumes that same clock; a cheaper
   covered switch lowers the rank/remaining-clock pair. Admission alone
   supplies neither coverage nor a justified clock reset.
7. [GAP 7 open.] Every original must pay, continue covered waiting or
   make a cheaper covered switch. The missing assembly rule must retain
   its original ternary unit and price. No density, changing finite
   realizer or rational orbit supplies this rule.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/late_boundary|The actual-cut and finite-excess decoder supplies a bounded part of this supplier]].
A chosen cut need not be payable even for a convergent source: rank R=4
has actual first cut T(3)=5, which the only smaller canonical head 1
never visits. The later cut T^4(3)=2 does admit it. Therefore the
existential choice of cut cannot be replaced by a universal cut condition.

The separate ordinary-survivor questions for block sets
{1101110,1110110}, {110,101} and {11110111000,11110110100}
remain open [GAP 8]. Their aperiodic positive-integer realization cannot
be excluded by finite residue counts or periodic exclusions alone.
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/binary_block_survivors|The binary-block account retains the exact least-lift escape problem]].
Closing these restricted questions alone has not been shown to close GAP 3.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_templates|The native-template continuation supplies two additional paying guards and complete all-parameter limits on centered repairs]].
It retains the same supplier gap and tests actual-cut changes without
claiming universal coverage. The inner retuning needs a joint priced
selector across its changed target; a fixed-target least-log bound does
not provide one.

## One fixed original and exact price

Use the ordinary family and its particular fixed member

    D=3^23=94143178827, C0=452462283127,
    N(j)=181549864782+188286357654*j, A=2N/3+2,
    j*=1459496671757834122103436258709470307111638647474261862182822545006511862668855,
    n=(2^(N+36)-C0)/D, R=n+1,
    H0=2^(N+2)-4, y=3^A-10.

The input is ordinary positive, n is odd and divisible by 3, and
2^(N-3)<R<2^N. The chronological word W0=(OOE)^10 EOOO sends n
to H0-1. Following (OOE)^(N/3)OO reaches y at source clock N+36.
The critical inverse path from y+1 returns to H0 with A O letters
in N+2 letters. Its full proof and the exact source asset are in
[[theory/models_computation/source_elimination/L11642_finite_departure_endpoint_decoder/_index|L11642, whose finite decision does not choose a successful cut or excess]].

For any boundary inverse word with p O, e E, u=2^(p+e), d=3^p
and bias beta, its complete original price is

    dD(R-Q)=2^N L+K,
    L=d*2^36-4D*u,
    K=d(D-C0)+D(4u+beta).

In a finite word range the bound

    |K| <= 3^pmax*|D-C0| +D*2^ellmax*(4+3^pmax)

comes from beta<3^p*2^ell. If N exceeds its binary length, the sign
of a nonzero integer L decides the full price; if L=0, K decides it.
No floating-point leading-term comparison substitutes for this bound.

## Complete admission by two E blocks

[[theory/models_computation/source_elimination/L12272_source_dependent_two_block_lift/_index|L12272 constructs the entire two-block divisor and canonical endpoint]].
For O^q E^b O^r E^c O^s, set

    H1=2^q H0/3^q,
    H2=2^b(H1-1)+1,
    H3=2^r H2/3^r,
    H4=2^c(H3-1)+1,
    Q=2^s H4/3^s.

Under its stated first-block hypothesis, choose b=b0+2*3^(r-1)*t.
The map t to H3(t) preserves exact ternary valuations of differences,
so one source-dependent digit at each level solves the second full
congruence. Two final lifts give exact valuation s and a canonical rank.
The full carry relative to 2^(N+2) is -(4u+beta), with

    beta=2^(r+c+s)(2^b-1)*3^q +2^s(2^c-1)*3^(q+r).

The complete clocks are N+36 and N+2+p+e. The source never changes.
Price is the remaining condition; native divisibility gives no height
bound for the least suitable exponent b.

For j*, q=3, r=2, c=1, b0=2 and period 6, the least positive
canonical representatives are:

| s | b | Total O | Total E | Exact price |
| --- | ---: | ---: | ---: | --- |
| 1 | 20 | 6 | 21 | fails |
| 2 | 2 | 7 | 3 | fails |
| 4 | 218 | 9 | 219 | fails |
| 8 | 17228 | 13 | 17229 | fails |
| 12 | 2103626 | 17 | 2103627 | fails |
| 20 | 16764815648 | 25 | 16764815649 | fails |

Large b need not be materialized. Moving all O before all E minimizes
the formal inverse endpoint and gives

    Q>=2^(N+2+e)*(2/3)^p -2^e*(4*(2/3)^p+1)+1.

For N>=2p+10, the loss is less than half the leading term. If e>=p,
therefore Q>2^(N+1)*(4/3)^p>2^N>R. The exceptional small lift
(q,b,r,c,s)=(3,2,2,1,2) has exact
L=-235320964853760 and K=-62507131289280, so also fails.

A literal positive integer witness at N=54 uses (3,22,2,1,2), giving
Q=35377801762842368204092 and meeting H0-1=72057594037927931.
Forward replay of the reversed inverse word recovers that meeting with
all parities native. This witnesses ordinary admission, with no price
claim for this small source.

The complete two-E-block test with p<=128 allows e<=76 and finds
3312 native canonical endpoints, none paying j*. The maximum observed
p is 12. This cap is complete for the stated class: the O-first lower
bound, N enormously larger than 2p, and Q<R<2^N force
2^e(2/3)^p<1, hence e<(3/5)p. Every q<=v3(H0)=4, partial middle
O run and complete final O run is retained. The corresponding j=25
panel p<=64,e<=38 has 761 endpoints and no payer. Its known payer has
eleven E blocks, so the two-block grammar cannot be promoted to a complete
supplier even on that calibration.

## Transfer of E positions and a native repair

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/carry_recode_tests|The word-recoding tests prove the disjoint-edit obstruction and the exact seed-pumping failures]].
A more flexible signed transfer in W=P0 E^a M E^b S, with M starting O,
changes a,b to a+t,b-t. With p0=o(P0), r=o(M), m=length(M),

    delta beta=3^p0*2^(length(S)+b-t)*(2^t-1)
               *(2^m-beta_M-3^r).

For negative t combine the powers of 2 before evaluating. The last
parenthesis is a ternary unit: M starts O, so 3 divides beta_M.
For nonzero t the valuation is p0 when t is odd, and
p0+1+v3(|t|/2) when it is even. The leading price coefficient L
is unchanged; K changes by D times the bias change.

The calibration word is

    O^3 E^2 (OOE)^8 O E^2 O^3 E O^4.

Its 27 O gaps have E counts 2 at gap 3, one at gaps
5,7,9,11,13,15,17,19, two at gap 20 and one at gap 23.
All 338 single transfers between gaps, including empty ones, have bias
valuation at most 23, whereas transporting its divisor from j=25 to
j* requires valuation 24. No available two-E transfer at gap 23 or
single E at a later gap can supply it. This diagnoses that repair only;
the previously held finite boundary exclusion already covers this O count.

A coordinated repair escapes the support-based obstruction. For r>=b>=1,
the difference between the biases of EE O^r and
O E O^(b-1) E O^(r-b) is 3^b*2^(r-b), although only three E-gap
coordinates change. Its native domain matters: if b<r, the difference
of endpoints is nonintegral whenever the first word is native. At b=r,
removing the last E gives a genuine native half-endpoint identity.
[[theory/models_computation/source_elimination/L12273_coordinated_transfer_and_three_even_tails/_index|L12273 proves that identity and classifies every three-E continuation of its actual prefix]].

Freeze P=O^3 E^2 (OOE)^8 O. It has 20 O and 10 E, and

    F_P(H0)=(27R+12)/16.

Here R=12 modulo 16 and R=1 modulo 3. The half-endpoint repair gives
2R and R, hence equality rather than payment on every member of this
source family. For z=v3(4R-1), L12273 shows that a canonical payer
with at most three further E letters exists exactly when z>=4, and
its word must be EE O^3 E O^z. The O count is unrestricted.

The prefix identity has an exact reserve explanation. After O^3 E^2,

    H+9=(2/27)(2^(N+6)+17),
    2^(N+6)+17=3^23(n+5)/2^30,
    5D-C0=17*2^30.

The source has v2(n+5)=30 and 3 not dividing n+5. Thus this shifted
center has reserve 20; F_OOE(H)+9=(8/9)(H+9) consumes two trits per
block. Ten blocks return to 2R-1, and deletion of their last E returns
to R. This spends an existing reserve rather than acquiring new source
information.

At j=25, z=4 and the eleven-block calibration pays. At j*, z=1,
and its attempted word fails at letter 38, the 25th O. L12273 excludes
all three-E tails of P at this same original, including simultaneous
edits with temporary lower-trit damage. Earlier changes, a fourth E or
a different actual cut remain outside the obstruction.

## Two further continuations from the doubled rank

Leaving 2R along repeated EO blocks gives, for n=R-1=3^v*u,

    Q_k=2+2^(2k+1)*n/3^k, 0<=k<=v,
    3^k(Q_k-R)=(2*4^k-3^k)(R-1)+3^k>0.

For k<v these ranks are 2 modulo 3, and the EO step is native.
At k=v, the residue is 2+2u modulo 3. For the fixed source v=3
and u=1 modulo 3; the rank residues modulo 9 are 2,2,8,4.
The third block reaches a rank 1 modulo 3, whose only descendants are
E-only and more expensive. This particular continuation cannot pay.

A distinct continuation uses E^b O^r from 2R. It ends canonically
precisely when b is odd and r=v3(2^b(2R-1)+1). Its full price is

    Q=(2^b(2R-1)+1)(2/3)^r,
    3^r(R-Q)=(3^r-2^(b+r+1))R+2^r(2^b-1).

If 1+v3(b)<v3(n), comparison of the valuations of 2^b+1 and
2^(b+1)n gives r=1+v3(b). For v3(n)=3 this handles all odd b
not divisible by 9. Also r<=3 never pays: Q>=8(4R-1)/27>R.
The fixed residue R=28 modulo 81 and the exact order 54 of 2 modulo
81 imply that r>=4 requires b=45 modulo 54.

Every payer of this form thus has b>=45. If R>=4 and r<=78,
Q/R>(7/4)*2^(b+r)/3^r. The exact inequality
7*2^(45+78)>4*3^78 excludes all those pairs, so any payer also
has r>=79. These are necessary conditions, not a complete exclusion.
The first tests b=1,3,5,7,9,27,45,81,99 give
r=1,2,1,1,3,3,4,3,5 and all fail the displayed complete price.
The clocks remain N+36 and N+37+b+r. Further representatives have
not been excluded; their affordable height is still missing.

## Whole-word refinement and its quantifiers

[[theory/models_computation/source_elimination/L12274_prescribed_depth_ternary_coverage_limit/_index|L12274 rules out full-family coverage at every prescribed depth under a fixed E allowance]].
Each word with exactly p O and at most floor(3p/5)+C E covers at
most one H0 residue modulo 3^p. The family has 3^(p-24) ordinary
residues, whereas there are only binom(p+floor(3p/5)+C,
floor(3p/5)+C) words ending O. For fixed C the word count has
exponential base below 3. This still allows source-dependent stopping
depths and a shrinking unpaid residue set. No lower bound on that unpaid
set is available, so the count does not refute every bounded-credit
procedure or prove that all successful procedures need unbounded debt.

A separate finite insertion-language test retains the original inverse
return W0 reversed as a subsequence, with all partial O runs allowed.
It merges states only when copied position, inserted O/E counts, full
remaining ternary residue and last parity agree. Uniform dominance of
K makes a nonzero L exact for all such words; L=0 forces p=23 and
length 34, hence the unchanged return and equality R. Thus the stored
representative loses no paying member of this bounded insertion class.

The positive j=25 test with at most four inserted O and two E recovers
the calibration after 521 created states. The fixed source with at most
12 inserted O and six E exhausts 5037 states without a payer. A larger
44-O/22-E test reaches its declared 150000-state layer limit: 169512
states remain in the next layer after length 32. It is incomplete and
excludes nothing. The optional producer returns an incomplete status,
not a no-payer certificate, when its limit is reached.

## Standing, controls and the surviving question

All three claims are author-recorded, tier 0. The working admission
interface and native coordinated identity do not supply the original
price. Their exact tested failures remove proposed shortcuts; they do
not constitute a solution or an obstruction to all recodings.

The controls replay the full 3x-1 cycles through 5 and 17 and the
5x+1 cycles through 13 and 17. Their shifted odd inverses are
(2H+2)/3 and (2H+2)/5. The specific homogeneous formulas above use
3x+1, and no admission or counting argument is used to claim termination
in any map. One fixed positive original determines N, every complete
divisor, both clocks and the unchanged price. A substituted CRT source
or a formal infinite word cannot pay it.

The surviving question is an affordable-domain selector: change the
prefix before P, allow more than three E letters after it, or choose
another actual cut, and prove that at least one such native construction
pays R or yields a cheaper covered continuation. The coordinated identity
is a concrete tool for this question, but the tested native domain
returns to R. A larger census alone, arbitrary representative height,
or full-family refinement at every depth cannot close the gap. No
credible complete assembly rule is presently supplied.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/carry_lifting/_index|The executable evidence retains all stated finite witnesses, precise failure scopes and controls]].
