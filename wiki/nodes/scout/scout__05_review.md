---
name: nodes/scout/scout__05_review
desc: |
  The lead-grading review step of the scout loop — the pass that
  verifies the survey and probe artifacts actually exist on disk, grades
  every lead worth-a-node / worth-a-note / dead under the crude-version
  and lens-tag rules, files the graded leads ledger the parent steers
  by, and files the durable material into the target claims' leads/ and
  routes/ folders per the anatomy ladder.
tags: []
sources: []
created: 2026-07-24T21:07:58Z
updated: 2026-07-24T21:07:58Z
---

# nodes/scout/scout__05_review

Sixth step of the scout loop, deployed as `05-REVIEW.md`; it runs after
04-EXPERIMENT probes the top leads and before 06-COMMIT, pinned to agent
`claude`, model `claude-fable-5`, attached — the grading seat, its pin fixed per
[[nodes/steps|steps]]. It is the scout's lead-grading pass, the contrast case to
the crew loop's ATTACK-II: ATTACK-II re-litigates the attack product claim by
claim; this one grades leads on the merits. Its product is twofold: the graded
ledger in node memory the parent steers by, and the durable entries filed into
the target claims' `leads/` and `routes/` folders per [[anatomy]]'s ladder. No
AUDIT follows it: the scout produces leads, not verified claims, and this step
is the loop's only checking layer. Its first binding rule — a verdict on a crude
version of an idea is not a verdict on the idea — is doctrine, not local
convention: the Entropy section of `helm/doctrine.md` is its source. The
deployable step file is `nodes/scout/steps/05-REVIEW.md`, a surface of the scout
template fractal reads at the child's fork commit
([[nodes/node_types|node_types]], Deploying step files); this page is that
file's doctrine, and a change to the step lands in both in one commit.
