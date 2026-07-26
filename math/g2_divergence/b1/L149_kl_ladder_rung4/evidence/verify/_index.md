---
name: g2_divergence/b1/L149_kl_ladder_rung4/evidence/verify
desc: |
  Second-route check for L149, preserved from the fresh-context
  adversarial verification round: parses every pinned constant from
  _proof.md text, re-derives all 54 term tables from scratch,
  verifies the PINNED weights (integer-sound, within 1e-9 of
  target), recomputes all 54 margins exactly, re-certifies both c_4
  arms with tightness, and adds sup-weight frontier certification
  (both filed frontier failures genuine at certified UPPER-bound
  weights). Exit 0 = all checks green.
tags: []
sources: []
created: 2026-07-24T02:20:00Z
updated: 2026-07-25T00:56:51Z
---

# g2_divergence/b1/L149_kl_ladder_rung4/evidence/verify

[[g2_divergence/b1/L149_kl_ladder_rung4/evidence/_index|..]]

[[g2_divergence/b1/L149_kl_ladder_rung4/evidence/verify/main.py|main.py]]:
seven-leg harness whose pinned data (term tables, class vector,
weights, c_4) is parsed from the filed `_proof.md` text, never from
the primary evidence: re-derives all 54 term tables from the mod-81
window rule, verifies the PINNED weights (integer-sound at Q = 64 and
Q = 2048, within 1e-9 of target via two-sided 2^-80 enclosures — a
check the primary never makes), recomputes every certificate margin
exactly, certifies both c_4 arms with tightness, and certifies both
frontier failures at UPPER-bound weights, closing the primary's
one-sided frontier control. Exit 0 iff every leg passes.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the b1kl ladder tail during L149's adversarial verification round,
delivered as a complete self-contained script and committed here
verbatim except for three adjustments documented here: the
proof-page references carry the corpus's `_proof.md` filename, the
_proof.md path resolves relative to the claim folder (the script now
lives two levels below it), and a quick gate was added -- `--quick`
skips the theta = 1029/1600 sup-weight sweep (its q = 1600
enclosures dominate the runtime) while keeping the theta = 42/64
all-54-classes sweep and every other check class. It is fully
independent of the primary
[[g2_divergence/b1/L149_kl_ladder_rung4/evidence/_index|evidence]]
harness: every pinned constant (residue tables, class vector,
weights, c_4) is parsed from the _proof.md text, the term tables are
re-derived from the mod-81 window rule, and the certified integer
nth-root routine is local.

**What it closes.** Two precision findings from the round. First,
_proof.md's pinned-weight tightness remark: the primary harness
asserts 1e-9 tightness only of its own derived weights and never
checks the pinned ones -- this route verifies the pinned weights
directly (integer-sound at Q = 64 and Q = 2048, within 1e-9 relative
of target, worst 9.31e-10). Second, the primary harness certifies
the frontier failures with lower-bound weights (one-sided in the
wrong direction for a failure claim, the same finding class recorded
on L52): this route certifies both filed frontier failures at
certified UPPER-bound weights -- theta = 42/64 fails all 54/54
classes and theta = 1029/1600 fails 27/54 -- so both are genuine
rather than weight-slack artifacts.

**Running it.** `python3 main.py` (~27 s; `--quick` ~4 s per the
gate above; exit 0 = green).
