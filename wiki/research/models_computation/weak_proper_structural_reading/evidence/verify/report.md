---
name: research/models_computation/weak_proper_structural_reading/evidence/verify/report
desc: "Conditional support for the new structural steps of L5302 and L5303, with explicit dependency interfaces and independent sparse tests."
tags: []
sources: []
created: 2026-10-26T17:58:15Z
updated: 2026-10-26T17:58:15Z
---

# research/models_computation/weak_proper_structural_reading/evidence/verify/report

***

## Answer and exact scope

**The new structural implications in both subjects are supported, conditional
on the L1201 interfaces stated below.** No counterexample satisfying those
hypotheses was found. The simultaneous rational max-plus recurrence and both
min-plus comparison directions can be reconstructed in every fixed finite
dimension. Their constants may depend on the automaton and dimension; no
dimension-independent bounds or effective size bounds are asserted.

This is a focused adversarial structural reading, examined on 2026-10-26 UTC.
It is not a whole-statement verification warrant, a grade, or an examination of
Collatz boundedness. It does not promote the subjects or certify the assumed
L1201 premises. The class exclusions remain conditional.

The deciding tests were a common-return construction for two coupled sparse
components with an extra finite phase, and min-plus products whose optimizing
paths cannot be concatenated. The first requires two opposing displacement
vectors to balance. The second distinguishes an invalid sum of independently
minimal costs from the valid bounds using every surviving endpoint pair.

## Subject and independence

The reviewer worked in a fresh context, separate from construction of the
subjects. No author's notebook, private mathematical explanation, later
construction, or sibling verdict was used. The commission supplied the frozen
source paths, the structural questions, the failed shortcuts to avoid, and the
conditional status of L1201. Full source cards were included as commissioned;
their author-recorded standing was visible. No tier review is claimed.

The source paths are mapped to retained text in
[the subject manifest](../assets/examined_2026_10_26/manifest.json). These
snapshots identify the subject even when the original source paths are absent
or later changed. The snapshot files carry a `.txt` extension so that wiki and
code formatters do not rewrite the examined text.

Reading depth was as follows:

| Subject | Material checked | Limit |
| --- | --- | --- |
| L5302 rational max-plus obstruction | Statement, all proof sections, nonnegative specialization, evidence description and both executable source files | General implication reconstructed conditional on the interface ledger below |
| L5303 real min-plus obstruction | Statement, all proof sections, evidence description and both executable source files | General implication reconstructed conditional on the interface ledger below |
| L5300 weak properness consumer | Canonical words, rules, scalar weakness and uniform properness definitions; consumer and control discussion read | Definitions and literal integer simulation used; no separate whole-claim verdict |
| L1201 sparse arctic obstruction | Sections B--F read to identify exact support, rate, digit and matching interfaces | Those interfaces are assumptions here; their supplied upstream proofs were not independently verified |
| Failure log | Only the signed zero-rate and real normalized-control paragraphs, read after the structural tests | No general literature or subsequent construction intake |

Displaying the L1201 proof file also displayed its Sections A and G. Those
sections, its rule-removal conclusion, and its external literature reference
are not premises of this report. A narrow search displayed adjacent research
navigation and the beginning of a cancellation-series reference; neither was
used. The independent tests and reasoning do not depend on these incidental
lines.

## Common definitions

A binary word `w` is the part of the ordinary positive-integer expansion below
the actual leading 1. Every word is admissible and denotes one positive
integer. For either semiring, a value has the form `u M_w c`, with finitely
many states, fixed boundary vectors, and the appropriate infinity for absent
edges. A finite value on every word means at least one accepting path for
every word.

Uniform properness means that the minimum of the real scalar over all words
of length `n` tends to positive infinity. Weakness means
`V(b(Tx)) <= V(b(x))` for every positive integer `x >= 2`. Literal weakness on
the eleven canonical rewrite rules implies this scalar condition by the
finite simulation read in L5300. It is the scalar condition that is used.

L5302 allows rational finite digit weights and arbitrary fixed real finite
boundary weights, with absent entries equal to minus infinity. L5303 allows
arbitrary real finite digit and boundary weights, with absent entries equal
to plus infinity. No claim about a mixed, lexicographic, nonlinear, or other
representation class is made.

## Conditional interface ledger

The following are the exact upstream mathematical inputs. Calling them
assumptions is substantive: this report does not establish their antecedents.

| Interface | L1201 location | Specialization consumed |
| --- | --- | --- |
| S: support transport | C, and its uses in E | A global minimal-ideal idempotent `E`, represented by a nonempty marker `e`; reflexive row classes; the group action of `E M E`; permutation transport of occupied classes within their support SCCs; and preservation of a surviving later endpoint in the transported row |
| R: component rate | C1, with the elementary upper-rate consequence | For each strongly connected component killed by no word, all finite restricted product entries have one common per-letter rate on uniform binary words, with arbitrarily small exceptional probability; maximum-entry expectations approach that rate |
| W: starting digit windows | D and the starting-family part of F | For every fixed window size and prescribed finite macroscopic partition, the starting Terras and free-bit portions have the required window frequencies with high probability; the fixed initial and exceptional pieces have negligible or bounded total length |
| P: actual integral segments | B | Parity words from the specified finite block family give one literal finite trajectory from `x0` to `x1`, with positive integral intermediate values and no exceptional boundary step; the binary length expands by at least `k/256` |
| F: support matching and ending digits | F | Fixed top and suffix data, terminal reachable support states, alignment, and a start-configuration event of probability at least a fixed `c > 0`; the ending support is terminal, and its two long digit pieces have the stated uniform or nearly uniform marginal laws |
| Q: simultaneous selection and scales | B, D, F | The start event, digit-good events and expansion occur for the same endpoints of the same finite trajectory; bad probabilities can total less than `c`; endpoint lengths are at most `50k + C_epsilon` and the starting length tends to infinity |
| X: max-plus scalar comparisons | E, F; L5302 only | Starting upper and ending lower estimates use the exit maximum at the appropriate final marker, with fixed real boundary costs absorbed into constants |

For Q, divergence of the starting length is not implied just by the displayed
length expansion and upper bound. It follows from the actual family in B:
`m >= 8k` and `t >= 2^m`, so `x0 = r + 2^m t >= 2^(2m)`. This supplies the
long starting words needed in L5302's negative-rate case.

F must retain the ability to take the minimum over **all reachable terminal
support states** for the fixed common suffix. The same finite matching proof
applies to the numerical exit minimum used in L5303; the aligning-word and
positive-density statements involve supports, not max-plus optimization.

The rate input R is initially nonnegative and integer-valued. A fixed shift
and scaling transfer it to rational signed max-plus weights. Fixed-support
approximations transfer it to real weights: changing every finite edge by at
most `eta` changes every finite word-product entry by at most `eta |w|`.
The limiting rates are therefore Cauchy and inherit the required inequalities.
No approximation of a weak interpretation is asserted to preserve weakness.

L5303 does **not** consume X after negation. Its scalar upper and lower
comparisons are reconstructed below. Neither subject uses L1201 Section G,
strict decreases, or positive frequencies of individual removed rules.

## L5302: reconstruction

### Minimal marker and finite normalized controls

Restriction of a support product to an SCC is a homomorphism: a path whose
endpoints lie in that SCC cannot leave it and return. The image of the global
minimal ideal is the minimal ideal of the restricted image. Consequently
`E_C` is a minimal idempotent in every retained nonkilling component; in a
killable component it is zero.

In a strongly connected nonkilling component, the reflexive classes of
`E_C` are an antichain and the local group permutes them transitively, by S.
Every nonempty row is one reflexive row `beta_i`, and the distinct `beta_i`
are disjoint. Here is the additional argument needed beyond merely naming
the antichain. If a row contained two classes, reach its source from a
reflexive point by a word. Sandwiching this word by `E_C` would send a group
row to two classes, contradicting its permutation action. If two different
rows shared a state, follow a path from that state to a reflexive point;
the sandwiched word would send both classes to the same class, also impossible.

Let `H_C` be the integer matrix of the marker and let `B_C` be the greatest
spread in a nonempty row of `H_C`. Start a separate auxiliary row on each
`beta_i`. After any word followed by the marker, its support is one
`beta_j`. Every contributing row of `H_C` has that same support, since the
rows are disjoint and their union is `beta_j`. Taking a weighted maximum
of rows of spread at most `B_C` again has spread at most `B_C`: compare the
same contributing row at either of two coordinates before taking maxima.

Subtract the row maximum. All finite entries are then integers in
`[-B_C,0]`. There are finitely many possible supports and normalized rows.
Track every initial class in every retained component, together with the
global occupied-class phase. This is a finite **joint** control, with one
additive integer height per tracked row. The auxiliary rows need not equal
the real boundary row. Bounds on the resulting internal product entries
later absorb all fixed boundary weights.

### Returns, rates, and rational balancing

Sample the fair binary input at occurrences of the marker in aligned blocks
of its length. The inter-marker words are iid, end in the marker, and have
a geometric length tail. They drive a finite Markov chain on the joint
control. The supported phase updates are permutations with probabilities
independent of the current control state. The projection of a closed
recurrent class is closed under each such permutation, hence under their
finite generated group. It therefore contains the original phase in the
reachable orbit. Choose a recurrent state `Y` with that phase, reached by a
fixed finite prefix.

First-return excursions to `Y` are iid. Their letter lengths have finite
mean: return time in sampled transitions has finite mean, and conditional
mean waiting length for the next marker is the same finite number at each
transition. Heights have bounded absolute increment per letter, plus bounded
normalization costs, so the return displacement vector is integrable.

There is no application of a uniform-word rate theorem directly to a rare
return event. Instead, first obtain the almost-sure rate on the iid input.
For a fixed block length `H`, the strong law, maximum-entry subadditivity,
and minimum-finite-entry superadditivity bound the limsup and liminf by the
corresponding expected block weights divided by `H`. Linear weight bounds
and R give convergence of these expectations to the common rate as `H`
increases. Boundary remainders have bounded length. A tracked surviving row
is squeezed between these entry bounds up to fixed constants. The renewal
strong law now gives, for each tracked coordinate in component `C`,

    E Z_i = lambda_C E T.

If every retained `lambda_C <= 0`, the vector on the right is coordinatewise
nonpositive. For completeness, an integrable finite-dimensional random
vector has its mean in the convex hull of its support, not just its closure.
If its mean lies on a supporting hyperplane of the closed hull, the
nonnegative separating functional has expectation zero and vanishes on the
support. Restrict to that lower-dimensional affine space and repeat. In the
remaining space the mean is in the relative interior, which is shared by a
convex set and its closure. A finite convex representation follows.

Thus finitely many actual return words have a real convex combination of
displacements that is coordinatewise nonpositive. The constraints have
integer coefficients, so a nonempty rational polyhedron supplies a rational
feasible combination. Clearing denominators yields nonnegative integer
multiplicities, not all zero. Concatenating those return words gives a
nonempty common period `p`. Every constituent returns the whole normalized
control and phase to `Y`, so displacements add exactly in any chosen order.
This justifies simultaneous balancing; separate per-component choices would
not suffice.

### Internal bounds and the final exit

For each row at `Y`, one has `v_i M_p = g_i + v_i` with `g_i <= 0`. Iteration
bounds `v_i M_p^k` above by `v_i`. A unit row at a state of its support is
bounded by an additive translate of `v_i`, giving a uniform upper bound on
all finite entries starting there. An arbitrary internal sojourn in the
periodic word reaches a marker within one period. If it survives that
marker, it ends in one of the class supports. Remove bounded initial and
final pieces; the remaining complete periods have the preceding uniform
entry bound. This also handles starts outside the reflexive supports.

To use this recurrence, scale rational digit weights to integers and add a
single integer `K` to each finite digit weight. For a fixed word this adds
exactly `K |w|` to every accepting path and shifts every component and exit
rate by `K`. Apply X to the shifted nonnegative matrices and subtract this
known length term. The shifted value is never asserted to be weak.

Minimize the signed exit maximum over F's reachable terminal states and call
it `alpha`. Exit sets are nonempty by finiteness of every canonical value.
The matched actual endpoints satisfy the upper and lower comparisons of
L5302 Section 6. Weakness of the original value contradicts `alpha > 0`
after choosing the error sufficiently small and then taking `k` large.
If `alpha < 0`, the starting upper bound contradicts properness because Q
gives starting lengths tending to infinity. Therefore `alpha = 0`.

Start the recurrence construction at the occupied configuration immediately
after its final marker. Include every nonkilling component with
`lambda_C <= 0` and track that particular global phase. After a fixed prefix
the common period returns the phase; append the same fixed exit suffix `z`.

Take **any** accepting path on this periodic family. An SCC sojourn that
spans a marker cannot be in a killable component. At that marker it factors
through an occupied reflexive class in its SCC. Transport this class to the
final marker by S. The row still contains an endpoint that can exit through
`z`, because the original path witnesses that continuation. Its rate is
therefore one of the rates in the final exit maximum `alpha = 0`. A
positive-rate component cannot contain such a long sojourn.

All remaining long sojourns lie in retained components and have the uniform
internal bound. An accepting path crosses SCC boundaries at most `D-1`
times. Short sojourns, crossings, and the fixed ends contribute a bounded
amount, even with signed weights. Taking the maximum over all accepting
paths preserves this bound. The period is nonempty, so word length tends to
infinity, contradicting properness.

### Nonnegative specialization

The positive-block argument in `nonnegative_case.md` also survives. From
each reflexive state, strong connectivity gives a closed walk through a
positive edge. Repeat that walk if necessary to make its weight at least
one; this minor clarification covers real positive weights as well as
integer ones. Sandwich and take a group power to obtain a word with support
`E_C` that gives that state positive gain while preserving nonnegative loops
at the other reflexive states. Concatenate these words for all reflexive
states. Every finite entry of the resulting product has positive gain.
Aligned independent appearances force a positive typical rate. Thus zero
rate forces every internal edge to have weight zero in this nonnegative
case. Final-exit transport, rather than a blanket removal of unrelated
components, then gives the bounded periodic family.

## L5303: reconstruction

### Positive cycles and the real component rate

Trim to states both reachable from an initial finite weight and coaccessible
to a final finite weight. A directed cycle of total weight at most zero can
be inserted arbitrarily often between fixed entrance and exit paths. The
min-plus scalar is at most this path's bounded weight on arbitrarily long
binary words, contrary to properness.

Conversely, if every cycle has positive weight, the minimum mean over the
finitely many simple cycles is a number `delta > 0`. Removing cycles leaves
a simple path, giving the uniform lower bound `delta |w| - C` for every
accepting path. Choose `0 < delta' < delta`. Shortest-path potentials for
edges `w-delta'` from a new zero-cost source exist because there are no
negative cycles. They give

    w'(i,j) = w(i,j) + h(i) - h(j) >= delta'.

Changing the initial weights to `u_i-h(i)` and final weights to `c_j+h(j)`
leaves every word value unchanged by telescoping. In particular weakness is
preserved exactly. Thus all finite digit weights may be assumed in
`[delta', M]` with fixed real boundary weights.

For a nonkilling SCC let `a_C(w)` and `b_C(w)` be the least and greatest
finite entries of the min-plus product. For every finite product endpoint
pair, at least one intermediate state is compatible. Taking the minimizing
paths for that state gives the bounds

    a_C(xy) >= a_C(x) + a_C(y),
    b_C(xy) <= b_C(x) + b_C(y).

The second bound uses a bound on **all finite endpoint pairs**, not a pair
that separately minimizes either block. Complementing each edge to `M-w`
changes each finite product entry to `M |w|` minus its min-plus entry.
Apply R, extended to real weights as above. This supplies a common min-plus
rate `gamma_C` in `[delta', M]`, concentration of finite entries, and
`E b_C(word_H)/H -> gamma_C`. No scalar weak inequality is negated.

### Starting upper bound with a compatible path

At the final marker define `beta_z(I)` to be the minimum component rate
among occupied classes whose rows can read `z` to a final state. This set is
nonempty. Each contributing class belongs to a nonkilling SCC by S, so
`beta_z(I) >= delta'`.

Choose a class attaining this minimum and transport it backwards to an
early marker within the first small fraction of the starting word. It is
occupied there and remains in the same SCC `C`. Reach its reflexive state
at cost bounded by `M` times the short entrance length, plus a fixed
boundary constant. The group action gives a path to the final reflexive
class through every intervening word. Such a path cannot leave `C` and
return, so its intervening part is internal.

For a final exit outside `C`, choose the pre-marker state `a` on a path to
the desired final reflexive state `q_j`. Then `a E q_j`, and transitivity
implies that the entire row `beta_j` is contained in `E_a`. The **same final
marker**, without inserting an additional copy, can therefore end at the
state required to read `z`. Its bounded length costs only a constant.

It remains to bound the internal optimal path for this supported endpoint
pair. For each offset, split an interval into length-`H` blocks. Repeated
subadditivity bounds `b_C` of the interval by the sum of block `b_C` values
plus `O(MH)`. Average the offsets. W controls the resulting short-window
sum, while R makes its uniform expectation at most
`(gamma_C+epsilon)` per letter. Applying this to the fixed partition and
including short ends gives

    V_min(x0) <= (beta_z(I_final) + C_A epsilon) |b(x0)| + C_epsilon.

The path is selected with its endpoints compatible before its cost is
bounded. Incompatible independent minimizers are never concatenated.

### Ending lower bound on a fixed partition

Partition each of the two long ending pieces in F into a fixed number of
intervals of length at most `epsilon N`. For the chosen `epsilon` this is
a finite collection, independent of `N`. On each interval require a marker
and the lower finite-entry rate bound for every nonkilling SCC. Under the
uniform law the finite union bound makes simultaneous failure arbitrarily
small. For a nearly uniform piece, apply the total-variation bound once to
this whole joint good event; there is no need to multiply a fixed
total-variation error by the number of intervals. Independence of the two
pieces is unnecessary.

Now fix any accepting path, after the common good digit event has been
chosen. Delete every interval containing an SCC crossing. At most `D-1`
crossings occur, so only `O(D epsilon N)` digits are lost. A retained
interval lies in one SCC, contains a marker, and hence is not in a killable
component. Factor its marker through an occupied class and transport to the
final marker along the original path. This class can exit by `z`; therefore
its component rate is at least the final exit minimum.

The actual path segment costs at least the minimum finite entry for that
interval, hence at least `(beta_z(I_final)-epsilon)` times its length.
All deleted edges have positive weight; ignoring them cannot introduce a
negative error. Fixed real boundary weights give a constant. The resulting
bound holds for every accepting path and therefore for their minimum:

    V_min(x1) >= (beta_z(I_final) - C_B epsilon) |b(x1)| - C_0.

The error constants can depend on the automaton. The number of partition
pieces and block-end errors enter `C_epsilon`; they do not require testing
all random subwords or making a probability estimate uniform in dimension.

### Matching and contradiction

Take the minimum `beta > 0` over all F's reachable terminal support states
for the fixed suffix. F selects a starting configuration attaining it with
probability at least `c`. The ending configuration is terminal and has exit
minimum at least `beta`. Choose the digit-good probabilities sufficiently
close to one that their total failure is less than `c`; Q then supplies
the **same** actual integral trajectory with both comparisons and expansion.

Weakness and the two inequalities imply

    beta k/256 <= 50(C_A+C_B) epsilon k + C'_epsilon.

Choose `epsilon` sufficiently small for this fixed automaton, then let `k`
increase. The contradiction proves the conditional class exclusion. It
establishes no bound for any orbit by itself.

## Exact tests and strongest attacks

The independent code is [checks.py](checks.py). The source evidence entry
points were also rerun from the frozen text in a scratch extraction; their
explicit checks passed. The code and source copies, not cached success
output, are retained.

For L5302, the independent example has two three-state SCCs with class
supports `{0,1}` and `{2}`, forward edges between the components, one
killable state, an occupied positive-rate state with no accepting exit, and
a three-state phase. Internal weights are a lineage increment plus a vertex
potential difference. The first component switches class on `t`, with
increments `(2,-4)` on `f` and `(5,-3)` on `t`; the second switches on `f`,
with increments `(-3,5)` on `f` and `(4,-6)` on `t`. Each internal typical
rate is zero under fair letters; both components nevertheless have positive
cycles. The joint class and phase control has 12 states.

An Euler circuit uses each of its 24 labelled directed edges once. Its word
is a global minimal-ideal marker with zero internal displacement. The two
return words in the code end in this marker and have displacement vectors

    (12,-24,6,6),
    (-12,24,-6,-6).

Neither vector is coordinatewise nonpositive. Taking each once gives a
72-letter common period returning every tracked row and the occupied final
phase, with zero displacement. These constituent words return the finite
one-letter control; they are not asserted to be first-return excursions for
the aligned-marker sampling. Their balanced concatenation is itself an
aligned-marker excursion: among its three 24-letter blocks, only the last
equals the chosen marker. The support monoid has 247 elements and its
minimal ideal has 24. An alternating marker is idempotent on the component
supports but fails **global** minimality; the checker explicitly rejects
that shortcut. After the valid marker, the scalar on zero through 100
periods is `80,86,86,...`, while the occupied but nonexiting positive-rate
component grows internally. Its presence tests that exit relevance, rather
than occupancy alone, controls which components must be bounded.

For L5303, exhaustive two-state matrices with entries in `{absent,1,4}`
give 6272 ordered pairs with a nonempty product. Both finite-entry product
inequalities hold in all cases; 930 have strictly incompatible separately
minimal costs. The explicit sparse example

    A has rows (1,infinity), (infinity,9),
    B has rows (9,9), (9,1),
    A B has rows (10,10), (18,10).

has block minima `1,1` but product minimum `10`. It defeats the naive
minimum-cost sum, while satisfying the upper bound using block maxima.
A second example checks all ten accepting paths of an 18-letter word in a
two-SCC automaton. With fixed three-letter intervals, every path retains
at least 15 digits after deleting its own crossing interval and satisfies
the same lower bound. The crossing position is allowed to vary with the
path.

The frozen L5302 evidence additionally passed 392 signed assignments on
nonkilling strongly connected two-state support pairs, 102616 row checks,
100 centered full-support cases, and the stated seven-state period powers.
The frozen L5303 evidence passed 19600 product inequalities and 6300
potential-transform comparisons. These finite checks supplement the written
proofs; they do not establish R, W, P, F, Q, or arbitrary dimension by
enumeration. The independent leg also passed with Python optimization
enabled.

## Integrality and controls

The only use of orbit weakness is along P's literal positive-integer
trajectory. The endpoints are selected jointly by F and Q; selecting an
arbitrarily low starting value and an unrelated high ending value would
not suffice. The binary word families used to contradict properness need
not themselves be a single orbit: properness quantifies over every actual
finite binary numeral. No free-word typical rate, finite family of expanding
trajectories, or periodic word is promoted to an infinite integer orbit.

The automata arguments have no sign-specific Collatz input. The map-specific
input is the actual arithmetic family, its residue translations, digit
smoothing, and common-suffix matching in B, D, F. Under the native control
maps, the exact same parity blocks already give different affine data:

| Map | Block | gamma | r | c |
| --- | --- | ---: | ---: | ---: |
| 3x+1 | U | 421 | 249 | 238 |
| 3x+1 | W | 5069 | 2041 | 2182 |
| 3x-1 | U | -421 | 7 | 5 |
| 3x-1 | W | -5069 | 7 | 5 |
| 5x+1 | U | 1549 | 135 | 1654 |
| 5x+1 | W | 40517 | 1927 | 73529 |

Here `T^m(r+2^m t)=c+a^h t` for native odd multiplier `a`, with `h` odd
steps. The independent code verifies these integer identities at a positive
lift with every parity checked. It also verifies the native cycles
`5 -> 7 -> 10 -> 5` and `1 -> 3 -> 8 -> 4 -> 2 -> 1`.

The different table entries identify where one must rederive a control's
arithmetic interface; they do not prove that an analogous interface fails
there. In particular no sign-distinguishing theorem for 3x-1 has been shown.
If a native control admitted analogous matching premises, the same generic
algebra could exclude these finite representation classes for it too. That
would be compatible with bounded cycles and with a class-free weak proper
semantic value. The consumer requires no strict decrease on a cycle, and
these exclusions must not be misread as excluding all cycle-compatible
bounded values.

## Consequence and unresolved dependencies

The structural reading supports conditional use of the two exclusions. The
remaining uncertainty for an unconditional use is exactly the support/rate,
digit-window, and joint positive-integer matching package listed above,
with X additionally assumed for L5302. No new broken structural link remains
in the two commissioned subjects. The reading supplies no extension of
L5302 to arbitrary real max-plus weights: a bounded normalized real state
space need not be finite, and this proof needs exact returning integer
controls. It supplies no construction in another certificate class and no
claim that a remaining gap is strictly weaker than boundedness.

## Reusable finite-control construction

For a finite labelled additive control, a rational stationary edge flow
whose positive-flow support is strongly connected can be cleared of
denominators to give an integer circulation. An Euler circuit then returns
the control exactly, with displacement equal to the scaled stationary
displacement. If every coordinate of that displacement is nonpositive,
the circuit is a common nonincreasing return word. Connected support is
essential: a mixture of circulations on disjoint components does not supply
one such circuit.

The coupled example above tests this construction on its 12 control states
and 24 labelled edges, with zero displacement in every tracked coordinate.
This is a synthesis method for genuinely finite controls; it does not turn a
bounded real control space into a finite one or supply an extension to
arbitrary real max-plus weights.
