---
name: g2_divergence/b1/L81_power_law_size_floor/evidence/verify
desc: |
  Second-route check for L81, preserved from the fresh-context
  adversarial verification round: a sterile-root NEGATIVE control
  (Pred(y) = the bare ray exactly for 3 | y, so the L81 floor shape
  fails at sterile roots at t = 2^40 — the discriminator the primary
  evidence lacks), fertility of the bridge root exhaustive to 10^7,
  a 201-root wide battery (every odd m <= 401) to X = 2^16, the L40
  interface echo, and trivial-cycle/composition-law probes. Exit 0 =
  all attacks survived.
tags: []
sources: []
created: 2026-07-24T02:19:14Z
updated: 2026-07-24T02:19:14Z
---

# g2_divergence/b1/L81_power_law_size_floor/evidence/verify

[[g2_divergence/b1/L81_power_law_size_floor/evidence/_index|..]]

[[g2_divergence/b1/L81_power_law_size_floor/evidence/verify/main.py|main.py]]:
adds the discriminating negative control the primary lacks: for
3 | y, Pred(y) is proved to be exactly the ray {2^k y} by residue
arithmetic, and the L81 floor shape is shown to FAIL at a sterile
root at t = 2^40 by pure integer comparison, so fertility is
established as load-bearing. Also checks bridge oddness-forcing and
fertility exhaustively to 10^7 (the evidence stops at 2e5), runs the
floor battery over all 201 bridge roots (every odd m <= 401) to
X = 2^16, echoes the L40 interface certificates, and probes the
trivial cycle and the Step-3 composition law.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the b1 ladder-tail band during L81's adversarial verification
round, delivered as a complete self-contained script and committed
here verbatim. It is fully independent of the primary
[[g2_divergence/b1/L81_power_law_size_floor/evidence/_index|evidence]]
harness: the bridge residue identity is re-derived rather than
sampled, and predecessor counts are taken by direct map enumeration.

**What it closes.** The primary harness has no negative control: its
floor sweep at X = 2^18 is structurally incapable of distinguishing a
power floor from the log-only count of a sterile root (the floor
shape holds at t = 2^18 even for a ray-only count and first fails
near t = 2^40). Leg B proves Pred(y) is exactly the ray for 3 | y and
exhibits the floor's failure there by pure integer comparison —
fertility is THE load-bearing hypothesis, now discriminated. Leg C
widens the root battery from 6 roots to all 201 bridge roots in
range.

**Runtime.** ~2 s; no quick/full split (the `--quick` flag is
accepted and ignored).
