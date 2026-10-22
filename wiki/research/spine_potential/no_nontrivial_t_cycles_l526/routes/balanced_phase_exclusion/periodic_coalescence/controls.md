---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/periodic_coalescence/controls
desc: |
  Literal shortcut clocks, signed carries, physical cuts, rational
  periodic boundaries and local doubling traps retained as exact controls.
tags: []
sources: []
created: 2026-10-21T21:00:42Z
updated: 2026-10-21T21:00:42Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/periodic_coalescence/controls

These exact controls keep the finite collision, integer boundary, clock
and global minimum obligations distinct. Their calculations and arguments
are author-recorded by Plasma AI. The local evidence driver recomputes
them from the literal shortcut map; no private source packet is needed.

## Periodic, signed and transient paths

The trivial positive shortcut cycle is `1 -> 2 -> 1`, word `10`.
It must not be excluded. The signed cycle through `-17` has length
`A=11`, odd count `K=7`, carry `2363` and conductor
`2^11-3^7=-139`; hence `2363/(-139)=-17`. Positive-conductor
arguments do not cover it.

The accelerated sequence `3 -> 5 -> 1` is transient. Its physical
shortcut path is `3 -> 5 -> 8 -> 4 -> 2 -> 1`, with five steps
and two odd steps. Counting the three accelerated entries as a period
or using two as its shortcut time would be a different object.

## Equal time and equal odd count are a real restriction

For a positive start that reaches one, let `tau` be its first shortcut
hitting time, `K` its odd count up to that time, and `lambda=2K-tau`.
Two such starts have a common endpoint at equal shortcut time and equal
odd count if and only if their `lambda` values agree. Necessity follows
by continuing any common endpoint to one; later visits to one add two
steps and one odd step. Conversely equal `lambda` gives equal parity
of the first hitting times, and a common later visit to one has odd
counts `(time+lambda)/2` on both paths.

Exact finite paths give `tau(27)=70`, `K(27)=41`, `lambda(27)=12`.
Every `1<=m<27` reaches one with `-4<=lambda(m)<=0`. Thus **no
horizon** gives a smaller equal-time, equal-count coalescer of 27.
This does not prohibit variable-clock or variable-count coalescence,
and 27 is not a periodic counterexample.

## Signed repair and physical cuts

The paths from 369 and 368 meet at 20 after nine shortcut steps.
Their odd positions, counted from zero, are `(0,2,8)` and `(4,5,6)`,
and their carries are 277 and 304. Peeling those positions backward
with `h <- (h+2^b-2^a)/3` gives differences `0,-64,-12,1`.
The negative intermediate values cannot be excluded while retaining
this actual repair.

The paths from 63 and 62 have words `11111100` and `01111101` and
meet at 182 after eight steps. At each suffix cut `a=0,...,5` of
the six-odd run, the unit local replacement fixes the later odd positions.
Requiring the `a` earlier odd positions to be strictly below `a`
gives a strict splice. Allowing them below the first odd position of the
new suffix gives the enlarged search. All six enlarged searches give
exactly the same origin 62; only strict cut zero succeeds. At time one
the values are 95 and 31, not 95 and 94. These are not six different
smaller origins or six independent chances to construct a past.

## Rational finite collision and periodic boundary

For the rational cycle word `w=11100`, the periodic point is `19/5`
and the cycle is `(19,31,49,76,38)/5`. The word `v=01101` maps
`14/5` to `19/5`, but its own periodic point is `46/5`.
Successive inverse copies of this same word at the changed endpoint give

\[
 14/5,\quad218/135,\quad766/3645,\quad-143158/98415.
\]

The second and third copies have left the original lattice; the fourth
has left the positive reals. A finite collision is not a periodic point.
In general, if `F_v(n-d)=n` with slope `q`, its fixed point is
`n+qd/(1-q)` when `q!=1`, not `n-d`.

Marked size and minimum also differ. The words `1110011100` and
`0110111100` have marked periodic points `19/5` and `370/59`.
The latter marked point is larger, but its cycle minimum is
`185/59<19/5`. Any final contradiction must compare the actual minima.
These rational points have odd denominators and their stated words are
checked with their actual rational parity guards.

## Divided local candidates

The rational candidate `(19/5-2)/3=3/5` follows
`3 -> 7 -> 13 -> 22 -> 11 -> 19`, all over five, with word
`11101`. It coalesces with the `19/5` cycle after five shortcut steps
and uses one more odd branch than the reference word `11100`.
Since its numerator is divisible by three and five is not, its entire
ancestry in this lattice consists of doublings.

The same local issue occurs on actual positive integers: 29 follows
`100` to 11, while its divided neighbor `(29-2)/3=9` follows `101`
to 11. Nine has only doubling ancestors. These are finite local paths,
not periodic inputs. Dividing the local seed does not automatically
produce a bounded past or preserve the original odd count.

## Local coalescence with no bounded past

For every odd positive `d`, put `n=7*2^d-1` and `m=n-1`.
The actual words `1^d00` from `n` and `0 1^(d-1)01` from `m`
meet after `d+2` steps. The last odd phase of the original run is
`14*3^(d-1)-1`, and the next value has the two required even steps
because `7*3^d-1=4 (mod 8)`.

But `m=7*2^d-2=0 (mod 3)` for odd `d`. An odd predecessor of
a multiple of three would require `(2m-1)/3` to be an integer,
which it is not. Every predecessor is consequently a doubling, and
the entire ancestry is `2^j m`. No bound independent of history length
is possible. The instances `d=43,45,61` also exceed the numerical
long-run guard 42 for `e=2`. These are actual integer local paths,
not periodic inputs. The cycle hypothesis must do additional work.

The guard `d>=(2e+2)(2^(e+1)-1)` on `1^d0^e` is not a known
all-cycle coverage statement. Its short-run and missing-block complements
remain open. Repetition does not lengthen a maximal run, and none of
these controls supplies the missing global minimum comparison.
