---
name: research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/reset_graphs
desc: "Finite source bands admit local resets of at most one dyadic unit; their literal flow and exit terms retain the unresolved ordinary minimum supplier."
tags: []
sources: []
created: 2026-10-29T03:56:00Z
updated: 2026-10-29T03:56:00Z
---

# research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/reset_graphs

***

For an actual odd native source x_i>c>0 choose s=2^J and vertices
s*x_i<=U<2s*x_i whose odd part y exceeds c. Compute the actual odd
successor y' and, when c<y'<2s*x_(i+1), take its unique representative
U'=2^h' y' in the next band. The
[[theory/g0_cycles/L10820_unit_reset_cycle_graph/_index|unit-reset
theorem]] proves

    2^(e_i+nu)U'=3U+c2^h,
    a=e_i+nu+h'-h>=1,        nu in {-1,0,1}.

The graph is constructed from the source and integer intervals; a target
word is not a selection input. A cycle has lK rows and total
lA+sum nu. Its integer seam pays the entire resulting determinant.
The graph family represents every available target wholly above c at
some scale, but the original source alone may be the only such target.

## Exact changed-density first test

At J=0 the native 187 source from the fixed-density counterexample gives
21372 vertices, 16713 edges and 1530 vertices below its minimum.
There are five cycles, two with smaller minimum. The source-first graph
finds the 19 cycle with 51 presented rows and total 85, against source
total 81 on those rows. The net reset is 4. It also finds the 23 cycle.
There are 134 exits at the nontriviality guard and 4525 upper-band exits.

The native 19 source gives 90 vertices, 58 edges and 18 vertices below
its minimum. Its five cycles have no strict minimum decrease, respecting
the all-period terminal control. These counts concern the complete J=0
graphs, not a chosen subset of vertices.

The 54-row native target retained in the fixed-clock construction fits
the reset graph at J=4, with net reset zero and minimum 10375<27095.
Only this explicit larger-band witness is replayed; the complete J=4
graph is not enumerated.

## Exact circulation and its obstruction

For a circulation of common phase mass n, let Q_i sum its U values,
P_i sum its 2^h values and R_i sum (2^nu-1)U' on edges out of i,
each with its flow weight. Then

    2^e_i(Q_(i+1)+R_i)-3Q_i=cP_i,
    L_e(Q-nx)=c(P-n)-2^e R.

For the 51-row native 19 target, R is nonzero and every Q_i-187P_i is
negative. Omitting R would discard the successful density change.
Negative Q_i-mP_i on an actual circulation forces a smaller represented
state, but a nonnegative moment does not exclude one, and solving these
moment equations alone does not construct a flow.

On any finite partial deterministic graph, absence of a cycle through
the strict set is exactly the existence of a nonnegative integer Phi with
Phi(v)-Phi(Fv)=1_(y<m) and zero exit potential. The general proof is
included in the theorem. Any ordinary existence argument must use the
complete source to contradict this potential for some J or directly
supply a circulation of positive strict mass.

At J=0 the ordinary binary exits have a particularly exact form. A
source-one row has no upper exit. A source-two row exits above the
next band exactly when y>=x_i and the actual target exponent is one.
The lower exit is the actual base y'=1, equivalently 3y+1 is a power
of two. Comparing (3y+1)/2^a with 2(3x_i+1)/2^e_i proves these facts;
the evidence checks all odd source rows 3 through 511 and all allowed y.

**Remaining gap.** At c=1, force strict flow from all the original closed
integer rows while accounting for both base-basin and upper-band exits.
The tests do not refute this supplier and do not prove it. A balance
argument needs a source-dependent reason that all strict vertices cannot
escape or enter a bad-free cycle. Counting vertices, retaining only the
zero-reset moment, or forgetting the source bands gives no such reason.
Without the bands, dyadic normalization simply recovers the original odd
map. The proposed tool acts on an equivalent form of cycle exclusion;
no strictly weaker classification is established.
