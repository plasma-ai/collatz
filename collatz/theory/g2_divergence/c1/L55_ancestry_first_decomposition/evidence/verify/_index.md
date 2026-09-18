---
name: theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify
desc: |
  Independent verification records for L55: refutation_review_4b32b39b7/
  holds the fresh-context refutation-charge whole-claim review at subject
  revision 4b32b39b7 -- the reviewer's report (verdict refutation-failed)
  with its attack leg and seven planted controls, and the grade (PASS; the
  tier-1 acceptance) with the grader's spot-check -- the record the card's
  tier 1 cites; beside it, the earlier second-route leg main.py, retained
  without a report or grade and conferring no tier.
tags: []
sources: []
created: 2026-07-24T01:45:00Z
updated: 2026-09-18T21:00:00Z
---

# theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify

[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/_index|..]]

[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/main.py|main.py]]: ...

[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/refutation_review_4b32b39b7/_index|refutation_review_4b32b39b7/]]: Independent refutation-charge whole-claim review of L55 at subject revision
4b32b39b7: the reviewer's report (verdict refutation-failed; four findings,
none load-bearing) and the separate grader's grade (PASS; the tier-1
acceptance in force from its filing), both by fresh-context sessions named
by role and model, with the reviewer's attack leg and its two logs, the
seven planted controls with driver and log, and the grader's spot-check
with its output; the record L55's tier 1 cites.

***

The verification lane for L55. `refutation_review_4b32b39b7/` is the
record of the graded fresh-context review of the whole statement, proof and
evidence as they stand at `4b32b39b7`; its filing page names the subject
revision and paths, quotes the verdict and the grade, identifies the
reviewer and the grader by role and model, records the dependency rows as
the report read them and as the live ledger reads them at this filing,
states the reviewer's disclosed exposures and the grader's rulings on them,
gives the rerun line of each leg with its exit code, and discloses the
filing edits. The grade's PASS is the tier-1 acceptance in force; the card
records tier 1 citing the grade and asserts none of its own. The file
beside that record predates it and confers no tier: `main.py` is the
retained harness of an earlier fresh-context review whose report and grade
were not retained, and the grader ran it as a check outside the reviewer's
subject (exit 0; 335807 cousin nonmembers <= 500000). The paragraphs below
describe `main.py`.

**Provenance.** `main.py` was written by the fresh-context verifier
of the C1 band during L55's adversarial verification round and is
committed verbatim (no quick gate was needed: the full run finishes
in ~3 s and the script tolerates the `--quick` flag). It is fully
independent of the primary
[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/_index|evidence]]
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
