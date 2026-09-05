---
name: theory/g1_tower/L593_first_attainer_financing_law/evidence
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
updated: 2026-09-05T00:54:50Z
---

# theory/g1_tower/L593_first_attainer_financing_law/evidence

[[theory/g1_tower/L593_first_attainer_financing_law/_index|..]]

[[theory/g1_tower/L593_first_attainer_financing_law/evidence/localization_note|localization_note]]: The one-line derivation of the spike localization from the
first-attainer identity: for consecutive pd anchors i < j with h
the anchor immediately before j, 3d_j - 2g_h = Q_i + 2(e_h - e_i),
replacing the carry-finiteness and last-maximizer detour and
stopping exactly at the divergent-orbit spike ban.

[[theory/g1_tower/L593_first_attainer_financing_law/evidence/main.py|main.py]]: ...

[[theory/g1_tower/L593_first_attainer_financing_law/evidence/probe_cluster.py|probe_cluster.py]]: ...

***

The probe takes its bounds on the command line (`--seed-max`, `--step-cap`,
`--tail-steps`) and is fail-loud: any identity failure, any anchor whose
financing attainer is not the first later pd anchor, or any mutation control
that does not fire exits nonzero. `main.py` pins the two bounds of record
and additionally requires the card's totals to reproduce exactly; run the
probe directly to explore other bounds.
