---
name: spine_potential/L528_g2_prime_top_density_kill/leads/ifs_finiteness_reformulation/evidence
desc: |
  Covering-certificate evidence: price-then-construct-then-verify a
  324,156-leaf exact congruence certificate excluding [4, 2^60] from
  the IFS attractor, an implementation-independent audit, and the
  twin sign-site control. Exit 0 = green; under a minute. Beside it,
  fd3_finiteness_probe/ carries the hostile-verification record of
  the finiteness-upgrade paragraph.
tags: []
sources: []
created: 2026-08-01T05:29:53Z
updated: 2026-08-01T07:38:16Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/ifs_finiteness_reformulation/evidence

[[spine_potential/L528_g2_prime_top_density_kill/leads/ifs_finiteness_reformulation/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/ifs_finiteness_reformulation/evidence/fd3_finiteness_probe/_index|fd3_finiteness_probe/]]: Hostile-verification record for the finiteness-upgrade paragraph:
the refute-first verdict document (all five pre-registered attacks
held; sign consumed at the strict increments) beside the exact
bounded probe it executed — 4,096 depth-12 codes, 49,152 block
hops, 45,056 tail-cylinder cuts, bounded survivor searches both
signs, twin fixed point z=4. Exit 0 = all assertions hold and the
output matches expected.json byte-for-byte; under a second.

[[spine_potential/L528_g2_prime_top_density_kill/leads/ifs_finiteness_reformulation/evidence/main.py|main.py]]: Aggregating entry point: runs util/probe.py (price, construct, self-verify; pinned SHA-256 and leaf count), util/audit.py (independent deposit-ledger/direct-hop verifier), and util/twin_control.py (the inhabited twin attractor is not falsely excluded). --quick for a bounded [4, 2^40] run.

***

`util/` holds the three probe legs (constructor, independent auditor, twin control); `output/` is exactly what `main.py` writes when it runs (git-excluded; the certificate is regenerated deterministically with a pinned hash); `fd3_finiteness_probe/` is the finiteness-upgrade verification record with its own entry point.
