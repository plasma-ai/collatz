---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_exit_transport
title: "Native exit transport with an unchanged original price"
desc: "Guarded actual payments and three tested repairs leave the global native supplier open."
tags: []
sources: []
created: 2026-10-28T14:30:00Z
updated: 2026-12-09T06:46:49Z
---

# Native exit transport with an unchanged original price

***

The target is that every positive integer reaches1 under the shortcut
map T(n)=n/2 on even n and(3n+1)/2 on odd n. The mechanism retains one
original canonical rank, every native incoming branch and the complete
cost of a donor. Negative rational shadows and residue cylinders are
exact auxiliary descriptions, never replacements for that integer.

## Complete conditional argument

1. **[GAP1 closed: representation.]** For canonical R=2^i*w with i>=1
   and gcd(w,6)=1, the head R-1 reaches3^i*w-1 after i odd steps.
   Stripping initial even steps and normalizing an odd head's whole
   ternary divisor gives a common future for every positive input and
   some canonical head. The normalization is kappa(a)=2^v3(a)*a/3^v3(a).
2. **[GAP2 closed: consumer.]** Assume every canonical Q<R converges.
   A literal finite merger T^t(R-1)=T^s(Q-1), Q<R, then pays R.
   Strong induction from R=2 proves convergence if a supplier exists
   for every R. No sampled family or density conclusion supplies it.
3. **[GAP3 open: unrestricted supplier.]** The complete native parent
   and incoming grammar of
   [[theory/models_computation/source_elimination/L5273_fiber_parent_first_return/_index|L5273]] and
   [[theory/models_computation/source_elimination/L5274_complete_rank_minimum_grammar/_index|L5274]] reduces
   this to some finite k,b with M_(D_k+b)(P^k(R))<R for each R>2.
   These claims supply the parent dynamics and complete minimum,
   respectively. Convergence supplies rank2 and the consumer supplies
   the converse, so this unrestricted supplier is C-equivalent.
   The proposed tool is a source-dependent incoming-word constructor
   with a cumulative bound against the unchanged original price.
4. **[GAP4 closed as decoder.]** For an incoming word of length ell,
   odd count o and forward carry C meeting at y, decode the whole
   donor rank Q=(2^ell*y+3^o-C)/3^o. Check integrality, positivity,
   all native letters, canonical normalization and strict Q<R.
   Decodability alone gives no occurring successful word.
5. **[GAP5 partial: leaves.]** L10365 pays the negative-offset
   pure-even terminal; L10366 classifies odd power terminals with at
   most three odd letters; L10367 gives only fixed-count finiteness.
   [[theory/models_computation/source_elimination/L10368_unpaid_terminal_unique_pillai_pair/_index|L10368's
   actual unpaid terminal]] defeats a universal second-Pillai-pair
   supplier. The remaining terminal and half-entry complement are open.
6. **[GAP6 conditional: waiting.]** For i>=2 the half entry has
   q=R/2, x=3^i*w-1, z=3^(i-1)*w-1 and x=3z+2. Induction supplies
   the companion's finite remaining first-hit clock. Continuing that
   same preterminal companion consumes its clock. A covered switch to
   q'<q lowers(q,tau); a completed merger instead may use q<Q<R.
   Such a completed payment does not reset an exhausted waiting clock.
7. **[GAP7 open: actual exits.]** Every actual source must pay,
   continue a covered preterminal chart, or make a justified cheaper
   covered switch. A local finite-exit theorem does not bound the
   number or total price of changing centers. All decisions retain the
   original R and the same forced binary future.
8. **[GAP8 open: binary-block survivor.]** The construction currently
   has no exclusion of the ordinary integer survivor in
   [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/binary_block_survivors|GE_bin]]. Its exact native least-lift
   form is an additional necessary target, not a proved weakening or
   a substitute for GAP3.

The three retained results move the tested portion of GAP7:
[[theory/models_computation/source_elimination/L10439_native_waiting_payment/_index|L10439 supplies a literal
payment for an unbounded native waiting family and its unchanged base input]];
[[theory/models_computation/source_elimination/L10440_native_exit_inverse_cost/_index|L10440 gives a complete
finite complement and an all-word even-cost obstruction at its cuts]];
[[theory/models_computation/source_elimination/L10491_constant_shift_shadow_obstruction/_index|L10491 rules
out the fixed-word nearby-head repair]]. Each is author-recorded tier0.
They do not establish all-original coverage or a strictly weaker keystone.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/source_selected_words|source-selected incoming-word construction]]
retains growing positive and signed-carry payers, an all-word reserve
obstruction at the compressed entrance, and an ordinary-anchor cost that
is unbounded even at fixed coarse valuation state. Its explicit contrary
CRT family misses the stated early guard union but has a
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/late_donor_payments|later 180-letter payment]].
The unrestricted original-price supplier keeps GAP7 open. Later
guarded meetings show why local inverse cost need not be paid at
that same cut.


## Complete native inverse blocks and price

At an actual source y put H=y+1, not generally a canonical rank.
The forward shifted rules and their inverses are

    H even: H ->3H/2;       H odd: H ->(H+1)/2.
    inverse E: H ->2H-1;
    inverse O: H ->2H/3, only if3 divides H.

Keep H>=2. The predecessors are respectively positive even and odd.
A final H is canonical exactly when even and3-free; intermediate H
need not be. Thus E^e O^j gives

    B_(e,j)(H)=2^j*(2^e*(H-1)+1)/3^j,
    e>=0, 1<=j<=v3(2^e*(H-1)+1).

Retain every such j, including incomplete odd runs and separate E runs.
L5269 already refutes greedy saturation, and L5272 requires intermediate
siblings. For an inverse prefix write

    H_out=(a*H_start-b)/d, initially(1,0,1).
    E: (a,b,d)->(2a,2b+d,d).
    O: (a,b,d)->(2a,2b,3d).

Set S=d*R-a*H_start+b. Its exact updates, using old d, are

    E: S->2S-d*(R-1);       O: S->2S+d*R.

At a canonical endpoint S>0 means Q<R. This is accounting, not a
monotone potential. The missing construction must produce enough legal
O work across actual cuts to make the final slack positive.

For fixed inverse-E budget e, the evidence's `core.minimum` checks the starting
canonical head, follows the entire finite O chain and places an E
branch at each position with budget e-1. Induction on e proves finite
completeness: a word ends on that chain or has its first E at one of
its positions. An O-only chain cannot be infinite at a positive integer
because H decreases by2/3. A separate queue traversal agrees on all
632 cases H=2..159, e=0..3. No uniform budget follows.

## R1820: the unpaid terminal calibration succeeds

L10368's head1819 reaches y=47942 at head clock46 after the rank512
companion has reached1. Its terminal equation
2^32-3^20=808182895 has only one positive exponent pair. A second
pair is unavailable as a universal repair.

The complete inverse search at every actual source clock46..57 and
E budgets0..8, with no donor supplied, first finds a payment at
clock57, y=5690. Its inverse word and coefficients are

    EEOOOOEOOOOO,
    (a,b,d)=(4096,5664,19683), Q=1184.

The shifted states are

    5691,11381,22761,15174,10116,6744,4496,
    8991,5994,3996,2664,1776,1184.

Head1183 reaches5690 in12 steps, native word OOOOOEOOOOEE. Since
512<1184<1820 this is a completed payment, not a reset of rank512.
Appending inverse EOO recovers the retained donor1052 and its15-letter
forward word. The H168 regression also recovers rank104 via separated
inverse blocks. R28 finds rank16 at original-head clock59, source23,
by inverse O from H24. These calibrate the decoder, not a general
source-dependent word constructor.

## Compressed entrance and unchanged original price

For either retained large original, start at the shifted endpoint
H=3^A-9. The legal inverse word OO(EOO)^((A-2)/2), with A even,
ends at H_0=4*2^N-4, since 3A/2=N+3. This is the full negative-ten
compression; it retains a large even cost rather than erasing it.
Greedy O saturation at that endpoint gives the canonical donor
64*(2^N-1)/81, which exceeds R. The complete inverse search with
additional E budgets0..10 has that same minimum; budgets11..20
have minimum exactly R. Thus it reconstructs the original, without
strict payment. These are finite complete searches at a specified
entrance, not claims about all native incoming words or later cuts.

## Changed donor phases and interrupted compression

First test3^(A+d)-5 for all even d=-128,-126,...,-2. For even
k=A+d, native(OOE)^(k/2) takes head2^(3k/2)-5 to3^k-5.
Canonicalization only lowers the head rank. For d<=-4 the raw rank
is<R; d=-2 has valuation exactly1 and canonical rank
(2^(N+1)-8)/3<R. There was no formal merger through total2687.

Before rejecting this repair, include all phases c=5,7,10 and both
parities of k=A+d, for every d=-128..0, at endpoints3^k-c.
Their compressed native odd heads2^ell-h are

| c | k even: (ell,h) | k odd: (ell,h) |
| --- | --- | --- |
| 5 | (3k/2,5) | ((3k+1)/2,7) |
| 7 | (3k/2,7) | ((3k-1)/2,5) |
| 10 | ((3k-2)/2,5) | ((3k-1)/2,7) |

These follow from complete periods and appropriate final prefixes of
the native reference cycle -5,-7,-10. The positive variable term
retains native positivity. Every hit is checked with the complete
canonical valuation of2^ell-h+1. Only(c,d)=(10,0), the source
itself, formally merged in this panel. Its donor
64*(2^N-1)/81>R is unpaid. This is a phase-complete finite-offset
test, not exclusion of every changed unit, moving offset or later clock.

### Interrupt before reserve exhaustion

For the same EOE original, the complete post-compression search again
returns minimum R from budget11 through20 (95,282 states at20).
Next move the entrance earlier. With m compression blocks left, put
X=2^(N-3m). The actual native endpoint and original are

    H_m=4*9^m*X-4,
    R=(2^(36+3m)*X+17*2^30-4*3^23)/3^23.

For m=1,2,3,4,6,8, search every partial O run and separated E run
at budgets m+12, namely13,14,15,16,18,20. Every minimum is
exactly R; the largest search has25,221 states. Equality of both
rational coefficients is checked. Divisibility uses modular powers
pow(2,N-3m,3*d). For a comparison, the exact difference has form
uX+v; if u!=0 the checked bound N-3m>bit_length(abs(v))+2
makes its sign decisive, otherwise the constant is compared exactly.

These interrupted subtrees reconstruct R but give no strict price.
They do not cover every entrance or budget. The L10439 actual payment itself
shows why a static ancestor search and later actual meetings differ.

## Exact common-parity blocks

Write a compact relation as

    u*z=v*x+c, u=3^max(-e,0), v=3^max(e,0).

At a native source bit p, the donor bit is q=p xor (c mod 2).
If both bits agree, their difference delta=z-x is multiplied by
1/2 or 3/2. Thus for unequal positive integer endpoints the number
of consecutive agreeing bits is exactly r=v2(z-x): each agreeing
step consumes one binary factor, and the next bits differ. This is
a maximal common-parity block, not necessarily a run of one letter.
Its length is an exact integer fact, not a statistical prediction.

At the whole endpoint clock 770 the state is (3,92). Its first blocks,
including the first differing bit, are

| Source word | Clock interval | Relation state before and after | Common length before and after |
| --- | --- | --- | --- |
| OE | 770 to 772 | (3,92) to (4,188) | 1 to 2 |
| EOE | 772 to 775 | (4,188) to (5,152) | 2 to 5 |
| EEOEOE | 775 to 781 | (5,152) to (6,-253) | 5 to 0 |

There are 933 completed such blocks before clock 2687. Let
H=max(u,v,abs(c)). The hoped-for blockwise decrease of source size
and structural height fails on this actual trajectory. At clocks
1043 to 1045 the native word OO sends

    (14,-5249998) -> (13,-5930402),
    x -> (9*x+5)/4,
    H: 5249998 -> 5930402,     r: 1 -> 1.

The covered donor q=2^(A+3) is unchanged, with j_E,N,A as defined in L10440. Hence neither source value nor H
decreases on each induced block, and their coordinatewise increasing
combination with unchanged r cannot give strict descent here. This
does not exclude a signed potential, a charge using e separately, or
a charge that also consumes the companion's remaining first-hit clock.
In particular it is not a barrier to every changing-center argument.

The actual replay uses residues modulo 2^(2687+64). Every reported
valuation is strictly below the remaining precision; both parity bits
are checked against the literal modular trajectories. The scan has
1915 distinct compact states, maximum abs(e)=39, and maximum H bit
length 62. Those are finite observations only.

## Repair by a signed original-price terminal envelope

For u*z=v*x+c, define

    J=(R-1)*v-u+c
     =v*(R-1-x)+u*(z-1).

If the covered companion first reaches z=1 while J>0, then
x<R-1. Stripping initial even steps from x and normalizing its odd
head gives canonical rank at most x+1<R, so the original is paid.
This is a sufficient original-price condition. It is not a necessary
condition for payment by another donor.

The suggested invariant J>0 fails natively on the retained original
R=1820. At original head clock 14 the pair is

    x=3^11-1=177146, z=3^9-1=19682,
    (e,c)=(-2,-8), q=512, J=1802.

Ten paired steps later it is

    x=378350, z=173, (e,c)=(-7,1), J=-367.

At the companion's first 1, after 32 paired steps, it is

    x=47942, z=1, (e,c)=(-10,11107), J=-46123.

All states are literal positive integers. A positive initial envelope
does not survive automatically, even before the waiting clock ends.
The subsequent completed donor of rank 1184 pays this example;
1184>512 is allowed for a completed payment, not for resetting the
old waiting clock. Thus the proper repair must permit a new incoming
word or a justified companion change. Requiring this envelope alone
would discard an already paid original.

## Controls and integrality

For multiplier m and increment c the shifted odd map is
H->(mH+c+2-m)/2. Only3x+1 has zero additive constant. The controls
give(3H-2)/2 and(5H-2)/2, so do not inherit O:H->2H/3 or the
canonical ternary rank without a new derivation. The actual originals
start n=3 mod4 and native OO; both controls start OE there.

For3x-1 the EOO action is(9x-10)/8 with **positive** fixed point10:
10->5->7->10 follows it forever. The plus-three exit proof uses
x+10>0 and finite v2; its minus analogue would have x-10=0.
For5x+1 the final O^r EE absorption identity fails: source5 and
companion1 satisfy x=3z+2 and the source uses OOOOEE, but the
endpoints are52 and3. For3x-1 source11 and companion3 similarly
fail native OEE absorption. These are exact native control checks.

The complete disjoint-from1 control cycles were replayed:

    3x-1: 5,7,10;
    3x-1: 17,25,37,55,82,41,61,91,136,68,34;
    5x+1: 13,33,83,208,104,52,26;
    5x+1: 17,43,108,54,27,68,34.

Generic finite parity coding and inverse trees are not the missing
universal supplier. Each retained payment uses one fixed positive
original, its whole valuations and native bits, finite clocks and a
strict canonical price. Negative rational shadows only compress native
identities. Neither density nor selected lifts replace that original.

## Failure log and next construction

The complete bounded inverse search repairs the loss of intermediate
siblings but can merely return R. Following the actual future pays the
L10439 base original; its uniform waiting fold still leaves arbitrary
native exits. The least EOE representative is fixed as j_E in L10440.
At its clock1192 the pair81z=x+1 makes one contracting eight-letter
return, then takes EEO to81z=x+10 at1203. All eight possible exits of
that return have native positive witnesses, but they are not universal
payments. Rational fixed points320/247 and7/247 explain why integer
finite exit is a local fact.

The coordinatewise block charge and sufficient terminal envelope fail
on actual trajectories above. Constant-shift fixed words fail by L10491.
The complete power square and incoming-word lower bound of L10440
exclude merely enlarging a constant inverse-even budget at the retained
cuts. They do not exclude later cuts, larger original-dependent words,
changed leading coefficients or a cumulative signed construction.

The actual clock1203 chart x=81z-10 has covered donor q=2^(A+3)
and unchanged original R. Its fixed EOE input has the later exact
[[theory/models_computation/source_elimination/L10051_original_priced_word_mergers/_index|L10051 payment at endpoint clock13955]],
with the full word and original price retained. That input is a
calibration, not a remaining convergence target. Beyond the proved
guards, the construction must select a native donor of rank below R,
cover the later preterminal transitions with an actual payment, or
justify a strictly cheaper covered switch. The hard input is native
selection with the original-price bound. No source-free sign, rational
shadow equality, fixed palette or finite-cylinder existence supplies
it. The all-source assembly remains C-equivalent; there is no
independently confirmed strict weakening.

## Reproduction and standing

From the repository root run

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/native_exit/main.py
```

The default runs all exact components, ordinarily below two minutes
with standard-library arithmetic and tools.Checker. Required inputs
are in `evidence/native_exit/assets/native_inputs.json`; local modules
resolve paths from their own location. The groups `waiting`, `exit`,
`nearby`, `repairs`, `calibration` and `ge_bin` can be selected with
`--only`. Producers of intermediate exact tables are rerun within the
selected invocation. Outputs are disposable and ignored. No success
flag substitutes for replay, and all obligations remain active under
Python optimization.

The infinite family, finite-square completeness, all-word even-budget
bound and all-constant-shift cutoff require their recorded proofs as
well as the exact checks. The other panels keep their finite domains.
There is no independent verification, Lean construction, universal
supplier, GE_bin resolution or proof of Collatz here.
