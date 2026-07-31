---
name: g2_divergence/L568_coset_minimum_reduction/leads/orbit_selection_functional/evidence
desc: |
  Four exact stdlib drivers: the main certificate at the recorded
  rungs (the completion-reading relation and its non-lift score, the
  exact (19,12) zero sublevel and its disjointness rows, the (8,5)
  collision, the 13/7153 sign-site, three rung-pair transport rows,
  the 6646-step terminating trajectory of the witness); a separately
  implemented recurrence/carriage replay; a small-modulus sweep of
  the phase and completion identities over every odd conductor up to
  63; and a mutation battery whose seven content controls each exit
  nonzero, including the truncated-constant F7 control.  main.py
  dispatches all four.
tags: []
sources: []
created: 2026-07-31T15:48:33Z
updated: 2026-07-31T16:59:34Z
---

# g2_divergence/L568_coset_minimum_reduction/leads/orbit_selection_functional/evidence

[[g2_divergence/L568_coset_minimum_reduction/leads/orbit_selection_functional/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/leads/orbit_selection_functional/evidence/DIGESTS.txt|DIGESTS.txt]]: ...

[[g2_divergence/L568_coset_minimum_reduction/leads/orbit_selection_functional/evidence/independent_recurrence.py|independent_recurrence.py]]: ...

[[g2_divergence/L568_coset_minimum_reduction/leads/orbit_selection_functional/evidence/main.py|main.py]]: Entry point: runs the four drivers below and exits 0 only
if every certificate reproduces.

[[g2_divergence/L568_coset_minimum_reduction/leads/orbit_selection_functional/evidence/mutation_audit.py|mutation_audit.py]]: ...

[[g2_divergence/L568_coset_minimum_reduction/leads/orbit_selection_functional/evidence/orbit_selection.py|orbit_selection.py]]: ...

[[g2_divergence/L568_coset_minimum_reduction/leads/orbit_selection_functional/evidence/theorem_sweep.py|theorem_sweep.py]]: ...

***

Exact standard-library integer arithmetic throughout; no floating-point
constant or logarithm call participates in any verdict; the only corner
sign decision is the integer comparison `3^12 = 531441 > 524288 = 2^19`;
every check is exit-determining.

- `orbit_selection.py` -- the main certificate: the relation's defect
  decomposition and non-lift score; the fourteen-closer catalog of the
  `(19,12)` plus hover coset; the witness word's zero sublevel exactly
  `{261, 779, 973, 1690}` with the other ten closers at Hamming defect
  exactly 1; the 36-label anchor lattice, `rho = 17` by integer bracket,
  cyclic Zone I of 957 and forward collar of 549 with the disjointness
  rows and smallest containing radius 28; the minimal lifts of the four
  selected closers; the `(8,5)` four-field collision on both sheets; the
  merge/split sign-site row; three rung-pair transport rows including
  the `(19,12) -> (27,17)` coherence counterexample; the terminating
  trajectory of the witness (6646 T-steps, peak bit length 1445); and
  the F7 integer corner sign with its truncated-surrogate flip.
- `independent_recurrence.py` -- a second, separately implemented replay
  of every recorded number by direct recurrence and carriage arithmetic.
- `theorem_sweep.py` -- the phase lemma, the zero-run block dictionary,
  and the completion/prefix-carry identities exhaustively over every odd
  conductor `D <= 63` (20050 phase cells, 412 zero-run cells, 62124
  completion cells, 16352 surgery cells).
- `mutation_audit.py` -- seven named content mutations of the main
  driver (zone value, selector sign, collision beta, rho, F7 truncated
  constant, recurrence, orbit steps), each of which must exit nonzero
  with its designated checks failing; the F7 control proves the
  truncated 79/50 surrogate flips its designated check and that the
  80/50 replacement destroys the flip.

Re-run: `python3 main.py` (optionally `--output-dir OUT` for the
certificates); each driver can also be run alone with the flags shown in
`main.py`.
