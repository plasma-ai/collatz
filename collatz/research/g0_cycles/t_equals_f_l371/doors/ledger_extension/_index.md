---
name: research/g0_cycles/t_equals_f_l371/doors/ledger_extension
desc: |
  Open door: extend the per-cell determinant-prime certificates of
  the C1 lemma to further cells -- translate cells, the
  doubled-corner descent sector, future slice boundaries. Each new
  cell costs one small-prime sweep plus three modular
  exponentiations; a found prime closes that cell's strip and slice
  endpoint margin-free.
tags: []
sources: []
status: open
created: 2026-07-23T17:54:42Z
updated: 2026-09-05T00:54:50Z
---

# research/g0_cycles/t_equals_f_l371/doors/ledger_extension

[[research/g0_cycles/t_equals_f_l371/doors/_index|..]]

***

**The approach.**
[[theory/g0_cycles/L371_t_equals_f/_index|L371's determinant-prime
certificate lemma]] ([_proof.md](../../../../../theory/g0_cycles/L371_t_equals_f/_proof.md) section 7) makes
strip and slice-endpoint kills portable: for any prime
p | Delta at any cell, each candidate numerator dies by one modular
exponentiation, and one prime certifies the cell's whole spine tower
(p | Delta_j for every j). The claim instantiates this at the corner
(17218217), its spine to j = 8, and the q45 cell (9343, found by an
exhaustive sweep below 2 * 10^7 in under a minute of compute).

**What is open.** The same one-sweep-per-cell move applies to every other
cell of interest: translate cells adjacent to the corner,
[[theory/g0_cycles/L370_duty_atlas_descent/_index|L370's doubled-corner
descent sector]] at the first rung where descent-sector targets
exist, and the boundary candidates of any future closed slice such
as [[theory/g0_cycles/L369_corner_slice_2e58/_index|L369's certified corner
slice]] (each slice widening names a new forced endpoint numerator;
the lemma turns it into a single-residue kill). Certificates compose
with enumeration-based slice exclusions: an enumeration kills the
interior, the residue kills the endpoint.

**Cost model.** Finding a determinant prime below a bound B is one sweep of
modular exponentiations (p | Delta iff 2^A == 3^K mod p); each kill
thereafter is three pow() calls a hostile stranger checks in microseconds.
The door needs no new theory -- only target selection: which cells' closures
are worth banking.
