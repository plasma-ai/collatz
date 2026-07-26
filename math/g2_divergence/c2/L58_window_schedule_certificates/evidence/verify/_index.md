---
name: g2_divergence/c2/L58_window_schedule_certificates/evidence/verify
desc: |
  Second-route check for L58 from the fresh-context adversarial
  round: an independent flow engine written from Definition G1's
  specification (not the evidence code) reproducing the k = 2
  windowed row from scratch (identical exact r both signs,
  r^2500 >= Bhi^917), Lemma C clean on the fresh bases tree_+1(7)
  and tree_+1(11), and the k = 1 emptiness frontier extended to an
  exhaustive D = 5 sweep (2^20 - 1 subsets x both signs).
  Exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T04:30:00Z
updated: 2026-07-24T04:28:55Z
---

# g2_divergence/c2/L58_window_schedule_certificates/evidence/verify

[[g2_divergence/c2/L58_window_schedule_certificates/evidence/_index|..]]

[[g2_divergence/c2/L58_window_schedule_certificates/evidence/verify/main.py|main.py]]: An
independent flow engine written from Definition G1's specification,
not the evidence code: E1 rebuilds the k = 2 windowed row from
scratch, both signs, through the exact integer certification
r^2500 >= Bhi^917; E2 checks Lemma C on the fresh bases tree_+1(7)
and tree_+1(11) by exact rational cross-multiplication; E3
exhaustively sweeps all 2^20 - 1 binary retirement subsets at depth
cap 5, both signs, where the filed evidence stops at D = 4. The
committer's --quick gate trims E2's element bound to 20000 and E3's
cap to the filed D = 4 frontier.

***

**Provenance.** `main.py` was written by the fresh-context verifier of the z/c2
stragglers band during L58's adversarial verification round,
delivered as a complete self-contained script and committed here
verbatim except two committer additions declared here: the
verifier-worktree path shim dropped, and a documented `--quick`
gate (E2's fresh-tree bound 200000 -> 20000, E3's exhaustive depth
cap 5 -> 4 = the filed frontier).

**What it adds.** the engine shares no code with the primary; E2
tests Lemma C on
fresh bases the record only ever ran at bases 1 and 5; E3's D = 5
exhaustive sweep is 64x the filed D = 4 frontier and the strongest
standing evidence for P2's persistence beyond its proof range.

**Runtime.** ~0.5 s (`--quick`), ~30 s (full; E3's 2^20 subsets dominate).
