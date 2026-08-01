---
name: g2_divergence/L568_coset_minimum_reduction/leads/zero_read_depth_persistence/evidence
desc: |
  Two independent implementations of every advertised number, plus
  mutation controls.  The primary battery (four legs: the exhaustive
  depth census with the ambient column, the boundary-ray rows, the
  mandatory-visit family tie with the all-visits recount, the
  exhaustive (19,12) scope scan tied to the corpus clause-10 census,
  and the gap classification with the set equality, measured converse,
  minimal rung covers, and a hostile rectangle); three independent
  probes (own factorisation, own Pohlig-Hellman, own CRT merge; the
  eligibility identity over all 12,288 cells; the lowest-endpoint lemma
  with the (84,53) counter-witness); the clause-2a/2b converse drivers
  (the forced-endpoint identity with the exhaustive family accounting;
  the top-endpoint parity criterion with the capstone); and seven named
  mutation controls, each of which must die.  main.py dispatches all
  seven drivers.
tags: []
sources: []
created: 2026-07-31T22:34:59Z
updated: 2026-08-01T02:07:15Z
---

# g2_divergence/L568_coset_minimum_reduction/leads/zero_read_depth_persistence/evidence

[[g2_divergence/L568_coset_minimum_reduction/leads/zero_read_depth_persistence/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/leads/zero_read_depth_persistence/evidence/cv_converse_theorem.py|cv_converse_theorem.py]]: ...

[[g2_divergence/L568_coset_minimum_reduction/leads/zero_read_depth_persistence/evidence/cv_top_endpoint.py|cv_top_endpoint.py]]: ...

[[g2_divergence/L568_coset_minimum_reduction/leads/zero_read_depth_persistence/evidence/depth_census.py|depth_census.py]]: ...

[[g2_divergence/L568_coset_minimum_reduction/leads/zero_read_depth_persistence/evidence/main.py|main.py]]: Entry point: runs the five drivers below and exits 0 only if
every pinned verdict reproduces.

[[g2_divergence/L568_coset_minimum_reduction/leads/zero_read_depth_persistence/evidence/mutation_controls.py|mutation_controls.py]]: ...

[[g2_divergence/L568_coset_minimum_reduction/leads/zero_read_depth_persistence/evidence/own_depth_law.py|own_depth_law.py]]: ...

[[g2_divergence/L568_coset_minimum_reduction/leads/zero_read_depth_persistence/evidence/own_read_free_classification.py|own_read_free_classification.py]]: ...

[[g2_divergence/L568_coset_minimum_reduction/leads/zero_read_depth_persistence/evidence/own_scope_probe.py|own_scope_probe.py]]: ...

***

Exact standard-library integer arithmetic throughout; no floating-point
value and no logarithm call decides any verdict; every printed claim is
exit-determining.  The primary battery and the three own_* probes are
independent implementations of the same stated rule — every advertised
number is computed by both sides — and the corpus spine is imported as
an AST literal from ladder_step_closure's evidence, never retyped.

- `depth_census.py` — the primary battery, four legs.  `census`: the six
  conductors factored and cross-validated (enumerated `<2>` sets against
  the order/pairwise-gcd criterion, 0 disagreements), the exhaustive depth
  census at depths 3–6 (keyhole 100/37/4/2, zero-read 92/33/4/2, ambient
  zero-read 1973/1969/1968/1968, reading threads 75/79/80/80, nesting,
  top-sheet splits, depth-6 set exactly {3072, 3584}), the `q = 3072` rows
  at all six rungs (`X = 2^{A-1}`, `B_{A-1} = D-1` even, blocks 64/96,
  twin-or-merged, read-free), the eleven pure-run rays, the corner
  `q = 2048`, and the carry recurrence against its closed form.  `lega`:
  the mandatory-visit family tie (|F| = 2048, admissible 100, designated
  zero-read 92, ambient 1973), the ALL-VISITS recount (83), the boundary
  witnesses end-to-end (1090048 in 90 steps all-plus; 1572864 = 2 m_19(3072)
  in 24 steps all-twin, bases 2517/797/1770), the selector boundary
  witness (6646 steps, peak 1445 bits), and termination of every
  parameter.  `scope`: the exhaustive (19,12) scan over all 2^19 residues
  tied to the corpus clause-10 census (coset split 124962/124982/249936/
  24408, keyhole reading points 7955 + 6636; 29650 reading residues in
  all; 0 lowest-endpoint dips), the documented (27,17) stride, the spine
  table for `127 D >= 2^A` (sole failure (84,53)), and the exact (84,53)
  witness with its blocked-construction table.  `gap`: the clip-aware
  eligibility identity at all 12,288 cells, the 1968-element gap set, the
  set equality against the ambient depth-6 zero-read set, the measured
  converse (80/80) with per-rung catches and the exact minimal 4-rung
  covers, and an own hostile rectangle (2,310 rungs x 1,967 parameters on
  the h_0-carry side with a deterministic full-scan subsample).
- `own_depth_law.py`, `own_read_free_classification.py`,
  `own_scope_probe.py` — the independent second implementation (verified
  during convergence; staged here with the scope probe's output path made
  `--out`-only and its state counter renamed `nonzero_states`).
- `mutation_controls.py` — seven named mutations on the primary battery,
  each killed: the dip threshold tightened to `2^7 B < D` (kills the 151
  counted reads whose carry sits in `[D/128, D/64)`), the parity clause
  dropped, the twin sheet folded into plus, the base sign flipped to
  `[+X]_D` (the sign-site falsifier — `B_{A-1}` becomes 1, not `D-1`), the
  odd-carry `+D` lift skipped (caught by the closed-form identity), gap 7
  admitted into the family, and the all-visits recount collapsed to
  designated visits (the 92-vs-83 quantifier).

Re-run: `python3 main.py` (optionally `--output-dir OUT` for the JSON
certificates); each driver can also be run alone.  The full battery runs
in about ten minutes on one core; the exhaustive (19,12) leg dominates.
