---
name: theory/g0_cycles/unit_support/L10642_matched_exponent_one_separation
desc: |
  Matched positive unit-3 Pell junctions at incoming exponent one have only their base index pair, uniformly in the integer core.
tags: []
sources: []
id: L10642
statement: |
  Let U_-1(X)=0, U_0(X)=1 and U_(h+1)(X)=2X U_h(X)-U_(h-1)(X),
  with W_(2h+1)=U_h+U_(h-1) and V_(2h+1)=U_h-U_(h-1).
  For every odd integer g>1 prime to 3 with 3 dividing 2g-1, and every
  pair of positive odd integers j,J prime to 3, the equality
  W_j(6g+1)=V_J(4g-1) implies j=J=1.
  Thus the prescribed matched-core parametrization at incoming exponent
  one has no proper odd-index integral junction. This does not assert
  that a positive periodic orbit contains such a junction.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T18:08:39Z
---

# theory/g0_cycles/unit_support/L10642_matched_exponent_one_separation

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L10642_matched_exponent_one_separation/_proof|_proof]]: Three integer Hermite divided-difference forms exclude all large matched cores at incoming exponent one; exact logarithmic certificates close the finite remainder.

[[theory/g0_cycles/unit_support/L10642_matched_exponent_one_separation/evidence/_index|evidence/]]: Exact logarithm intervals and complete odd-index recurrence checks for all 16666 admissible matched cores below 100000.

***

**Standing.** Author-recorded, tier 0. The [complete argument](_proof.md)
combines an all-degree integer approximation construction with exact finite
certificates. No independent review or whole-cycle exclusion is claimed.

**External premise.** [[../library/matveev_2000_linear_forms/_index|Matveev's additive real Corollary 2.3 supplies the global index ceiling for the finite remainder]].
The specialization, height bounds and source-reading scope are given in the
proof. The large-core exclusion uses a separately derived Hermite
divided-difference argument.

**How to verify.** Read the proof, especially coefficient integrality and
the residue argument for independence, then run from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L10642_matched_exponent_one_separation/evidence/main.py

The evidence certifies all 16666 admissible cores below 100000 with directed
integer logarithm bounds. The proof excludes every larger core. The finite
classification alone does not establish the infinite statement.

## Roadmap

The stated subfamily is closed at author standing. The broader
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_separation|junction separation problem still requires arbitrary incoming exponents, unequal core powers and actual cyclic extraction]].
In particular, an exponent-one row in a cycle need not have a proper full
index; both indices may remain at the permitted base value.
The proof's uniform large-core lemma also shows that a matched nonbase
junction with c=2^a must satisfy g<1000(c+3)^5/c. This leaves a region
with large incoming exponent relative to the core, and does not close it.
