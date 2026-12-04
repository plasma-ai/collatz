---
name: theory/g0_cycles/L7909_binary_window_label_ambiguity
desc: "Overlapping binary windows determine two rows only up to independent label swaps across separated disagreement components."
tags: []
sources: []
id: L7909
statement: |
  Let A and B be distinct nonnegative integers with finite binary
  expansions, and fix r>=1. Join consecutive disagreement positions
  of A xor B exactly when their distance is less than r, and let C
  be the number of connected components. Exactly 2^(C-1) unordered
  pairs of finite nonnegative binary rows have the same unordered
  pair of r-bit blocks at every nonnegative starting position as
  {A,B}. They arise by independently exchanging the two labels on
  each component, modulo simultaneous exchange of every component.
  The joint two-bit distributions of one disagreement anchor with
  every bit instead determine the whole unordered pair.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T14:39:01Z
updated: 2026-10-27T14:53:49Z
---

# theory/g0_cycles/L7909_binary_window_label_ambiguity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7909_binary_window_label_ambiguity/_proof|_proof]]: Overlapping binary windows determine two rows only up to independent label swaps across separated disagreement components.

***

The [proof](_proof.md) identifies exactly which label information
local binary windows omit. The distinction persists when the rows
have finite upper zero bits; it is not a 2-adic tail issue.

**Standing.** Author-recorded elementary proof, tier 0. No Collatz
source or target existence assertion is contained in this statement.

**How to verify.** Read the proof. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence/_index|finite evidence]] also checks every unordered pair
through seven bits and gives ordinary unit carry diagrams whose
three-bit seams close while their whole values do not.

## Roadmap

The component classification and anchor reconstruction are proved.
The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/carry_rounding|carry-rounding account]] uses them to distinguish
local marginal closure from one ordinary source. Restoring complete
source labels still leaves the separate target-existence gap.
