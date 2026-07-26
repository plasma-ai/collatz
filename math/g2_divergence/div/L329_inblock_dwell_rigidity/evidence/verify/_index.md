---
name: g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify
desc: |
  Second-route check for L329 from the fresh-context adversarial
  round: a broad in-vivo sweep (~5000 orbits) verifying the
  run-count law per-orbit and the sharp pin CROSS-ORBIT (entries of
  different orbits sharing a (j, word) class agree mod 2^{E(word)}
  exact), a constructive Lemma T inverse at N = 25 (bit-lift
  reconstruction on 300 parity vectors), and the fence (f) greedy
  realizer-interval mechanism run for 300 letters at j = 12 and
  j = 20. Exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T04:45:00Z
updated: 2026-07-24T04:45:00Z
---

# g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify

[[g2_divergence/div/L329_inblock_dwell_rigidity/evidence/_index|..]]

[[g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/main.py|main.py]]:
broad in-vivo sweep over ~5000 odd-seed orbits verifying the
run-count law and the sharp cross-orbit pin at exact modulus
2^{E(word)} -- stronger than the E_min form the evidence tests --
plus the seam letter dichotomy checked exactly at j up to 400 where
the primary is exhaustive only to j = 12. Lemma T is exercised
constructively at N = 25 by bit-lift reconstruction on 300
deterministic parity vectors, and the fence (f) greedy
realizer-interval induction is run with exact rational endpoints for
300 letters at j = 12 and j = 20; `--quick` trims leg A's seed
range 10000 -> 2000.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the div rows band during L329's adversarial verification round,
delivered as a complete self-contained script and committed here
verbatim except two committer additions declared here: the
verifier-worktree path shim dropped, and a documented `--quick`
gate (leg A's seed range 10000 -> 2000, per the delivery note).
Class-count figures per the verifier's erratum of record: leg A's
printed "173 (j,word) classes" counts ALL classes including
empty-word (dwell-1) ones; the sharp cross-orbit pin binds over the
149 nonempty-word classes, of which 95 are multi-entry, with zero
violations over all of them.

**What it adds.** The pin is checked cross-orbit at exact modulus
2^{E(word)} (stronger than the primary's per-orbit E_min form); the
seam dichotomy runs exact at j <= 400 where the primary is
exhaustive to j = 12; Lemma T's bijectivity is exercised
constructively at N = 25 against the primary's N <= 11; and the (f)
no-word-level-cap theorem is realized 300 letters deep, far beyond
any census dwell.

**Runtime.** ~1 s either mode on an idle box (the quick gate exists
for fleet-load headroom).
