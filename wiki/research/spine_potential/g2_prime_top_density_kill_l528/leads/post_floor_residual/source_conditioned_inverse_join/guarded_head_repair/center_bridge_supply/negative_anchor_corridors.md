---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/negative_anchor_corridors
desc: "Negative anchors give complete finite inverse domains, while all-head lower bounds defeat fixed-endpoint compression and leave new-source entry open."
tags: []
sources: []
created: 2026-10-27T12:14:27Z
updated: 2026-10-27T15:22:09Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/negative_anchor_corridors

***

The construction seeks a smaller-source join for one fixed positive
integer, with arbitrary incoming counts and lengths. A useful search
cost must retain the entire ternary guard and permit fractional formal
anchors. Negative endpoint anchors provide such a cost, but a fixed
endpoint can require arbitrarily large excursions even when it has a
gaining head. All results here have author standing.

## Finite domains and their exact boundaries

Fix an endpoint $x>0$, an incoming clock $k$, initially one, and a
formal endpoint anchor $-Y_0<0$. At an actual inverse state $z>0$
write its anchor as $-Y$. The identities are

\[
 k(z+Y)=x+Y_0,\qquad \epsilon=kY=x+Y_0-kz.
\]

An inverse even sends $(z,Y,k)$ to $(2z,2Y,k/2)$ and leaves
epsilon unchanged. An integral inverse odd sends it to
$((2z-1)/3,(2Y+1)/3,3k/2)$ and increases epsilon by $k/2$.
Thus $\epsilon\geq Y_0$, and confinement to $Y\leq C$ gives

\[
 k\geq Y_0/C,\qquad 0<z\leq Cx/Y_0.
\]

There are finitely many possible positive integer states. A positive
cycle has clock less than one by its affine fixed-point equation.
Deleting an inverse cycle increases the clock and reduces every later
anchor magnitude, so it cannot destroy a gain or violate the cap.
First-hit paths suffice; breadth-first visitation retains the shortest
head to each state, and any longer one differs by a positive cycle.
After testing a source for gain, a multiple of three can be terminated:
its only earlier ancestors are its successive doubles and their clocks
decrease. This pruning preserves every possible gaining continuation.
For a unit-only search, nonunit sources are excluded explicitly.

A finite graph that lists every legal inverse edge and every cap exit
is a complete certificate **at its stated cap**. An interrupted search
is not such a certificate. At $Y_0=1$, each confined odd inverse edge
multiplies epsilon by at least $r_C=1+1/(2C)$. If a confined path first
crosses $k>A$ from $k\leq A$, its final clock is at most $3A/2$, so

\[
 r_C^P\leq3AC/2.
\]

This bounds the conductor of a first crossing that is already known
to stay in the corridor. It does not prove a crossing exists.

For the original source $n$, endpoint $x_t$, and clock $A_t$, the
choice of endpoint anchor $-1$ corresponds to original anchor

\[
 n-(x_t+1)/A_t=-(1+E_t).
\]

Every incoming anchor is negative. Increasing the corridor and
dovetailing original endpoint times gives a fair semidecision of an
existing gain. No first-supply or termination estimate follows from
this proper cost. A fixed original anchor can instead produce a
zero-anchor nonunit even ray, defeating unqualified fairness of
priority by anchor magnitude; gain-first nonunit pruning removes that
ray. The negative-endpoint construction supplies the general finite
sublevel bound directly.

## Necessary excursions, including all alternative heads

[[theory/models_computation/pair_trace/L6035_required_excursion_height/_index|The required-excursion theorem]]
constructs, for every integer $C\geq1$, an actual gaining endpoint
$n\equiv7\pmod{3^K}$, where
$K=\min\{k:(1+1/(2C))^k\geq8\}$. Every gaining head leaves
$Y\leq C$ and has an intermediate integer greater than $(n-7)C/8$.
The displayed head finishes with anchor magnitude below 9.
The proof covers arbitrary alternative heads, including nonunit
sources, and uses the fixed integer's complete conductor.

The theorem defeats universal fixed corridors, constant multiples of
endpoint height, and bounds inferred only from the final anchor.
It says nothing about a cheaper gain at a later original endpoint.
The constructed endpoints already possess gains and therefore are
not examples of minimum-completion divergent sources.

## Source-dependent cap repairs and complete guard transfer

A larger cap $D$ can be tested at the small endpoint 7. Enumerate its
entire cap-$D$ graph, including nonunit terminal states and testing gain
before pruning them. If its maximum odd count is less than $K$, the
whole finite code transfers to every positive $n=7+3^Kj$. At a word
of length $M$ and odd count $P<K$, the actual states satisfy

\[
 z_n=z_7+2^M3^{K-P}j.
\]

They have the same residue modulo three. Thus the current terminal
test and the existence of an odd edge read only digits inside
$3^K$. The anchors, hence cap decisions, depend only on the word.
A putative retained child with $P=K$ would also occur in the base
graph, contrary to its certified maximum. All boundary decisions are
therefore preserved. Endpoint 7 is not periodic, so its first-hit
graph has no repeated-state path to hide a longer conductor. The
unrolled transferred code covers every confined path at $n$; a
nonpaying nonunit terminal's omitted even ray cannot gain.

For the theorem's deterministic $C=32$ construction, $K=135$, the
source has 1211 bits, and the incoming word has length 1209 and 763
odd symbols. The complete base-seven graphs have:

| Anchor cap $D$ | States | Maximum odd count |
| ---: | ---: | ---: |
| 1211 | 589 | 28 |
| 4844 | 2351 | 40 |
| 19376 | 9967 | 59 |
| $1211^2=1466521$ | 761054 | 124 |

All are below 135 and contain no gain. Therefore bit-length,
four-bit-length, sixteen-bit-length and squared-bit-length anchor caps
all fail at this actual gaining endpoint. These conclusions are finite
certificates with a proved transfer, not unsuccessful searches at the
large integer.

The same head can be lifted while prescribing the original prefix
$1^{63}0$. The resulting source has 1268 bits. Its squared-bit-length
cap is 1607824; the complete graph at 7 has 838924 states, 239750
boundary edges and maximum odd count 125. It again transfers. All
original prefix clocks are at least one, while the donor begins with
628 odd symbols and changes original source bit 63. The exact integers,
complete words and generating construction are retained in
[[theory/models_computation/pair_trace/L6035_required_excursion_height/evidence/_index|the theorem's executable evidence]].
No absence at all future endpoints or failure of every larger
source-dependent bound is inferred.

## Small complete source pools and sharp calibrations

At endpoint 46, every gaining source is below 46 by positive carry.
The complete trajectories of all 46 possible sources close at the
$1,2$ cycle. The only gains are:

| Source | Length | Odd count | Maximum integer | Maximum anchor magnitude |
| ---: | ---: | ---: | ---: | ---: |
| 27 | 58 | 37 | 4616 | $11128/81$ |
| 31 | 55 | 35 | 4616 | $11128/81$ |
| 41 | 57 | 36 | 4616 | $11128/81$ |

Endpoint 46 does not recur, so these complete traces allow every head
length and count. They refute both the anchor cap $C\leq n$ and the
integer cap $\max z\leq n^2$ at a fixed gaining endpoint:
$11128/81>46$ and $4616>46^2$. The next endpoint is 23 and its
empty head already has relative gain 2. Endpoint adaptation is a
successful repair in this instance.

At $1567,t=7$, endpoint 8930 and original clock $3^6/2^7$, the
minimum peak anchor for a unit gain is $305212/6561$ when the
original anchor is $-1$ (endpoint anchor $-1/4$). The strict graph
has 296 states and no gain; the inclusive graph has 470 states and
contains source 1055 with length 73 and count 48. With endpoint
anchor $-1$, the exact minimum is $90943732/1594323$; the strict
and inclusive graphs have 291 and 474 states. The same donor is
attained. The required actual peak is 125252, as
[[theory/models_computation/pair_trace/L6033_incoming_height_obstruction/_index|the complete source-pool height certificate]]
proves. A change of anchor can change search cost without changing
the available heads.

## The remaining link and its controls

The missing step is a source-conditioned return or occupation bound
across changing endpoints. [Projective transport](source_entry/_index.md) carries the whole old
head across endpoints with no increase of its projective maximum. Its
relative clock is invariant, so an improving source must enter through
a new empty or side head. A lower entry estimate would force a strict
unit gain or a smaller unit tie on a minimum-completion source. It must preserve the complete prefix guard:

\[
 3^{P+Q}\mid2^{h+M}x-3^PC_a-2^hC_v
\]

when a prefix $a$ of length $h$, count $Q$ and carry $C_a$ is
prepended to $v$. An arbitrary old incoming prefix is not presumed
legal. No such new-source entry estimate is proved or refuted.
Proper cost, finite membership tests and cofinality do not supply an
occupied improving cell. The first tests are the retained long-prefix
lift, the endpoint-46 repair and the 1567 deep head.

The positive-offset epsilon identity also holds with multiplier five;
it is therefore only a search-domain tool. For $3x-1$, epsilon
decreases at odd inverse steps; the cycle $5,7,10$ takes it from 1
to $3/8$ at clock $9/8$. The planted three-map heads start with
two odd symbols from a source $3\pmod4$; both controls have an even
second input there. No control-map convergence is asserted. Literal
annular transport still owes its original 115/57 model-count test, the $N=16$ removal gap and stopped-energy controls; these corridors
replace none of the original starts, weights or ceilings.
