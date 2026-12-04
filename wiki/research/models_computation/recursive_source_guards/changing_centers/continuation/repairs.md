---
name: research/models_computation/recursive_source_guards/changing_centers/continuation/repairs
desc: "Exact scope of the trap, rational-height, finite-length, and positive-carry repairs, including an actual return and exit with unchanged original price."
tags: []
sources: []
created: "2026-10-28T15:30:00Z"
updated: 2026-10-28T15:45:36Z
---

# research/models_computation/recursive_source_guards/changing_centers/continuation/repairs

***

## Native grammar and the post-exit hole

For the original affine equation 2^t*x_t=3^o*Y+c_t, set K_t=c_t+2^t.
The donor K grammar is D_0={0}, D_(t+1)=(D_t+2^t) union 3D_t.
A formal merger exists exactly when K_t belongs to D_t. Given such a
word with p odd letters, take d=o-p: equality of the final affine
numerators forces its native parity cylinder, hence the whole donor word
is native. To turn that into an originally priced integer payment still
requires 1<=A+d<N-1. A numerical meeting with unequal affine
coefficients or unequal clocks is outside this formal classification.

The one-child assertion is refuted by
[[theory/models_computation/source_elimination/L10008_one_child_capture/_index|L10008's explicit two-leaf counterexample]].
Its two native leaves form a paid depth-one guard. For a general repair,
set W_t^0=D_t and let W_t^(h+1) consist of D_t together with the K for
which both K+2^t and 3K belong to W_(t+1)^h. Induction on h proves
capture on every continuation within h steps; actual positive donor
prices are checked at the leaves. This proof is a case split, not a
choice of the prescribed source's future bits.

No original-independent uniform depth can cover the whole post-exit
guard V O, where V=OOOOEEEEOOEEEEO. At clock 15 the source has
o=7,c=109; after O it has o=8,c=33095. Complete enumeration of the
constant grammar G_16 excludes 33095. The positive-odd cutoff from
[[theory/models_computation/source_elimination/L10003_negative_grammar_obstructions/_index|L10003]]
is floor(log2(33095+3))+1=16, so this constant is absent at every clock.
The rational zero tail Y=-33095/3^8 therefore never merges formally.

For every finite h, V O E^h has a positive original lift: its Y residue
is in 9+16Z_2, and j maps bijectively onto that coset at every finite
precision. Indeed LTE gives v2(Y(j')-Y(j))=4+v2(j'-j). Thus any
fixed proposed depth is defeated by a sufficiently long finite lift.
This does not defeat an A-dependent depth or eventual payment for each
prescribed integer. The exact least j for h=0,16,64 are 1560,
164423192, and 16011219118393066841624. Their next actual O clocks
are 17,32,82, all with first floor crossing b=13. The last fixed original
has A=2009796086268213035397417458703254 and pays at (87,-35).
Its next bit was not resampled after the lift was chosen.

The original-priced repair must bound actual hole-exit costs
C -> 3C+2^v, with v determined by that integer, before reaching a
finite trap or another cheaper donor. Repeating a one-exit estimate
does not bound the number or cost of the exits.

## A long actual payment and its changing relative center

The exact j and native words in `evidence/assets/long_payment.json`
give a payment at t=3489,d=15, with source odd count 1777 and
donor odd count 1762 and equal affine constants. The original price
1<=A+15<N-1 holds. LTE supplies the whole nonnegative guard
j'=j modulo 2^3485, fixing both 3489-letter words. The canonical head
2^(A+15)-1 reaches its terminal after A+15 O steps; the source's
original clock is N+36+3489. This is a payment certificate, not a
claim of earliestness over every possible offset.

The same original with offset-3 companion has 81z=x+1 at clock
1192. Source E^6OO and donor OEOEEEEE return the relation via
(9x+320)/256 and (9z+7)/256. Their rational fixed points are 320/247
and 7/247. The loop guard is 256 dividing 247x-320; each loop
consumes eight valuation bits. The actual valuation is 10, so there
is one loop, followed by EEO, reaching 1203 with 81z=x+10.

| First differing source prefix | Relative exit (e,c) |
| --- | --- |
| O | (-5,1) |
| EO | (-3,34) |
| EEO | (-4,10) |
| EEEO | (-2,16) |
| E^4 O | (-2,10) |
| E^5 O | (-2,7) |
| E^7 | (-1,2) |
| E^6 OE | (-2,5) |

These are exact normalized relations u*z=v*x+c. The original c_t
is positive at 1192,1200,1203. Returning to a relative negative-ten
chart does not reset that carry, the exponent A, or the original R.
The paired loop explains why resetting a denominator charge at each
chart change would lose the universal cumulative obligation.

## Current rational height: certified finite bounds

For each of 75 specified exponents 2^20<A<2^22, A=2 modulo 4,
with first crossing b>=200, the evidence certifies a reduced basis
u,v of the lattice {(P,Q):P=Q*3^A modulo 2^b}. Its determinant
has absolute value 2^b and

    ||u||^2 <= ||v||^2,   2|u dot v| <= ||u||^2.

Every nonzero integer combination m*u+n*v has squared length at
least ||u||^2*(m^2-|mn|+n^2)>=||u||^2. Consequently every admissible
rational of height H has 2H^2>=||u||^2. A retained primitive vector
with positive odd Q provides a rigorous upper bound H_upper. These
are lower and upper certificates, not a claim that the least sup-norm
height has been found by a bounded search.

All 75 certificates satisfy the exact coarse bounds

    2^(12b/25) < sqrt(||u||^2/2) <= H_min
    <= H_upper < 2^(13b/25).

The largest retained crossing is b=423 at A=1276162. Its complete
integer basis and rational witness are in
`evidence/assets/height_certificates.json`. This finite sample suggests
that a shallow-height target need not exist at a large actual crossing;
it is not a uniform least-integer-lift bound.

## Finite-length and archimedean attempts

At A=6 the integer 3^A-10 has b=21, past the 10-bit length of 3^A
and twice that length. At A=10 its 16-bit source has b=41; at clock
16, x=478766, o=12, c=-4651033, and K=-4585497. These refute
the corresponding bit-length cutoffs on general powers A=2 modulo 4,
not specifically on the large L5511 progression.

While blocked, z=-c/3^o lies in (0,10], and

    2^t*x=3^o*(3^A-z).

Integrality gives t<=(A+o)log2 3. This is compatible with arbitrarily
long blocking because the blocked-growth inequality gives a lower,
not an upper, bound on o.

For A>=6 the real form

    Lambda=(A+o)log3-t log2-log x=-log(1-z/3^A)
    satisfies 0<Lambda<20/3^A.

[[../library/matveev_2000_linear_forms/_index|Matveev's Corollary 2.3 supplies the real logarithmic-form bound]]. Over Q it uses alpha=(3,2,x), coefficients
(A+o,-t,-1), D=1, kappa=1, and height parameters log3,log2,log x.
Here B=max(1,(A+o)*log3/log x,t*log2/log x). The form is nonzero,
all three height parameters exceed the required 0.16 floor, and the
corollary does not require multiplicative independence. It only implies

    A log3-log20 < C_1(3)*log3*log2*log x*log(eB).

The blocked lower bound x>(3^A-9)/18-1 gives
log x>A log3-log36, so this estimate is already compatible with
the large source. It supplies no needed upper odd count or rank drop.
The source's statement and exact hypotheses are used; the full external
proof is not re-derived here. This is a failed application, not a new
transcendence estimate.

## The false absolute cap still has a valid conditional consumer

With finite tau and no capture by tau, a bound H_t<=A^32 at every
uncaptured positive-carry time would imply, by
[[theory/models_computation/source_elimination/L10004_changing_center_transport/_index|L10004's rational-unit Yu specialization]],

    t <= v2(3^A/(-c_t/3^o_t)-1)
      < U(A)=32*C_Y*log3*(log A)^2,   C_Y<1.1*10^9.

The first merger would have t_*<U(A)+1. Its donor is affordable if
U(A)+1<min(A,N-A-1); this holds for A>=2^47, beginning at j=1121.
For that sufficient comparison use log3<11/10, log2<7/10 at 2^47
and decrease of (log A)^2/A thereafter. The 1121 smaller parameters
need separate price certificates. A merger by tau is also priced
separately. [[theory/models_computation/source_elimination/L10009_positive_height_cap/_index|The cap itself is false]],
so this implication is not the current universal route.

## E-sum controls and density limits

For O=(a*x+epsilon)/2 put gamma=epsilon/(a-2), mu=a^o/2^t and
S=sum_E 2^s/a^(o_s). Direct induction gives

    x_t+gamma=mu_t*(x_0+gamma+gamma*S_t).

For 3x-1, gamma=-1. The positive cycles through 5 and 17 have
words OOE and OOOOEOOOEEE, multipliers 9/8 and 2187/2048, and
limiting E-sums 4 and 16. Their multipliers grow, rather than tending
to zero. With negative initial carry the odd update c->3c-2^t stays
negative. For 5x+1, gamma=1/3; the cycles through 13 and 17 have
multiplier 125/128 and unbounded E-sums. With reference Y=25 their
first positive carries occur at clocks 190 and 113. Thus neither
crossing nor positive carry generically forces payment to the trivial
cycle. Haar-average drift is not a pointwise positive-integer premise.

For J>=1 and m=ceil(log2 J)+4, distinct 0<=j<J have distinct
Y(j) modulo 2^m by LTE. The blocked-word count from
[[theory/models_computation/source_elimination/L10001_monotone_floor_blocking/_index|L10001]]
therefore bounds #{j<J:b(j)>m} by a constant times
J^(H_2(1/log2 3)), with exponent less than 1. This density result
does not exclude a specified integer from every nested bad set and
does not prove the proposed bound 2^b<=A^32.
