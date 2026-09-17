---
name: theory/wall/wallb/d4_d5/L204_exclusion_ledger/evidence/verify
desc: |
  Adopted keeper harness from the fresh-context whole-row
  verification of L204 (charged to refute; verdict
  refuted-as-stated): the compound EVEN3X1 slice is one class mod
  2^(t+3) with union density 2^-(t_min+2) against the displayed
  figures, which the z-parameter set carries; plus the
  surviving-clause attacks (four-family ledger, robustness,
  frontier) and the author-evidence rerun. Exit 0 = all legs pass,
  including the checks encoding the refutation.
tags: []
sources: []
created: 2026-07-27T14:40:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/wall/wallb/d4_d5/L204_exclusion_ledger/evidence/verify

[[theory/wall/wallb/d4_d5/L204_exclusion_ledger/evidence/_index|..]]

[[theory/wall/wallb/d4_d5/L204_exclusion_ledger/evidence/verify/README.txt|README.txt]]: ...

[[theory/wall/wallb/d4_d5/L204_exclusion_ledger/evidence/verify/leg_a_ledger_enum.py|leg_a_ledger_enum.py]]: ...

[[theory/wall/wallb/d4_d5/L204_exclusion_ledger/evidence/verify/leg_b_jumpx_modular.py|leg_b_jumpx_modular.py]]: ...

[[theory/wall/wallb/d4_d5/L204_exclusion_ledger/evidence/verify/leg_c_robustness_frontier.py|leg_c_robustness_frontier.py]]: ...

[[theory/wall/wallb/d4_d5/L204_exclusion_ledger/evidence/verify/leg_d_anchors_densities.py|leg_d_anchors_densities.py]]: ...

[[theory/wall/wallb/d4_d5/L204_exclusion_ledger/evidence/verify/leg_e_verbatim_rerun.sh|leg_e_verbatim_rerun.sh]]: ...

[[theory/wall/wallb/d4_d5/L204_exclusion_ledger/evidence/verify/report.txt|report.txt]]: ...

[[theory/wall/wallb/d4_d5/L204_exclusion_ledger/evidence/verify/run_all.sh|run_all.sh]]: ...

***

**Provenance.** Written by an isolated fresh-context verifier
commissioned to refute the whole displayed L204 statement at frozen pin
`9c3fef71fe7d43a7af769ad3548a15c6e2575d9d`, reading committed bytes only
(`git archive`/`git show` from the pin, never a working tree). Adopted
here verbatim by the commissioning manager; the graded report is
preserved beside the legs as `report.txt`. The report and `README.txt`
are the verifier's documents, edited in place under convention 9: the
verifier and its branch are written by role, and the report's independence
section is reduced to its facts (no incoming-message subscriptions, no message
received, the isolation facts) without the original's messaging command
names, counts and step names; the subject revision, paths, legs, findings
and verdict are the reviewed text.
Revision `9c3fef71fe7d43a7af769ad3548a15c6e2575d9d` is not in the
repository's history. The reviewed pages at it are preserved as plain
files under `../assets/frozen_subject/`: `_index.md.txt`, `_proof.md.txt`,
`doors__index.md.txt`, `doors_minimal_budget__index.md.txt`,
`evidence__index.md.txt`, `evidence_main.py.txt` and
`evidence_output_ledger_summary.md.txt`, each mapped to its original
path in `provenance.json` there; the author program that leg E replays is the
archive in `../assets/frozen_author_rerun/`.

**What it establishes.** The refutation locus, by exact full-window
enumeration at K = 1, t_min in {7, 9, 11}: the depth-t compound slice
equals one class mod 2^(t+3), is strictly contained in (never equal to)
a class mod 2^(t+2), the union density is exactly 2^-(t_min+2) and not
2^-(t_min+1), and the z-parameter set carries the displayed figures —
the member/parameter conflation recorded in this row's Standing. Also:
the four standard families' ledger arithmetic, disjointness, the
robustness theorem's AP-tail structure, and the frontier clauses
survived attack (the refutation is confined to the compound
parenthetical and the consequence clause riding on it), and the author
evidence reruns green from pinned bytes — while never testing the
displayed clause, which is the tautology the report names. Concurring
independent evidence for the same locus lives in
[[theory/wall/wallb/d4_d5/L560_affine_collapse_repair/_index|L560]]'s evidence
(the z-versus-member regression).

**Running it.** `bash run_all.sh` (exit 0 = all legs pass; ints and
exact fractions only; per-leg rerun instructions in `README.txt`).
