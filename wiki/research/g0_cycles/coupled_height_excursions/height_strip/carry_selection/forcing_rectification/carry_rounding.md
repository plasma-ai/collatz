---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/carry_rounding
desc: "Local ordinary carry marginals lose source labels; full-label rounding has a fractional vertex, while finite edits leave a precise existence gap."
tags: []
sources: []
created: 2026-10-27T14:42:49Z
updated: 2026-10-27T14:42:49Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/carry_rounding

***

The
[[theory/g0_cycles/L7902_ordinary_unit_rectification_supplier/_index|supplier]]
needs one ordinary target from the complete two-traversal source.
Local carry rounding loses source labels, while retaining all labels
restricts a selection to the original cycle. These are exact limits of
the proposed methods, not a refutation of the supplier.

The unit witnesses below are finite paired paths or relaxed cyclic
diagrams, not closed ordinary source cycles. Their calculations use
integers and all upper zero carries. The generic statements are proved
in [[theory/g0_cycles/L7909_binary_window_label_ambiguity/_index|L7909, for binary windows]],
[[theory/g0_cycles/L7910_normalized_source_flow_obstruction/_index|L7910, for normalized flow]],
and [[theory/g0_cycles/L7907_crossing_shift_reconstruction/_index|L7907, for full source reconstruction]].

## Sorted bounds do not supply a fixed point

Write G_d(R)=3R+d low(R), F_i(R)=G_d(R)/2^alpha_i when integral.
For an actual source, L_i=min(P_i,Q_i), B_i=max(P_i,Q_i) are positive
t-periodic integer rows. At every phase,

    F_i(L_i) >= L_(i+1),       F_i(B_i) <= B_(i+1).

This follows because F_i(L_i) and F_i(B_i) are the two unsorted source
outputs, whose minimum and maximum are L_(i+1),B_(i+1). It does not
require order preservation. Every row has a finite upper zero carry.

Proposed implication: these inward inequalities, with ordinary unit
edges, a returned sum and exchanged seam valuations, force a literal
periodic row in the interval, or at least an unrestricted half target.
**False.** Take the following two ordinary unit paths:

    alpha = (2,2,1,1,2),
    P = (124,94,71,107,161,121),
    Q = (65,49,37,56,88,68).

All odd cores, at both ends of every edge, exceed one and are prime to
three. The sum returns to 189. The height is -2 at the initial seam
and +2 at the terminal seam. The two endpoints move strictly inward:
65 < 68 < 121 < 124. Put

    L=(65,49,37,56,88), B=(124,94,71,107,161).

Every displayed periodic inequality holds, including the seam. But
(t,a)=(5,8), D=13, and all 35 positive 5-words of total 8 have nonzero
rho modulo 13. The entire unit half cell is empty, not merely this
interval. The ordinary paths and every final zero carry are replayed.

**Failure point:** source bounds do not make the integer edge map
monotone or fill its missing branches. The missing hypothesis is the
actual exchanged *values*, not just their sums and valuations. This
does not contradict the tested open non-reversal assertion: this pair
retains its order. The repair below keeps more binary information.

## Local binary marginals do not restore the source

For fixed alpha and finite phase bounds, form a probability distribution
mu_i on complete ordinary literal unit edges R -> F_i(R). Each edge
includes its input bits, lowest-bit injection, every carry and the final
zero carry. Require the output distribution at phase i and the input
distribution at i+1 to have equal binary marginals. One can additionally
match the distribution of the lowest occupied bit and all overlapping
windows of r bits. These are finite linear constraints on distributions
of complete valid edges; they are stronger than allowing arbitrary
fractional columns in an adder.

An actual ordinary source supplies the point

    mu_i = (delta_(P_i)+delta_(Q_i))/2.

An integral point of the normalized distribution polytope is a single
ordinary literal periodic row. Thus an appropriate rounding theorem
would supply the target and its full D closure. Positivity, the finite
upper boundary and the low-bit injection are part of the construction.

Here are exact failures of the proposed generic rounding implication.
The first, weak, example has alpha=(2,1,2):

    input pairs      literal unit output pairs
    (6,9)            (5,7)
    (5,7)            (8,11)
    (9,10)           (7,8).

At every phase the unordered bit counts match those of the next input
pair, including the last-to-first seam. The sum trace is ordinary,
S=(15,12,19), H=(1,0,1), and D S_0=sum c_i(1+2^H_i). This basic model
does not retain all source endpoint restrictions: an output has odd core
one and the low-bit distributions do not always match. The strengthened
model below repairs those defects.

The strengthened model requires every input and output odd core to
exceed one and be prime to three; both input and output heights are at
most a-t; at least one input and output row is odd; and the complete
lowest-bit distribution matches at every seam. It still has this unit
counterexample at alpha=(2,2,2,1,1):

    input pairs      literal unit output pairs
    (97,152)         (73,116)
    (65,124)         (49,94)
    (49,94)          (37,71)
    (7,101)          (11,152)
    (11,152)         (17,232).

Its S=(249,189,143,108,163), H=(3,2,1,0,3) are ordinary and periodic
in this marginal sense. Every asserted carry and boundary is finite.
Nonetheless the whole unit cell (5,8) is empty. The two integer rows
cannot be joined as one ordinary source through the marginal seams.

**Standing:** ordinary finite carry feasibility, even with ordinary S,
local ordinary differences and all stated low-bit conditions, does not
imply integral cyclic rounding. This is not a counterexample with joint
ordinary S/U from one closed source. Calling the local differences that
joint U would be the precise invalid step.

## Longer windows and the exact label ambiguity

Matching adjacent bits is not enough. The following example matches
*every overlapping three-bit window*, as well as the strengthened
endpoint conditions above:

    alpha=(2,2,2,1,1)
    input pairs      literal unit output pairs
    (65,164)         (49,124)
    (49,124)         (37,94)
    (37,94)          (28,71)
    (28,71)          (44,107)
    (44,107)         (68,161).

All ordinary pairing is intact until the last seam. There,
(68,161) and (65,164) have the same unordered three-bit windows and
the same lowest bits {1,4}, but are different whole pairs. The values
of S are (229,173,131,99,151), and H=(2,2,1,2,2).

The following block lemma is **proved**, not inferred from the examples.
For two distinct finite binary rows A,B, list the disagreement positions

    d_1 < ... < d_m,       bit_(d_j)(A xor B)=1.

Fix r>=1, and join consecutive positions when d_(j+1)-d_j < r. Let C
be the number of resulting components. Exactly 2^(C-1) unordered pairs
have the same unordered r-bit windows as {A,B}. They are obtained by
independently exchanging the two labels in each component, modulo the
simultaneous exchange of all labels.

Proof. A one-bit marginal fixes agreement bits and the set of
disagreement bits. A window containing two disagreement positions fixes
their relative labels. Consecutive disagreements at distance less than r
share such a window and propagate the label through a component. If the
distance is at least r, no r-window contains positions on both sides,
so the two component labels can be exchanged independently. These are
all possibilities. Finite upper zero bits are agreement bits and do not
connect different components. This proves the count and the construction.

Thus one may restore the whole unordered pair by taking

    r > max_j(d_(j+1)-d_j),

or by matching the joint two-bit distribution of one disagreement
anchor with every other bit. For the displayed seam,

    65 xor 164 = 229, disagreements = {0,2,5,6,7}.

At width three the components are {0,2} and {5,6,7}; exchanging just the
first produces {68,161}. Width four joins them. In particular, longer
windows are a real repair of this counterexample, not a universal
exclusion theorem at width four. No claim is made that every fixed
window length fails, or that a universal length suffices.

A complete finite enumeration is available in the stated class. If every
source height is at most K=a-t, then the ordinary sum trace gives

    S_i <= floor((1+2^K) rho(rot_i(alpha))/D).

For alpha=(2,2,2,1,1), these five bounds are
(452,341,258,195,298). They include every pair in the strengthened
marginal class: no extra starting-value cutoff is used. Enumerating
all ordinary unit edges and matching the stated seams gives:

| window r | closed five-step unordered pair walks |
|---:|---:|
| 1 | 14 |
| 2 | 1 |
| 3 | 1 |
| 4 | 0 |

The phase vertex counts are (3463,1922,1046,1275,3120). The r=2 and r=3
walk is the displayed example. This table concerns this alpha and
these hypotheses only. The exact elementary replay is independent of
the SMT solver used to discover the witnesses. The block lemma was
also checked on all unordered pairs through seven bits (72049 pair
and window cases), without using that finite test as its proof.

## Restoring the full trace

The three-bit example has coherent finite path labels

    P=(65,49,37,28,44,68),
    Q=(164,124,94,71,107,161),
    h=(2,2,1,-2,-2,-2).

Its exchanged endpoint valuations reconstruct the positive 10-word

    e=(2,2,4,1,1,2,1,1,1,1),     (t,a)=(5,8).

The resulting *closed rational* unit source has the same ordinary S,
but

    D=13, M=499, g=-249,
    U_0=-249/499,
    P_0=57011/499, Q_0=57260/499.

In the original ordinary finite paths U_0=-99 and U_t=-93. They obey

    g=3^t U_0-2^a U_t,
    M U_0-g=2^a(U_0+U_t)=-49152,

not the antiperiodic source equation M U_0=g. The missing term is
exactly the unclosed value seam. Multiplication by 499 gives a primitive
positive changing-height source at forcing 499, whose entire same-forcing
half cell remains empty since 499 is prime to D=13. This is a diagnostic
of the local-rounding failure, not a new unit source.

More generally, for a legal signed height profile h with its exchanged
seam, reconstruct e and the rational source. If F/D and g/M are both
ordinary integers, then they have the same parity: F and g have the
same parity and D,M are odd. Thus P_0=(F/D+g/M)/2 is integral. The
source odd value x_0=P_0/2^ell_0 has both a dyadic denominator and an
odd denominator dividing DM, hence is integral. The positive-word
affine reconstruction then gives the entire ordinary unit source.
Conversely an ordinary source gives those two integer traces.

**Standing:** full joint trace restoration on a legal profile is proved
equivalent to the ordinary-source input. It repairs the bogus finite
pair, but is not a new weaker target-supplying lemma. The transfer from
that source to an integer half flow is still the hard step.

## Full source support has a fractional vertex

The strongest correlation repair records entire ordinary rows. For a
given source box, form the finite directed phase graph with vertices
(i,R), 0<R<S_i, and an edge

    (i,R) -> (i+1 mod t, G_1(R)/2^alpha_i)

exactly when the next value is ordinary and inside the next box. All
binary columns, including the zero upper boundary, are part of each
edge. An integral normalized circulation selecting one row per phase
is the desired box target.

An actual primitive source supplies a simple directed 2t-cycle in this
graph. Its two rows at each phase are distinct: equality would identify
two odd values of the primitive source. Put weight 1/2 on each of its
2t edges and zero elsewhere. This is a normalized circulation with one
unit of flow through every phase.

**Proved conditional obstruction:** this point is a fractional vertex,
and has no integral point in its source support face. Conservation along
the simple cycle forces all 2t edge weights to be equal. Phase-zero
normalization says w_0+w_t=1, so each is 1/2. The other edges are fixed
to zero on this face, making the point unique there. Equivalently, the
2t-1 consecutive conservation equations together with that normalization
have a square minor of absolute determinant two: eliminate the
conservation equations and the remaining equation is 2w=1.

Therefore ordinary circulation integrality is not the required theorem.
Adding the phase normalization destroys the relevant integrality even
for exactly the hypothesized source. Preserving all anchored two-bit
correlations similarly restricts a selected row to P_i or Q_i. Literal
determinism then follows that source for a full 2t traversal, not t.
Every t-cycle target must use a different cycle of the deterministic
phase graph; it cannot be reached by rerouting ordinary edges inside
the source cycle. This obstruction is not special to multiplier three
or positive forcing, and proves no exclusion of the unit source.

The limitation is to rounding in the source face or to an integrality
claim for the normalized circulation polytope. It does not prohibit
changing agreement bits, introducing other rows, or using arithmetic
information to select a cycle elsewhere in the graph. This is why the
next repair changes the finite carry diagram itself.

## Finite edits outside the source support

The repair explicitly allows new bits and new local adder transitions.
For a positive ordinary candidate R define its source agreement cost:

    A(R) = # {(i,k): bit_k(P_i)=bit_k(Q_i) != bit_k(R_i)}.

At every column also retain the full tuple

    (input bit, previous input bit, whether a lower one has been seen,
     lowest-bit marker, forcing bit, incoming carry, output bit,
     outgoing carry).

Let C(R) count columns where the target tuple equals neither source
tuple. Compare tuples through a common terminal zero column. Additional
high bits are allowed. Both costs use the actual P and Q, rather than
only their sum. They quantify how far a proposed literal rectification
leaves the convex source face.

Explicit partial operation: enumerate canonical target words, solve
every cyclic equation, retain positive ordinary rows with full D
divisibility, and minimize (A,C,R_0). A variant restricts R_i<S_i. This
is a finite construction when a target exists; no nonemptiness theorem
is asserted. With K=a-t the canonical height bound q<=K and

    R_i <= d_* 2^K rho(rot_i(alpha))/D

give finite ranges even outside the source box. For each row the input,
shifted output and injection need no bits at or above
bit_length((d_*+3)R_i)+1; the replay uses an extra zero column as well.

The tests solve all positive target words in the four small fixtures.
The columns below count canonical ordinary words, not just searches
inside an imposed source interval.

| source forcing | words | unit targets | targets at source forcing | such targets in R<S | least A | C at a least-A choice |
|---:|---:|---:|---:|---:|---:|---:|
| 59 | 6 | 0 | 0 | 0 | — | — |
| 2741 | 12870 | 0 | 0 | 0 | — | — |
| 5063 | 462 | 0 | 14 | 7 | 22 | 63 |
| 2617 | 3003 | 0 | 504 | 337 | 16 | 75 |

The minimizing choices lie inside the source box, so these minimum A
values apply both with and without that restriction among canonical
targets. C is minimized after A; it is not asserted to be the separate
unconditional minimum of C. The absence of unit targets here does not
refute rectification from an ordinary unit source: every fixture has
different forcing, and its unit-scaled pair is not ordinary.

For forcing 5063 the least-edit choice is

    q=(1,1,1,0,0,0,1), v=(1,1,1,1,1,4,3),
    R=(13298,25010,42578,34465,54229,83875,32086),
    E^P=(1024,1536,2304,1728,2592,3888,1458,-719),
    k=Q_0-R_0=719, I=Dk=1372571.

Its phase agreement costs are (1,3,3,6,3,5,1). In particular the source
agreement restriction cannot be repaired by only one changed agreement
bit at each phase on this control within the canonical target class. The extra upper target bit remains
necessary at the known phase R_3=34465>P_3,Q_3.

For forcing 2617 the least-edit choice is

    q=(0,0,0,0,0,3,2,2,0), v=(3,1,1,2,4,1,1,1,1),
    R=(37397,14351,22835,35561,27325,42296,36956,60668,24059),
    E^P=(-768,-288,-432,-648,-486,-729,4033,9975,4722,7083),
    k=-7083, I=Dk=-92681055.

The negative quotient is allowed; the required condition is a nonzero
full D charge, not its positivity. This target is an interior height
choice, with q_i outside {0,H_i} at phases 5,6,7. No exact-zero switch
is used. All boundary targets encountered by the census are checked
with both endpoints of every internal switch interval and the seam.

Every ordinary target has its literal edges, finite terminal carry,
exact valuations, full D identity, signed correction equation and
twisted E^P seam checked. Original primitive odd and shortcut ranks
strictly decrease, and no odd source value is shared. The known
forcing-125/251 controls still have ordinary unit-scaled U but
nonordinary S and P/Q; they cannot supply the pair of finite ordinary
unit diagrams. Their actual changed-forcing diagrams are checked at
all edges and through their upper zero boundaries.

**Open point after this repair:** no theorem bounds or supplies the
necessary agreement/correlation edits from an actual ordinary unit
source. Minimizing an edit cost is source-dependent, but does not make
feasibility itself joint: if arbitrary edits are allowed, the condition
is still D|N(q), or box nonemptiness in the restricted variant. The
unrestricted joint supplier remains the primary open problem. A
construction must use the ordinary two-traversal source to force the
existence of another, one-traversal cycle, while permitting the global
bit changes that the finite tests require.


## Controls and evidence

Negative 3x+1 cycles through -1,-5,-17, positive 3x-1 cycles through
5,17 and positive 5x+1 cycles through 13,17 were reconstructed again.
Their primitive (odd period, exponent total) are respectively
(1,1),(2,3),(7,11); (2,3),(7,11); (3,7),(3,7). They lack the exact
even-even primitive antecedent, and the negative ones also lack
positivity. This remains a scope check. The block-correlation and
normalized-flow arguments are generic restricted-method results,
not unit distinctions and not proofs of the supplier.


The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence/_index|elementary evidence]]
reconstructs every ordinary edge and retained witness, all finite
marginal counts and every canonical target in the four stated cells.
It does not depend on a discovery solver or a cached success record.

The next mathematical obligation is to force a nonzero full-D
correction from the actual ordinary unit source while permitting
agreement-bit and correlation changes. Minimizing their cost supplies
no nonemptiness proof. This remains an open link, with the exact scope
and controls retained for further attempts.
