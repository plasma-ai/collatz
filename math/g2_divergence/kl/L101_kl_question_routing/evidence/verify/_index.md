---
name: g2_divergence/kl/L101_kl_question_routing/evidence/verify
desc: |
  Second-route check for L101 from the fresh-context adversarial
  round: the fixed-member lift-extension probe establishing the
  live/dead dichotomy behind the Lemma-F scope sentence (dead
  zero-label O-children survive relabeling; live O-children pin the
  genuine lift), Ray-Pattern on S_W over both tracks (160 rays; the
  primary tests genuine T only), S_W planted-cycle wrap pinning,
  and the three-lift enumeration extended to K = 7, 8. Exit 0 = all
  attacks survived.
tags: []
sources: []
created: 2026-07-24T02:19:14Z
updated: 2026-07-24T02:19:14Z
---

# g2_divergence/kl/L101_kl_question_routing/evidence/verify

[[g2_divergence/kl/L101_kl_question_routing/evidence/_index|..]]

[[g2_divergence/kl/L101_kl_question_routing/evidence/verify/main.py|main.py]]:
independent re-implementation of the BX label calculus from the
claim statement alone: a fixed-member lift-extension probe
propagates each of the three lifts through the backward subtree and
checks BX3's iff at every interior point, establishing that the
Lemma-F freedom is design freedom (only the genuine lift extends on
live O-children). Also runs Ray-Pattern on S_W over both tracks
where the primary tests genuine T only, pins cycle-point necessity
at S_W's planted cycle {5, 10}, and extends the three-lift local
enumeration to K = 7, 8, past the evidence's K <= 6.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the KL-interlock band during L101's adversarial verification
round, delivered as a complete self-contained script and committed
here verbatim. It re-implements the BX label calculus from the claim
statement alone.

**What it closes.** The statement's Lemma-F scope sentence (the
three-lift freedom is design-space freedom at the step (x, O(x)),
not relabeling freedom in a fixed member) is grounded here by
machine sweep: in a fixed member the freedom survives exactly on
dead zero-label O-children, and live O-children pin the genuine
lift — the witness at genuine T, K = 2, x = 8 has both non-genuine
lifts break BX3 downstream. The lemma's for-all-members quantifier
gets its second member exercised (Ray-Pattern on S_W both tracks,
where the primary evidence phase-checks genuine T only), and the
local three-lift enumeration is extended past the primary's K <= 6.

**Runtime.** <1 s; no quick/full split (the `--quick` flag is
accepted and ignored).
