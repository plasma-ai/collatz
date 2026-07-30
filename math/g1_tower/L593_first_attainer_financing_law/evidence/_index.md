---
name: g1_tower/L593_first_attainer_financing_law/evidence
desc: |
  Machine evidence for the financing identity and its localization
  corollary: the exact cross-check of the three faces (first-attainer
  form, record-ledger form, terminal-spike form) on common seeds with
  mutation controls, the one-line derivation of the spike
  localization from the first-attainer identity, and the entry point
  pinning the two exhaustive bounds of record.
tags: []
sources: []
created: 2026-07-30T02:50:00Z
updated: 2026-07-30T02:57:02Z
---

# g1_tower/L593_first_attainer_financing_law/evidence

[[g1_tower/L593_first_attainer_financing_law/_index|..]]

[[g1_tower/L593_first_attainer_financing_law/evidence/localization_note|localization_note]]: The one-line derivation of the spike localization from the
first-attainer identity: for consecutive pd anchors i < j with h
the anchor immediately before j, 3d_j - 2g_h = Q_i + 2(e_h - e_i),
replacing the carry-finiteness and last-maximizer detour and
stopping exactly at the divergent-orbit spike ban.

[[g1_tower/L593_first_attainer_financing_law/evidence/main.py|main.py]]: The entry point: runs probe_cluster.py at the two bounds of record
(seed-max 20000 and 100000) and requires, beyond the probe's own
GREEN verdict, that the card's recorded totals reproduce exactly.

[[g1_tower/L593_first_attainer_financing_law/evidence/probe_cluster.py|probe_cluster.py]]:
The three-face cross-check on common seeds: for every tested anchor —
including the zero-clearance face, where both clipped formulas hide the
identification (witness seed 259, anchor time 0) — the first later pd
anchor is the first future maximizer and the first-attainer clearance
formula holds; the record-ledger identity holds on every maximal
positive-clearance stretch; carrying to the terminal reset yields the
deferral-inflated spike; and every hop obeys the signed congruence exactly
and not modulo one extra power of two — five independent mutation controls
must fire or the run fails loud.

***

The probe takes its bounds on the command line (`--seed-max`, `--step-cap`,
`--tail-steps`) and is fail-loud: any identity failure, any anchor whose
financing attainer is not the first later pd anchor, or any mutation control
that does not fire exits nonzero. `main.py` pins the two bounds of record
and additionally requires the card's totals to reproduce exactly; run the
probe directly to explore other bounds.
