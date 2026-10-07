---
name: theory/g2_divergence/b2/L49_two_track_witness/evidence/verify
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
updated: 2026-10-07T22:39:57Z
---

# theory/g2_divergence/b2/L49_two_track_witness/evidence/verify

[[theory/g2_divergence/b2/L49_two_track_witness/evidence/_index|..]]

[[theory/g2_divergence/b2/L49_two_track_witness/evidence/verify/main.py|main.py]]: ...

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the b2/tao band during L49's adversarial verification round from
the statement alone (no evidence code reused) and is committed here
verbatim (the docstring's proof-page filename updated to the
corpus's `_proof.md` name, the only edit). It is fully independent
of the primary
[[theory/g2_divergence/b2/L49_two_track_witness/evidence/_index|evidence]]
harness.

**What it closes.** The sweep computes the exact discrepancy
suprema over EVERY N <= 30000 at k <= 13 for S_W, S_W', and S_W(m)
with m in {3, 4, 13} (m = 13 machine-tested nowhere else). It checks
S_W and S_W(m) against the bound 2 of the proof's two-deltas count and
S_W' against its stated bound 8, which comes from the S_W' sandwich,
not that count (the primary evidence observes a maximum deviation of 3
for S_W'). The review recorded the suprema 4095/2048, 16379/8192 and
16381/8192, each just under 2, without assigning them to the five
sweeps; no sweep found a deviation above its bound, so both bounds
hold over the swept range and the recorded values show the bound 2
nearly attained there. The analytic recount reproduces interval
counts from Lemma-T residue classes with no orbit simulation,
matching direct simulation at all k <= 10 over awkward N values.

**Running it.** `python3 main.py` (~9 s; the `--quick` flag is
accepted and ignored -- the sweep is the content; exit 0 = green).
