---
name: spine_potential/L527_g1_tower_kill/leads/undercut_clearance_dictionary/evidence
desc: |
  Two independent exact-arithmetic checks:
  independent_converge_check.py re-derives blocks (A)-(D) on a
  1,523-seed battery (1,719 sources, 1,145 undercuts; three mutation
  controls firing); pd_block_chain.py verifies
  the pd-block chain clauses (i)-(v) — block prefixes, attainment, the
  J-drop dictionary, the exact bank identity, the telescope — on its
  own 1,526-orbit battery plus the staircase probe, four mutation
  controls firing. main.py runs both and exits 0 iff both PASS lines
  print.
tags: []
sources: []
created: 2026-07-30T12:56:59Z
updated: 2026-07-30T12:57:41Z
---

# spine_potential/L527_g1_tower_kill/leads/undercut_clearance_dictionary/evidence

[[spine_potential/L527_g1_tower_kill/leads/undercut_clearance_dictionary/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/undercut_clearance_dictionary/evidence/independent_converge_check.py|independent_converge_check.py]]: ...

[[spine_potential/L527_g1_tower_kill/leads/undercut_clearance_dictionary/evidence/main.py|main.py]]: ...

[[spine_potential/L527_g1_tower_kill/leads/undercut_clearance_dictionary/evidence/pd_block_chain.py|pd_block_chain.py]]: ...

***

Run `python3 main.py` (no arguments; a few minutes). It launches both
checks with the running interpreter and exits 0 only if
`independent_converge_check.py` prints
`INDEPENDENT CONVERGE CHECK PASS` and `pd_block_chain.py` prints
`PD-BLOCK CHAIN CHECK PASS` as their first lines. The two scripts share
no code: the first re-derives the dictionary from its stated rules
alone; the second is written from scratch against the pd-block chain
clauses.
