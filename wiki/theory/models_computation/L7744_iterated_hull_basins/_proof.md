---
name: theory/models_computation/L7744_iterated_hull_basins/_proof
title: "Finite hull composition and its exact layer obstruction: proof"
desc: "Finite source-preserving closure, exact phase caps and an all-depth positive counterexample family."
tags: []
sources: []
created: "2026-10-28T09:30:00Z"
updated: "2026-10-28T09:30:00Z"
---

# Finite hull composition and its exact layer obstruction: proof

***

The subsystem is g(A)=(81A+65)/64 for A=15 mod64 and h(A)=A/2
for even positive A, with native boundary 4A. H=gggh and J=ggggh.
An odd top not enabling g is a raw exit, not native absorption at one.
The language L and its total actual-prefix parser are supplied by L7743.
All source operations below retain the same ordinary integer and every
literal guard. Formal periodic words are used only to delimit finite
prefixes; no positive execution of a formal infinite period is assumed.

## Basin and rank construction

Let B_0 be the AP raw-exit basin of L7741, implemented by `ap_grammar.clock`
over `closed_clock(_,4)` in the pattern-budget evidence and put

    B_(k+1) = E_L(B_k),   k>=0,

where L is the full macro factor language just proved source-finite.
Each E_L first strips leading halvings and then takes the maximal actual
L prefix. It admits a source exactly when that prefix's endpoint lies in
the old basin; sources already in the old basin are retained. The empty
prefix is allowed. Its clock is the number of stripped halvings plus the
prefix length plus the old basin's clock at the endpoint.
Every endpoint and every divisibility guard remains that of
the original positive integer. No new CRT source is selected at a cut.

The properties of B_0 used below are those established at author standing
in L7741, using the compressed constructor of L7735. For each specified
finite k, B_k is decidable, forward closed and closed under all incoming
halvings; for k>=1 it contains B_(k-1). Its clock is
the actual remaining macro time to a raw exit. In particular clocks
chosen by different decompositions agree wherever both exist.

Proof: the source-finite hull bound terminates every one-layer prefix
parser. There are only k such parsers on a recursive branch. The empty
prefix gives inclusion of the old basin. If an earlier point on the
maximal prefix is in B_k, its endpoint is too, by forward closure; the
converse is supplied by the full prefix itself. Factoriality permits
removal of an initial letter. If stripping halvings passes the selected
basin entry, forward closure covers those remaining halvings instead.
This proves forward closure and incoming-halving closure by induction.
The sum of actual segment lengths and the tail clock is the actual exit
time, so it drops exactly one on every admitted edge.

Let R_base be the checkpoint rank of L7732. Set rho_k(A)=(0,tau(A))
on B_k and rho_k(A)=R_base(A) otherwise.
Each is a strict well-founded natural-pair comparison. It preserves all
previously paid edges. The only apparent crossing problem is a previously
paid source outside the larger basin whose target enters it. Such a source
has positive first coordinate: an old paid source with first coordinate
zero has a one-phase raw exit and already lies in B_0. Its new target has
first coordinate zero, so that crossing is paid. This also preserves every
incoming halving. The existing native phase lift applies to included g
blocks; a raw exit still requires subsequent native work.

## Exact composition witnesses

`research/models_computation/automatic_order_compatibility/hull_compatibility/evidence/util/hull_layers.py` implements the construction.
The exact source, endpoint and word fixtures are retained in its evidence
assets and replayed by the owning entry point.

The full eight-token H/J cube gives 256 positive sources and 9,216 actual
macro edges. At each edge, B_1 agrees with the original hull constructor,
admitted clocks drop by one, and adding a layer preserves earlier paid
edges. There are 10,752 additional incoming-multiple checks. This small
cube alone finds no new B_2 source and is not evidence of strict enlargement.

The strict enlargement instead uses two length-32 Thue-Morse code factors
stitched at their actual arithmetic boundary. For all sixteen cursor pairs
from {0,1,7,11} squared, the one constructed source executes the entire
576-macro-step word. Fifteen sources lie outside B_1 and inside B_2; their
clocks are 576. Checks include the cut itself, both adjacent states, and
incoming multiples 2,8,2048. All underlying native steps are replayed.

Sixty-four further sources use six arbitrary phases with g lengths 1..8
and h lengths 1..7. Of their 3,283 edges, the AP, one-hull and two-hull
comparisons respectively pay 3,250, 3,276 and 3,283. Earlier payments and
all encountered halvings survive. These are finite checks, not global
coverage claims for arbitrary phase parameters.

For R=J H J^2 H J^4 H, the same-source witnesses for R^m have:

    m                    1    2    5    10    20
    exact macro clock   47   94  235   470   940
    least hull layers    0    0    6    16    36

Thus the one-layer uncovered R^5 witness is repaired by six layers. The
R^10 witness defeats that fixed repair. The following argument extends
this finite failure to every fixed layer count without extrapolating from
the table.

## Failure at every fixed layer depth

**Exact scope:** this specified base and finite closure operation. This does not exclude other selectors or comparisons.

There are 47 phases of the periodic macro word R. Exact language checks
at every phase give maximal hull prefix length at most 39 and maximal AP
grammar prefix length at most 69. The complete table and executable
membership checks are retained in the JSON and script. These finite
checks exhaust all starts of R^infinity; membership in L is the exact
finite substitution test, not a bounded sample of possible cursors.

The following bound on the base's arithmetic inspection also holds.
Along R^infinity, all complete phases are H or J with one final h;
consecutive J runs have at most four J blocks. Every compressed chunk
from an arbitrary macro phase has length at most 20. An initial partial
J can become an H-shaped run and join the next H, but this is at most
eight moves, still below 20. A chunk cannot pass a phase whose g length
changes: the first incompatible g/h guard fails. An initial halving
contributes at most one move, and an uncompressed phase at most five.

Consequently a successful `basic_clock(_,4)` inspects at most 1+4*20=81
macro moves. The additional branch of `closed_clock(_,4)` inspects at
most 1+5+20+(1+3*20)=87. The AP parser followed by that tail inspects at
most 1+69+87=157. Thus, conservatively, if the next 160 moves of one
actual source follow R^infinity, its B_0 test cannot reach a raw exit.
This is a bound on the actual constructor, not a bound on that source's
eventual trajectory.

One hull layer strips at most one h and consumes at most 39 additional
moves on this same periodic word. Therefore, for any prescribed k, a
source whose next more than 160+40k moves follow R^infinity is outside
B_k. Choose

    m = floor((160+40k+2)/47)+1

and use the existing literal terminal-source construction for R^m. This
is one ordinary positive integer, with every native guard retained and
a final raw exit. Both its source A and first successor g(A) have more
than 160+40k moves of this prescribed period remaining. Both are outside
B_k. Their old checkpoint ranks are (0,0): the first J phase is expanding,
and after its first g the remaining H-shaped phase is also expanding,
both with positive offset and an enabled endpoint. Hence the k-layer
comparison assigns (0,0)->(0,0), an unpaid required edge.

The code replays this family at k=0,1,2,6,20, including all native moves.
The parameter k selects a finite counterexample for that specified
comparison; it never pumps an infinite path from a fixed integer.

## Union, remaining input and controls

**Open:** a total source-selected number of hull layers sufficient for
every source, or another invariant that pays the changes. The fixed
layer obstruction leaves such source-dependent selection untouched.

For this closure scheme the union over all finite k is exactly the
raw-exit termination basin. One inclusion holds because every admission
carries an actual finite exit clock. For the reverse inclusion, L contains
both one-letter words g,h. At every non-exit source a nonempty actual
prefix is consumed (after the finitely many initial halvings). A finite
raw-exit history therefore enters B_0 after finitely many layers. This
proves equality of the sets, not a terminating algorithm for membership
in their union. A total covering layer bound would already establish
SubC(U); this has not been confirmed as a strictly weaker keystone of C.

The analytic hull argument uses 3^140<2^264 and the literal positive
ternary affine data. Its signed ternary analogue has the same analytic
inequality, while the quinary pair fails this sufficient estimate. The
finite-basin closure reasoning itself is general and makes no claim to
exclude either control's cycles. For example the signed native cycle
passes through 136=4*34 ->68=4*17, where A=17 is a raw exit for its literal
g_-(A)=(81A-65)/64 (guard A=49 mod64). The quinary native cycle passes
through 208=4*52 ->104=4*26 ->52=4*13, where A=13 is a raw exit for
g_5(A)=(625A+203)/64 (guard A=5 mod64). Continuing the native map closes
the known cycles. Thus raw-exit payment does not silently absorb them.
The full literal cycles are retained in `research/models_computation/automatic_order_compatibility/hull_compatibility/evidence/assets/diagnostics.json`
and replayed by `probe.py`.

The all-native-edge gluing and a finite synchronous presentation remain
open independently of this partial basin extension. No comparison here
has been shown to satisfy the requested automatic comb certificate.
