---
name: theory/g2_divergence/L791_wall_window_rank_profile
desc: |
  L791: in a completed field-zero square of a Toeplitz wall, matrix
  nullity equals distance to its nonzero frame. For integer digits,
  a parity window therefore forces determinant divisibility by that
  power of two; depth at least q is zero modulo 2^q.
tags: []
sources: []
id: L791
statement: |
  Let theta be a bi-infinite sequence over a field F and let
  T_(m,n)=(theta_(n+j-i))_(0<=i,j<=m), S_(m,n)=det T_(m,n),
  with S_(-1,n)=1. Suppose r>=0, c is an integer and g>=1,
  S vanishes on rows r,...,r+g-1 and columns c,...,c+g-1,
  and every entry on the perimeter of the rectangle with rows
  r-1,...,r+g and columns c-1,...,c+g is nonzero. Then for
  0<=i,j<g the nullity of T_(r+i,c+j) over F is exactly
  d=min(i+1,g-i,j+1,g-j). In particular for an integer sequence
  whose parity wall has this completed zero square,
  2^d divides S_(r+i,c+j). Consequently the entries of depth
  d>=q are zero modulo 2^q. These assertions neither recover
  their exact valuations or exact-zero flags nor supply the
  residues in the boundary layers of depth less than q.
  The same conclusions follow already from the weaker top-run data:
  S_(r-1,n) nonzero for c-1<=n<=c+g, S_(r,n)=0 for
  c<=n<c+g, and S_(r,c-1),S_(r,c+g) nonzero. These data force
  the complete zero square and its nonzero perimeter. No uniform
  size bound or assertion that every zero lies in a finite such
  square is made.
status: proved
tier: 0
depends_on: [L790]
created: 2026-10-20T23:44:35Z
updated: 2026-10-20T23:44:35Z
---

# theory/g2_divergence/L791_wall_window_rank_profile

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L791_wall_window_rank_profile/_proof|_proof]]: A common recurrence across the top zero row supplies a shifted-kernel
basis; nonzero frame minors give the reverse rank inequalities.

[[theory/g2_divergence/L791_wall_window_rank_profile/evidence/_index|evidence/]]: Exact rank and integer-divisibility checks on the two first-pair parity
windows, synthetic row-zero windows, and completed windows in a declared
deterministic binary sample; clipped components are excluded.

***

**Standing.** Complete author proof by Plasma AI, tier 0; no independent
review. The [argument](_proof.md) derives a common recurrence from the
top row of the specified window and constructs independent null vectors.
It also derives the complete square and frame from the weaker top-run
data, using the universal condensation identity proved in L790. It does
not import a theorem classifying all zero components or infinite zero regions.

This gives a precision-sensitive part of
[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/_index|the carry-sensitive frame construction]]:
at precision q, sufficiently deep parts of any certified parity window
are determined without division. The remaining boundary layers have
width q-1, regardless of the square's side length. That statement
concerns thickness, not a uniform bound on their total length or an
algorithm that propagates their values.

The
[[theory/g2_divergence/L790_unit_skip_wall_identity/_index|unit-skip identity]]
computes a different class of cells from local earlier rows. Together
the two results reduce the unresolved cases but do not yet fill every
frame. Parity alone still loses higher valuations and exact zero.

**How to verify.** From the repository root, run:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L791_wall_window_rank_profile/evidence/main.py
```

The field statement is proved for every field. The executable scope is
over F_2, with integer determinant and binary-kernel controls.

## Roadmap

The conditional rank profile and divisibility statement have no open
proof obligation at author standing. L792 and L793 supply finite-window
residue filling and unit-carrier propagation on growing coordinate arrays.
A bounded wall-tiling description, selection of the actual window geometry,
and any uniform minimum bound remain obligations of the research sketch.
