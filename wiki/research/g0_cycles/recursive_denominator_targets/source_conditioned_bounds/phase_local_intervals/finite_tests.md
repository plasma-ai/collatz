---
name: research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/finite_tests
desc: "Exact finite coverage, repetition payment and controls for phase-local quotients and orbit bands."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T15:16:49Z
---

# research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/finite_tests

[[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/_index|The open selection problem these tests inform]]

***

All counts below are finite author checks reproduced by the
[[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/evidence/_index|retained exact replay]].
They do not imply arbitrary ordinary-source coverage.

## Global range versus actual pair gaps

For a repeated factor of length $n$ and total $b$, an ordinary phase
pair must be separated by at least $2^{b+1}$ at its start and
$2\cdot3^n$ at its end. A global range smaller than either threshold
excludes ordinarity. The converse is false: a large total range need
not prevent a particular pair from being close.

The retained literal samples compare the best global range test over
all repeated factors with the exact local quotient test over all
factor pairs, including the empty factor.

| Cell $(K,A)$ | Samples | Excluded by global range | Excluded by local pair |
|---|---:|---:|---:|
| $(41,65)$ | 400 | 398 | 400 |
| $(306,485)$ | 200 | 174 | 200 |
| $(971,1539)$ | 60 | 32 | 60 |
| $(15601,24727)$ | 6 | 0 | 6 |

These exact finite words disprove an inference from failed global-range
tests to failed local tests. They say nothing about the distribution of
all words. Twelve retained two-drift words, six in each of the last two
cells, also have modulus-twelve first-floor certificates. The complete
counterexample in L12360 lies outside those twelve successful tests.

The native binary packing check replays 306 primitive-presented found
cycle records; only 22 are reduced native records, in thirteen maps.
The others include scaled copies. Their least slack $2^{L_*}/K$ is
$4/3$, attained at $(c,K,A,m,W)=(5,3,5,23,14)$, where
$L_*=\min\{L:2\cdot3^L>W\}$. In cell $(16,26)$ the packing
bound excludes 496 of 497 primitive binary necklaces. Neither finite
test supplies a general range upper bound. Past-congruence sharpness
and finite counts resembling independence do not prove a barrier to
full-source correlations.

## Retained classes and original payment

The source corpus has 206 retained presentations in 77 cells, including
38 repeated presentations. Both modulus-six and modulus-twelve pair
floors exclude ordinarity on all of them after root selection. If a
presentation repeats its primitive root, then

$$
Q=D/D_{\rm root},\quad
N_i=Q N^{\rm root}_{i\bmod K_{\rm root}},\quad
G=QG_{\rm root},\quad U=QU_{\rm root}.
$$

The integer $Q$ is prime to six, so native $Y=U/G$ and $c=D/G$ are
unchanged. The replay verifies every numerator row and charges the
primitive source's original $(E,b,m)$, not the repeated presentation.
The boundary $22$ is separate: $D=N_i=7$, its phases coincide, and it
has $A=2K$. It is not a nontrivial primitive source.

The finite band search takes positive fully stripped pair quotients
in increasing order, uses those with $U>D$, and follows each actual
native orbit for at most 256 steps. It stops at $Y\le c$ or when the
prefix exhausts the original primitive excess. It succeeds on 155 of
the 206 presentations. The remaining 51 are failures of this finite
search, not an exhaustive absence theorem; the residue floors already
handle every retained presentation.

The earlier 306-letter size-only failure, the new modulus-six failure,
and the nonbinary word $111111324$ each have a band from the first
tested seed above $c$. Each has one exponent-one step, $B=3$ and
prefix excess zero. Under unit forcing the two odd states would both
equal three, contrary to the expanding exponent-one row. These are
direct unit exclusions, not positive-excess target constructions.
The nonbinary input retains its full $(D,G,c)=(13085,5,2617)$;
success on it does not repair its false rational strict-rank supplier.

## Controls and scope

The replay reconstructs the $3x-1$ cycles through five and seventeen,
the $5x+1$ cycles through thirteen and seventeen, the negative
$3x+1$ cycles through $-1,-5,-17$, positive one, and the native
$3x+5$ cycle $49,19,31$ of word $311$. Their own orbits do not pass
a band with their own primitive excess as strict budget. If the
budget is deliberately enlarged to 100, the generic band correctly
finds the cycle through five for $3x-1$ and both positive $5x+1$
cycles. A band without the original rank hypothesis is not a
contradiction.

The one-cut positive-unit-three floor five is not used for the signed
controls; the $3x-1$ cycle through five has quotient one. The
multiplier-five map does not have the same binary exponent-two fixed
coordinate. Every strict ordinary conclusion uses one entire source
with actual $c=1$, every intermediate state above one, and either an
integer residue exclusion or a strict original rank charge.
