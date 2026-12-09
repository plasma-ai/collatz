---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/evidence/m_bound_negative_conductor
desc: |
  Exact check of S3, the negative-conductor m-bound: over the census
  tuple rule at K = 2..40 (5,705,210 tuples), every D(C) < 0 tuple has
  D(C') > 0 and m - 1 <= M(k,h,k',h'), with zero violations, the bound
  attained on 39,048 tuples, and max m = 20 in the stratum. RESULT
  SOUND.
tags: []
sources: []
created: 2026-08-05T12:00:00Z
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/evidence/m_bound_negative_conductor

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/evidence/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/evidence/m_bound_negative_conductor/m_bound_k2_40.json|m_bound_k2_40.json]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/evidence/m_bound_negative_conductor/m_bound_negative_conductor.py|m_bound_negative_conductor.py]]: ...

***

`m_bound_negative_conductor.py` with its JSON and stdout receipts —
the runnable exact check behind statement S3 on the route page (the
lemma and its one-paragraph proof are in the script's docstring). The
receipt run is

    python3 m_bound_negative_conductor.py --K-min 2 --K-max 40 \
        --output m_bound_k2_40.json

(a few minutes; exact integers only; exit 0 = RESULT SOUND, which also
requires a nonempty `D(C) < 0` stratum on the given bounds). It
re-derives the census tuple rule independently of the sibling scans,
partitions on the sign of `D(C)` (the total, 5,705,210 tuples, equals
the S1/S2 fit + held-out census exactly — same rule, independent loop),
and asserts on every `D(C) < 0` tuple both conclusions of S3:
`D(C') > 0` and `m - 1 <= M(k, h, k', h')`. Tightness is counted, not
assumed: the bound is attained on 39,048 tuples, so it is exact where
it bites.

`m_bound_negative_conductor.py` has no standalone `main.py` or
`# evidence: entry` declaration here; the parent `evidence/main.py` runs it
at `K = 2..30` with output directed under `output/`.
