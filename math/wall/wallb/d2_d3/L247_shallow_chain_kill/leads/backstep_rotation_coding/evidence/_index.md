---
name: wall/wallb/d2_d3/L247_shallow_chain_kill/leads/backstep_rotation_coding/evidence
desc: |
  Probe for the rotation coding: the exact branch identity and both
  exact normalized maps on every legal odd backstep below 40000
  (13332 instances), the rational shadow facts, the
  realized-versus-pure-rotation 20-symbol word agreement under mod-9
  unit-child steering at the 2^200 scale (267 agree, 0 disagree, 133
  skipped where no steering exists), and max deep run 2 realized and
  pure. A computation record for a lead — it prints its counts and
  exits 0; it gates no claim.
tags: []
sources: []
created: 2026-07-27T18:41:15Z
updated: 2026-07-27T18:41:15Z
---

# wall/wallb/d2_d3/L247_shallow_chain_kill/leads/backstep_rotation_coding/evidence

[[wall/wallb/d2_d3/L247_shallow_chain_kill/leads/backstep_rotation_coding/_index|..]]

[[wall/wallb/d2_d3/L247_shallow_chain_kill/leads/backstep_rotation_coding/evidence/main.py|main.py]]:
The probe entry point: exact-arithmetic legs L1-L4 (branch identity and maps,
rational shadow, steered word test at 2^200, max deep run) with every count
pinned; prints JSON and exits 0.

***

Run `python main.py` from this directory (stdlib only; fractions and
json). Exact integers and Fractions on every claim-bearing path; the
pinned counts fail loudly on any regression. The printed VERDICT
states the rung in full: a lead's computation record, not a proof of
any open clause.
