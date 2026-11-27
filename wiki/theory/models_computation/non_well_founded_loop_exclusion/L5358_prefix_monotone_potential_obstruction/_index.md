---
name: theory/models_computation/non_well_founded_loop_exclusion/L5358_prefix_monotone_potential_obstruction
desc: "The finite segment 27 to 890 excludes every prefix-monotone scalar Collatz potential, including all nonnegative accumulators."
tags: []
sources: []
id: L5358
statement: |
  Put T(n)=n/2 for positive even n and T(n)=(3n+1)/2 for positive odd n.
  There is no function h from the positive integers to the reals satisfying
  h(2n)>=h(n) and h(2n+1)>=h(n) for every n>=1, h(n)>=h(T(n)) for
  every n>=2, and either h(n)>h(T(n)) for every even n>=2 or
  h(n)>h(T(n)) for every odd n>=3. Consequently no interpretation with
  digit maps (x,y)->(x+u_b y,H_b y), b in {f,t}, nonnegative u_b,H_b,
  nonnegative initial y and output x can satisfy those Collatz comparisons.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T22:22:08Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5358_prefix_monotone_potential_obstruction

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5358_prefix_monotone_potential_obstruction/evidence/_index|evidence/]]: Exact replay of the 27 to 890 segment and its binary prefix inclusion.

***

The contradiction uses one finite trajectory and binary prefix inclusion.
It requires no spectral theorem, asymptotics, coefficient bound, positive
diagonal, irreducibility, or dimension bound. It does not exclude a
general output row whose value can decrease when a binary digit is appended.
The Collatz cycle-exclusion target remains open.

## Argument

The following are consecutive shortcut Collatz values:

    27, 41, 62, 31, 47, 71, 107, 161, 242, 121, 182, 91,
    137, 206, 103, 155, 233, 350, 175, 263, 395, 593, 890.

There are five even and seventeen odd inputs on this segment, all at least
2. Thus either strictness alternative gives h(27)>h(890).

But 890=32*27+26, and 26 has five-bit expansion 11010. Appending those
bits gives the separate chain

    27 -> 55 -> 111 -> 222 -> 445 -> 890,

where each arrow is n->2n or n->2n+1. Prefix monotonicity gives
h(890)>=h(27), a contradiction.

For the accumulator consequence, every binary digit changes the output by
u_b y>=0. Nonnegative H_b preserve nonnegative y, so the two prefix
inequalities hold at every canonical state. A contextual interpretation
of the literal mixed-base rules would supply the Collatz comparisons by
normalizing after each dynamic step. The contradiction therefore applies
even with arbitrary singular or coupled transient blocks and with
strict margins tending to zero.

## Scope and controls

The hypothesis concerns actual finite positive integer numerals. The
trajectory supplies no assertion about a rational periodic word or an
individual 2-adic itinerary. This is an obstruction to a certificate class,
not a cycle-exclusion proof. If the odd dynamic rule is absent, the length
of the binary numeral is a valid even-descent potential; it fails the
odd comparison used above. The prefix hypothesis is additional structure,
and an arbitrary nonnegative matrix interpretation with a general output
row need not satisfy it.

## Standing and verification

Author-recorded, tier 0. The finite argument above proves the stated
obstruction; no independent verification or Lean proof is claimed.
From the repository root run
`uv run --no-sync python wiki/theory/models_computation/non_well_founded_loop_exclusion/L5358_prefix_monotone_potential_obstruction/evidence/main.py`.
The check replays every trajectory edge, counts both parities, and verifies
the exact binary extension and its prefix chain.

## Roadmap

No gap remains in this obstruction. The
[[research/models_computation/non_well_founded_loop_exclusion/_index|whole-cycle construction sketch]]
retains general output rows and partial orders outside its prefix hypothesis.
