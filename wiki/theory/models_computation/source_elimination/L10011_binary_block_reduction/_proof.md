---
name: theory/models_computation/source_elimination/L10011_binary_block_reduction/_proof
desc: "Infinite positive concatenations of two seven-letter shortcut blocks are equivalent to an exact two-residue integer map; finite lifts and periodic exclusions leave the aperiodic case open."
tags: []
sources: []
created: "2026-10-28T15:30:00Z"
updated: 2026-10-28T18:11:13Z
---

# theory/models_computation/source_elimination/L10011_binary_block_reduction/_proof

***

## Exact native conjugacy

Let epsilon=1 denote 1101110 and epsilon=0 denote 1110110, with
1=O and 0=E. Direct affine composition gives

    128*x'=243*x+251+36*epsilon.

The native cylinders are x=91 modulo 128 for epsilon=1 and x=39
modulo 128 for epsilon=0. Their outputs are 4 modulo 9 and the next
block input is 3 modulo 4. After discarding the first block of an
infinite path, every boundary has x=31 modulo 36. Therefore

    h=(115*x+251)/36,    x=(36*h-251)/115

are integral inverse maps, with h=106 modulo 115 and positivity
equivalent to h>=106. Substitution gives

    128*h'=243*h+115*epsilon.

Integrality is exactly h=0 modulo 128 for epsilon=0, or h=127
modulo 128 for epsilon=1. On the fixed residue class modulo 115 these
conditions also recover precisely the two native x cylinders. The
residue 106 is preserved because 243 and 128 are both 13 modulo 115,
which is invertible there. Thus both directions preserve actual positive
integer orbits. Any survivor grows by at least 243/128 each block;
this observation alone does not exclude it.

## Finite words and the least positive lift

For a branch word epsilon_0,...,epsilon_(n-1), iterating backwards gives

    h_0 = -115*sum_(i<n) epsilon_i*128^i/243^(i+1) modulo 128^n.

Each denominator is invertible. The Chinese remainder theorem with
h_0=106 modulo 115 gives exactly one residue modulo 115*128^n,
represented by a positive h_0<115*128^n. Its first n iterates have the
prescribed branches. This is a new integer for each finite word and
is not an infinite survivor.

The admissible positive sets at successive depths are nested and
nonempty, so their minima m_n are nondecreasing. An infinite positive
survivor bounds all minima. Conversely, if those integer minima stay
bounded, their eventually constant value belongs to every finite-depth
set and itself survives forever. This proves the stated equivalence.

Exact exhaustive checks give m_4=785638016,
m_8=55776180184539776, and m_12=335884062876954230381951.
The finite evidence tests all 16, 256 and 4096 corresponding branch
words. These values do not imply an all-depth lower bound.

[[theory/models_computation/source_elimination/L10015_binary_block_repetition/_index|L10015 derives strict rational-power windows and a repeated-factor restriction]]
from this recurrence. Its common evidence extends the least-lift
enumeration through depth 16. The
[[research/models_computation/recursive_source_guards/changing_centers/continuation/payment_limits/binary_avoidance|binary-avoidance analysis]]
states the missing word-complexity upper bound and why two transported
divisibilities give the same restriction.

## Periodic tails and the remaining gap

In Z_2 any infinite allowed word satisfies

    h_0=-115*sum_(i>=0) epsilon_i*128^i/243^(i+1).

For an eventually periodic word this is rational and its geometric
expression is also its real sum, lying in [-1,0]. It cannot equal a
positive h_0. For an arbitrary aperiodic word there is no justification
for equating the two limits. The finite real identity instead has the
additional term (128/243)^n*h_n; on a positive survivor that term is
at least h_0 and does not vanish. This identifies the missing input
without discarding it. Exclusion of aperiodic positive survivors is
[[theory/models_computation/source_elimination/L10012_binary_block_exclusion/_index|L10012]], still open.
