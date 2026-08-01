---
name: spine_potential/L528_g2_prime_top_density_kill/leads/ifs_finiteness_reformulation/evidence
desc: |
  Covering-certificate evidence: price-then-construct-then-verify a
  324,156-leaf exact congruence certificate excluding [4, 2^60] from
  the IFS attractor, an implementation-independent audit, and the
  twin sign-site control. Exit 0 = green; under a minute.
tags: []
sources: []
created: 2026-08-01T05:29:53Z
updated: 2026-08-01T05:29:53Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/ifs_finiteness_reformulation/evidence

[[spine_potential/L528_g2_prime_top_density_kill/leads/ifs_finiteness_reformulation/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/ifs_finiteness_reformulation/evidence/main.py|main.py]]: Aggregating entry point: runs util/probe.py (price, construct, self-verify; pinned SHA-256 and leaf count), util/audit.py (independent deposit-ledger/direct-hop verifier), and util/twin_control.py (the inhabited twin attractor is not falsely excluded). --quick for a bounded [4, 2^40] run.

***

`util/` holds the three probe legs (constructor, independent auditor, twin control); `output/` is exactly what `main.py` writes when it runs (git-excluded; the certificate is regenerated deterministically with a pinned hash).
