---
name: theory/g1_tower/L3801_growing_clock_interval_fragmentation/_proof
desc: Finite growing-clock floor survivors have exponentially many interval components even with a uniform envelope.
tags: []
sources: []
created: 2026-10-28T11:10:47Z
updated: 2026-10-28T11:10:47Z
---

# theory/g1_tower/L3801_growing_clock_interval_fragmentation/_proof

***

## The interval repair of the zero-lift problem fails its first test

The concrete proposed property was that fixed-clock ceiling survivors
among ordinary integer roots occupy boundedly many intervals, allowing
a Haar-null estimate to select out a fixed integer. This property is
false even after passing to one admissible residue class modulo six;
the failure is not merely the omission of even integers.

For a first explicit example, fix D=2,K=4 and allow every strict-floor
unit toll, namely `{1,5,7,11,13}`. For an n-letter toll word compose

```text
2^(4n) m_n = 3^(2n) M+B.
```

Terminal oddness determines

```text
M = (2^(4n)-B)3^(-2n) mod 2^(4n+1).
```

Together with M=1 modulo three, this gives exactly one positive source
in a period of length `3*2^(4n+1)`, in the progression M=1 modulo six.
Every intermediate bank is a positive integer prime to six: full-prefix
divisibility propagates backwards, oddness follows from the next odd
toll and the terminal condition, and the nonzero ternary residue follows
from the preceding toll. Each toll is the unique residue in (0,2^K),
so distinct words give distinct sources. There are exactly 5^n sources.

The first-step permitted residues in the unit-progression index are
`{0,3,7,9,10}` modulo 16. Thus no surviving interval has more than
two consecutive entries of that progression. There are at least
`ceil(5^n/2)` components. Direct exact counts for n=1,...,6 are
`4,23,125,625,3125,15625`, with respectively 5^n roots. The example
has bounded clocks and is only a first control.

The same obstruction persists with increasing clocks and the uniform
real envelope. For arbitrary h choose any increasing sequence
`D_i=K_i>=max(h,8)`, and write N_j=sum_(i<j)K_i. Allow positive unit tolls below
`2^floor(.951 K_i)`. There are at least
`2^(.951 K_i-3)` such tolls. The same full-prefix congruence and CRT
construction gives at least

```text
2^(.951 N_n-3n)
```

distinct finite integer sources in one period, each with a completely
integral positive bank path and the strict floor. Since C_i<2^K_i,

```text
U_j-M < sum_(i<j) (2/3)^N_(i+1) < 1,
m_j < (M+1)(3/2)^N_j <= 2M(3/2)^N_j.
```

Hence the same envelope constant c=1 works for every word and source.
The first-step allowed pattern in the unit progression is a proper
periodic subset of period `2^K_0`: each allowed toll gives one residue
modulo `2^(K_0+1)` when terminal oddness is retained. Every interval of
surviving roots therefore has fewer than `2^K_0` consecutive entries,
even if all other allowed toll words are included. The full survivor set
has at least

```text
2^(.951 N_n-3n-K_0)
```

components. These roots lie in `[1,2^(N_n+3)]`. Since n=o(N_n), the
number of components grows exponentially in the full reset clock.

The growing-clock executable first test uses K_i=8+i and tolls
`{1,5,7}` through seven edges. It checks 3^n distinct exact sources,
every intermediate bank, the floor and c=1. Its reported component
counts concern that selected subset only. The lower bound for the
**full** survivor set uses the first-step forbidden intervals above;
it is not inferred from a disconnected subset alone.

Standing: the bounded-interval property is false, including for growing
clocks with a source-independent envelope constant. The sources vary
between words and between lengths. No infinite ordinary integer path
has been constructed, and L3797 is not refuted. This test attacks the
specific interval mechanism, not any theorem about rational-base
numeration or a different arithmetic description of the exceptional
integer set.

Post-mortem: adjoining bounded interval complexity to the Haar-null
argument is not a repair. Allowing the exponentially many components
restores the same fixed-lift problem: a shrinking family of cylinders
can retain a particular ordinary integer. A classification or
one-source exclusion of the exceptional compatible paths is still
needed; counting the finite integer realizers does not supply it.

**Verification scope.** Author-recorded argument. The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/evidence/_index|shared finite evidence]] replays the exact controls; no independent tier is inferred.
