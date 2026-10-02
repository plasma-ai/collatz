---
name: theory/g2_divergence/c1/L153_offset_sum_telescope/evidence/verify
desc: |
  Second-route check for L153 from the fresh-context adversarial
  round: a fresh a = 2 tail witness (endpoint 9 = 3^2, product
  exactly 3^8/2^13) testing the dichotomy class the pinned a = 1
  tails skip, an independent enumeration 3.5x larger than the filed
  one (29,920 chains, both signs), and a cycle census to 10^5 both
  signs by a different method. Exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T02:19:14Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/c1/L153_offset_sum_telescope/evidence/verify

[[theory/g2_divergence/c1/L153_offset_sum_telescope/evidence/_index|..]]

[[theory/g2_divergence/c1/L153_offset_sum_telescope/evidence/verify/main.py|main.py]]: ...

[[theory/g2_divergence/c1/L153_offset_sum_telescope/evidence/verify/statement_fidelity_bfff36c3/_index|statement_fidelity_bfff36c3/]]: Independent whole-statement fidelity audit of `Collatz.L153.claim` at
subject revision bfff36c3: the reviewer's report (verdict
refutation-failed, three non-conjunct sentences filed as findings)
and the separate grader's grade (PASS, tier 2 asserted conditional
on the clean gate), both by fresh-context sessions identified by
role and model, with the gate recorded at filing.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the c1 MI band during L153's adversarial verification round,
delivered as a complete self-contained clean-room script and
committed here verbatim.

**What it closes.** The filed evidence's pinned tails all sit in the
a = 1 dichotomy class; the a = 2 witness here exercises the a >= 2
class including sterile-endpoint termination. The enumeration and
cycle-census legs re-earn the filed identities at 3.5x the volume by
structurally different code (the census by set-based orbit detection
rather than step-bounded search).

**Runtime.** ~1 s; no quick/full split (the `--quick` flag is
accepted and ignored).

**Fidelity record.** `statement_fidelity_bfff36c3/` is the record of the
independent whole-statement fidelity audit of `Collatz.L153.claim` that,
with the kernel proof and the non-author clean-checkout gate run at
filing, warrants tier 2 only once the grade's L25 condition holds; the
acceptance is out of force while it does not, and the card is
author-recorded (tier 0). `main.py` here is a reviewer leg without a
report or grade and confers no tier.
