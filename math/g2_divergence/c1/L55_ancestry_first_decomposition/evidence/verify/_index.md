---
name: g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify
desc: |
  Second-route check for L55, preserved from the fresh-context
  adversarial verification round: clause (c) verified at every x in
  [1, 5000] and at the ray boundaries x = 2^k m -+ 1, never-returns
  checked via cycle scans and unit closure to 10^6, (a)+(e) pushed to
  500000 on the cousin, and criterion (b) rebuilt by forward
  inversion. Exit 0 = all checks green.
tags: []
sources: []
created: 2026-07-24T01:45:00Z
updated: 2026-07-24T01:45:00Z
---

# g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify

[[g2_divergence/c1/L55_ancestry_first_decomposition/evidence/_index|..]]

[[g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/main.py|main.py]]: Re-implements
everything from the statement alone (own membership oracle, own
floor-log) and attacks the sampling gaps: clause (c) at every
integer x in [1, 5000] and at every ray boundary x = 2^k m -+ 1
where the floor-log jumps, never-returns made concrete by cycle
scans plus exhaustive unit closure to 10^6, clauses (a) and (e) on
the cousin at range 500000, and criterion (b) rebuilt by forward
inversion -- a preimage construction independent of the (x -+ 1)/3
route.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the C1 band during L55's adversarial verification round and is
committed verbatim (no quick gate was needed: the full run finishes
in ~3 s and the script tolerates the `--quick` flag). It is fully
independent of the primary
[[g2_divergence/c1/L55_ancestry_first_decomposition/evidence/_index|evidence]]
harness: own membership oracle, own floor-log, everything
re-implemented from the statement alone.

**What it closes.** A verifies the clause (c) identity at EVERY
integer x in [1, 5000], both maps -- the filed evidence samples 5 x
values, so a ray-boundary off-by-one could hide between samples. B
probes exactly those boundaries, x = 2^k m - 1, 2^k m, 2^k m + 1 for
every odd 3-multiple ancestor m <= 99 and k <= 11 up to x = 200000,
both maps -- the spots where floor(log2(floor(x/m))) jumps. C makes
never-returns concrete: the cousin 5- and 17-cycles contain no
3-multiple, and unit closure holds exhaustively to 10^6 on both
maps. D cross-checks (a) and (e) on the cousin at range 500000,
beyond the filed 200000. E rebuilds criterion (b) by evaluating the
map forward on [1, 2N] and recording hits -- a preimage construction
independent of the (x -+ 1)/3 route, with odd-preimage uniqueness.

**Running it.** `python3 main.py` (~3 s; `--quick` is the same run
-- no gate needed; exit 0 = green).
