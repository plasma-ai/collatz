---
name: theory/g0_cycles/L717_one_defect_uck_exclusion
desc: |
  One-defect circuit words have no positive integral cycle quotient,
  uniformly in their length and circuit parameters. The proof combines
  Wronskian transfer, L328 width control, and Hercher's published
  small-minimum exclusion at its recorded source standing.
tags: []
sources: []
id: L717
statement: |
  For the odd Collatz map U(x) = (3x+1)/2^{v2(3x+1)} on positive odd
  integers, an exponent word w = (e_0,...,e_{K-1}) prescribes affine
  steps x_{i+1} = (3x_i+1)/2^{e_i}; on an actual odd-map orbit its
  exponents satisfy e_i = v2(3x_i+1) exactly. For all integers
  m >= 2, k,h,k',h' >= 1 with (k,h) != (k',h'), and 1 <= b0 <= m,
  let C = (1^{k-1},h+1), C' = (1^{k'-1},h'+1), and
  w = C^{b0-1} C' C^{m-b0}, where powers mean concatenation and
  1^0 is empty. Set K = (m-1)k+k', A = (m-1)(k+h)+k'+h',
  E_0 = 0, E_i = sum_{0 <= j < i} e_j,
  rho(w) = sum_{i=0}^{K-1} 3^{K-1-i} 2^{E_i}, and Delta = 2^A-3^K.
  If Delta > 0, then Delta does not divide rho(w); equivalently
  rho(w)/Delta is not a positive integer. There is no upper bound
  on K or any displayed parameter.
status: proved
tier: 0
depends_on:
  - L328
created: 2026-09-07T12:56:34Z
updated: 2026-09-07T12:59:53Z
---

# theory/g0_cycles/L717_one_defect_uck_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L717_one_defect_uck_exclusion/_proof|_proof]]: Composition of the one-defect Wronskian closure with Hercher's
published small-minimum exclusion, including the hit-to-cycle
bridge and the distinction between necessary and actual divisibility.

[[theory/g0_cycles/L717_one_defect_uck_exclusion/evidence/_index|evidence/]]: Entry point for the retained one-defect route battery: exact transfer
identities, closure constants, bounded scans, and negative controls.
These finite checks accompany the universal proof; they do not
reverify the published small-minimum exclusion.

***

## Statement

Use the odd Collatz map `U(x)=(3x+1)/2^{v2(3x+1)}`. A circuit
`C=(1^{k-1},h+1)` is an exponent word of length k and sum k+h.
Choose `m>=2`, positive integers `k,h,k',h'` with
`(k,h)!=(k',h')`, and `1<=b0<=m`. The word

    w = C^{b0-1} C' C^{m-b0},    C' = (1^{k'-1},h'+1),

has one distinct circuit at any chosen position; powers denote
concatenation and `1^0` is empty. Write `w=(e_0,...,e_{K-1})` and

    K = (m-1)k+k',    A = (m-1)(k+h)+k'+h',
    E_0 = 0,    E_i = sum_{j<i} e_j,
    rho(w) = sum_{i<K} 3^{K-1-i} 2^{E_i},    Delta = 2^A-3^K.

If `Delta>0`, then `Delta` does not divide `rho(w)`. Since
`rho(w)>0`, the cycle quotient `rho(w)/Delta` is never a positive
integer. The statement is uniform in every parameter, with K unbounded.

**Standing and dependencies.** Proved, tier 0 (author-recorded).
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the
effective width bound]], consumed at tier 0 (author-recorded).
[[library/hercher_2023_no_mcycles_91/_index|Hercher's Theorem 23 supplies
the exclusion with at most 91 local minima]], consumed as published at
the library's claims-checked standing. Its computational floor, cited
Simons-de Weger bounds, and recorded Theorem 21/L183 correction
qualifications are inherited as explained in [_proof.md](_proof.md).
This composition carries no independent-verification or Lean warrant.

**Proof and significance.** [_proof.md](_proof.md) records the composition
and the exact hit-to-cycle bridge. The canonical
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/uniform_closure|uniform closure argument]]
and
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/wronskian_transfer|Wronskian identities and conductor exclusions]]
retain the full derivations. This closes the one-defect family within
the cycle target L526; L526 is context, not an input or a conclusion.

**How to verify.** Read the composition and its linked derivations, then
rerun the evidence from this claim directory:

    python3 evidence/main.py

The local entry point dispatches to the retained route battery and returns
its exit status; it adds no separate mathematical check.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/evidence/_index|canonical evidence index]]
documents the checks. The Wronskian probe checks exact identities,
valuation and conductor bounds, closure constants, negative-sign
controls, and a bounded cover from retained inputs. Those finite checks
do not prove the universal exclusion or reverify Hercher's computation.

## Roadmap

No mathematical gap remains in this family exclusion on the stated
inputs. Its author-recorded standing and inherited source qualifications
remain; general cycle exclusion is outside its scope.
