---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/boundary_repairs
title: "Scoped phase and one-block repairs"
desc: "Complete short-phase, one-even-block and bounded-odd boundary exclusions retain the unchanged original and leave joint selection open."
tags: []
sources: []
created: 2026-10-29T03:55:00Z
updated: 2026-10-29T03:55:00Z
---

# Scoped phase and one-block repairs

***

These are scoped failed repairs of the same fixed original in
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/late_boundary|the joint cut-and-carry sketch]].
They do not exclude other incoming histories or all later donors.

## Short clocks and phase cuts

For a raw negative-five head m=2^L*3^b-5, L>=1, b>=0, m>0,
take its full canonical normalization. At source cut at most h, an
affordable meeting during its homogeneous entrance is impossible if
A>=33(3h+2), N=3(A-2)/2 and Q<R<2^N. A meeting within h further
steps after that entrance forces equal terminal clocks, equal affine
constants and an exponent shift in [-h,h]. Merely choosing an earlier
dyadic phase does not extend this terminal bank.

The argument below consumes
[[theory/models_computation/source_elimination/L11116_canonical_short_clock_rigidity/_index|L11116's all-canonical original-price rigidity at short remaining clocks]],
at its author standing. It does not cover arbitrary alternative prehistories,
extra odd coefficients or terminal suffixes longer than the stated window.

## 1. Complete canonical normalization and odd-exponent reduction

For m above, put M=m+1 and r=v3(M). Its canonical donor is

    Q = M 2^r/3^r,

and Q-1 follows r native O letters to m. All factors are whole ordinary
integers; r is the valuation of the full M, not of a leading term.

Write b=2p+epsilon, epsilon in {0,1}, and put

    L' = L+3p,
    m' = 2^L' 3^epsilon -5,
    M' = m'+1, r'=v3(M'), Q'=M' 2^r'/3^r'.

Then (OOE)^p carries m' to m natively. At each block before its
endpoint the dyadic exponent is at least L+3>=4, so the asserted parity
letters hold. If p>0, then b>=2, r=0, and

    Q' <= M' < M = Q.

Indeed the positive leading coefficient changes by (8/9)^p. Thus every
paying raw head with b>=2 is dominated by a paying b=0 or b=1 head.
The literal source cut and original R are unchanged; the replacement's
donor head clock to any later meeting is r'+3p plus the raw-m clock.
This is a justified replacement by a completed cheaper donor, not a reset
of a covered waiting clock.

For the normalized b=0/1 head, write L=3k+q, q in {0,1,2}. Its
native homogeneous entrance is

    (OOE)^k O^q,

of length L, reaching

    z = 3^B-c_q,
    B=2k+b+q,  (c_0,c_1,c_2)=(5,7,10).

The total canonical-head entrance clock is r+L. These are exactly the
raw heads and phases used by the three-phase bank. Reducing b by pairs preserves
this final B and phase: it only lengthens the earlier entrance and reduces
the canonical price.

## 2. No short-source meeting before the homogeneous entrance exits

Let y=3^A-10 and take its actual native source prefix at clock s<=h:

    y_s = (3^(A+a_s)+C_s)/2^s,  |C_s|<=10*3^s.

Consider an originally affordable normalized b=0/1 raw head. At raw
clock u<L, write u=3j+q. Its state is

    x_u = 2^d 3^g-c_q,
    d=L-u>=1,  g=b+2j+q.

First suppose g<=2h+3. Since 2j+q>=2u/3, u<=3h+4.
For L>=3, v2(Q)=r+2: its maximal initial odd run comprises its r
normalizing letters and the first two raw letters. A meeting at u<=2
is excluded by L11116's initial-run clause. At u>2 its clock after
that initial run is u-2<=3h+2.

Apply L11116 with H=3h+2. Its hypothesis A>=33H holds, source
clock s<=H holds, and the donor post-run clock is <=H. Therefore
Q must be a pure power of 2. For this raw family, that leaves only
Q=4 or 8 when L>=3. To see this, b=1 gives a 3-free odd cofactor
3*2^(L-2)-1>1. For b=0, a pure power would require

    2^(L-2)-1=3^r.

For L-2>=3 this is impossible modulo 8, since powers of 3 are
1 or 3 modulo 8. L=3,4 give Q=4,8. The positive cases L=1,2
have b=1 and give Q=2,8 directly. The heads of Q=2,4,8 have
orbits bounded by 26, whereas y_s>3^(A-1)/2^h>26. Hence there
is no meeting in the small-g case.

It follows that any hypothetical pre-exit meeting has g>=2h+4.
Its full integer equation is

    3^(A+a_s)-2^(s+d)3^g = -C_s-c_q*2^s.

The left side is divisible by 3^min(A+a_s,g), at least
3^(2h+4), while the right side has absolute value at most
20*3^h < 3^(2h+4). Thus both sides vanish. Equality of the
positive leading terms would require s+d=0, impossible because d>=1.

This excludes every meeting by source clock h before the donor reaches
its first zero-dyadic-exponent phase, even if the negative-cycle entrance
is extremely long. The proof explicitly uses the full original-price
hypothesis through L11116. A shadow-only argument would not establish it.

## 3. Unequal short terminal clocks are forced equal

Now let z=3^B-c, c in {5,7,10}, be the entrance endpoint and suppose

    T^s(3^A-10)=T^t(z),  0<=s,t<=h,

with actual native words. Write the donor affine data as

    T^t(z)=(3^(B+a_t)+C_t)/2^t,
    |C_t|<=10*3^t.

The positive height inequalities T(x)>=x/2 and
T(x)+1<=(3/2)(x+1) imply

    3^(A-1)/2^s < (3/2)^t 3^B,

and consequently B>=A-h. The literal meeting gives

    2^t3^(A+a_s)-2^s3^(B+a_t)
        =2^s C_t-2^t C_s.

The right side has absolute value at most 20*6^h. The left side is
divisible by at least 3^(A-h), which exceeds this bound whenever
A>=3h+4; the stated stronger height hypothesis already implies it.
Both sides therefore vanish. The positive leading equality forces

    s=t,  B-A=a_s-a_t,  C_s=C_t.

In particular |B-A|<=h. Every such originally affordable payment is
already one of the same-clock phase/offset templates in the held bank.
The literal full head clocks remain

    source: N+36+s,
    donor:  r+L+s,

where r,L are the chosen normalized bank entrance, and its exact Q<R
test remains mandatory.

## 4. What an arbitrary dyadic phase cut changes

Along a homogeneous entrance, an earlier phase has the form

    2^d3^g-c,  d>=0, c in {5,7,10}.

Exactly d further letters follow the native negative-cycle itinerary
before the zero-dyadic-exponent phase. Let t<=h be the suffix length
from this chosen cut to a purported meeting by source clock s<=h.

- If t<d, the meeting is pre-exit and Section 2 excludes it.
- If t>=d, the true post-exit suffix is t-d<=h. Section 3 forces
  t-d=s. The same normalized bank donor therefore meets at its already
  tested terminal clock s. Both head clocks are unchanged by relabeling
  the cut.

A negative dyadic exponent in 2^d3^g-c, with integer c and g>=0,
does not give an ordinary integer and is inadmissible. A description
that changes the constant as well, or inserts other inverse histories,
is not merely a dyadic phase change covered by this argument.

For clarity, an integer phase 2^d3^g-c_q with g>=q is obtained
from the phase-five raw head 2^(d+q)3^(g-q)-5 by q native O
letters, whenever that head is positive and its dyadic exponent is
positive. Thus this includes arbitrary nonnegative dyadic coefficients
in the high-ternary-reserve range, not only one preselected cut.
The small-reserve exceptions should not be silently called phase cuts:

- For c=7,g=0, the phase itself is the odd head 2^d-7, with
  canonical rank Q=2^d-6. If Q<R, L11116 applied to its suffix
  of length <=h forces Q to be a pure power; its only positive
  such case is Q=2. That small orbit cannot meet the high source.
- For c=10,g=1, the one-step canonical predecessor has rank
  Q=2^(d+1)-6, since v3(3*2^d-9)=1. The same argument with
  H=h+1 excludes it, apart from the same small orbit. The height
  hypothesis implies A>=33(h+1).
- For c=10,g=0 and positive phase, its shifted rank 2^d-9 is
  odd and 3-free. Maximal inverse-O normalization yields no even
  canonical rank at all. Supplying a different incoming prehistory
  would be a different donor construction, not the normalization
  operation priced by this bank. No exclusion of such histories is
  asserted here.

No escape survives this precise short-clock extension. The surviving
questions are different incoming shapes or genuinely longer terminal
suffixes. No conclusion here excludes those. A cheap first test of any
claimed unequal-clock escape is to put its full word into the above
normal form and check whether it actually has a post-exit suffix longer
than the asserted h; if not, the exact equations force equal clocks.


## Full phase panel at the fixed source

For the exact j defined in the joint-cut account, compare all 22539
center/offset templates: centers 1,5,7,10,17,25,37,55,41,61,91 and shifts
-1024..1024, at every clock through 1024. The complete unpriced check
finds only center 10, shift 0, the original itself. Equality with different
homogeneous exponents cannot be hidden in the constants: their difference
has magnitude at least 2*3^(A-1024), whereas the total constant magnitude
is at most 103*3^1024. The stated A-1024>=1034 makes the former larger.
The eleven named centers are not a claim to enumerate every cycle phase
of the reflected map. The critical centers 5,7,10 are complete for the
application above and the all-sign theorem.

This closes the stated short-clock/dyadic-phase repair only. A longer
terminal word or a different incoming shape escapes its hypotheses.

## One even-block ternary lift

At the exhausted critical boundary H0=2^(N+2)-4 the actual ternary
valuation is 4. Consider every inverse word

    O^q E^b O^r, 0<=q<=4, b>=0, 1<=r<=64.

For H_q=(2/3)^q*H0, nativity of the last run requires

    2^b*(H_q-1)+1 = 0 modulo 3^r.

All powers of 2 modulo 3^r have period 2*3^(r-1), which follows
inductively from v3(2^(2*3^k)-1)=k+1. Starting with b modulo 2,
testing the three lifts b, b+period, b+2*period at each next trit
therefore enumerates the complete congruence class. A unit H_q-1 gives
exactly one lift; a zero residue permits none. The least nonnegative b
minimizes the positive endpoint 2^r*(2^b*(H_q-1)+1)/3^r. The exact
original-price check rejects all 320 pairs (q,r); for q=0,r=5 the
least b is 108. Thus no larger b in any of those classes can repair it.
This is an exclusion of one E block, not alternating blocks or r>64.

## All even counts with at most 64 odd letters at H0

A complete inverse search on H0 with E<=36 and O<=64 visits 14099049
states without a canonical payer. Every partial O run is retained, and
whole residues modulo 3^(65-o) determine the remaining divisors.
Signed original-price domination is checked before coefficient pruning;
absorbing residue 1 can only continue by E and cannot create a later
canonical rank. Exhausted search limits never count as success.

The finite E cap extends to all even counts in this stated branch.
Reordering all O before all E decreases the affine output. For O<=64
and E>=35, every positive endpoint is larger than

    2^35*(2/3)^64*(H0-3^64).

Subtracting R and clearing D*3^64 gives coefficient and constant

    coefficient of 2^N: D*2^(35+64+2)-3^64*2^36 >0,
    constant: -D*2^(35+64)*(4+3^64)-3^64*(D-C0).

The fixed N exceeds the absolute constant's bit length, so this difference
is positive. Together with the complete finite grammar, **no canonical
payer at H0 uses at most 64 O letters, regardless of E count**.
This does not exclude a donor leaving the critical cycle before H0;
the whole first-departure computation is needed for that separate scope.

The exact code and inputs are retained in the
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/late_boundary/_index|shared evidence]],
which reruns the complete phase panel, all 320 lift classes and the
14099049-state search. The source is never replaced by a favorable
congruence representative. These are author-recorded exclusions, not an
independent tier or an obstruction to all nonzero carry constructions.
