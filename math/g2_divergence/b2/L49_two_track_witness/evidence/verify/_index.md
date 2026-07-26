---
name: g2_divergence/b2/L49_two_track_witness/evidence/verify
desc: |
  Second-route check for L49, preserved from the fresh-context
  adversarial verification round: an independent construction of
  S_W / S_W' / S_W(m) with an exhaustive all-N extremal sweep
  (every N <= 30000, k <= 13, m in {3, 4, 13}), an analytic
  residue-formula recount with zero orbit simulation, small-N
  boundaries, and the integer Ax2 form to 10^6. Exit 0 = attack
  fails to kill.
tags: []
sources: []
created: 2026-07-24T01:05:00Z
updated: 2026-07-25T00:56:51Z
---

# g2_divergence/b2/L49_two_track_witness/evidence/verify

[[g2_divergence/b2/L49_two_track_witness/evidence/_index|..]]

[[g2_divergence/b2/L49_two_track_witness/evidence/verify/main.py|main.py]]:
re-implements the systems from the proof prose alone (no evidence
code imported) and runs an exhaustive all-N extremal sweep of the
discrepancy D(w, N) over every N <= 30000 at k <= 13 for S_W, S_W',
and S_W(m) with m in {3, 4, 13}, plus a registry-scope probe at
m = 1, 2. An analytic recount via Lemma-T residue classes (no orbit
simulation) is matched against direct counts, small-N boundaries are
checked uniformly, and the integer Ax2 form is swept to 10^6.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the b2/tao band during L49's adversarial verification round from
the statement alone (no evidence code reused) and is committed here
verbatim (the docstring's proof-page filename updated to the
corpus's `_proof.md` name, the only edit). It is fully independent
of the primary
[[g2_divergence/b2/L49_two_track_witness/evidence/_index|evidence]]
harness.

**What it closes.** The sweep computes the exact discrepancy
suprema over EVERY N <= 30000 at k <= 13 for S_W, S_W', and S_W(m)
with m in {3, 4, 13} (m = 13 machine-tested nowhere else) -- the
observed suprema 4095/2048, 16379/8192, 16381/8192 land just under
the proof's strict-two-deltas ceiling, certifying the bound sharp
AND holding. The analytic recount reproduces interval counts from
Lemma-T residue classes with no orbit simulation, matching direct
simulation at all k <= 10 over awkward N values.

**Running it.** `python3 main.py` (~9 s; the `--quick` flag is
accepted and ignored -- the sweep is the content; exit 0 = green).
