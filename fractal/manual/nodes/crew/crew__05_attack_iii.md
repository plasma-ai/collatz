---
name: nodes/crew/crew__05_attack_iii
desc: |
  The detached resolve step of the crew loop — the attack's anchor
  leg: it inherits ATTACK-I's assault and ATTACK-II's verdicts, verifies
  everything it stands on at its recorded rung, then attacks to finish
  the objective, flags breakthroughs loud, stages corpus-shaped drafts
  for REVIEW, and leaves the resolution record that carries its claims
  across the step boundary.
tags: []
sources: []
created: 2026-07-25T01:15:33Z
updated: 2026-07-25T01:15:33Z
---

# nodes/crew/crew__05_attack_iii

Sixth step of the crew loop, deployed as `05-ATTACK-III.md`: the attack
sequence's anchor leg. It runs with `detached: true` on `agent: claude`,
`model: claude-fable-5` at `effort: max` — dispatched to run long and alone
against the objective with the most verified ground under it of any seat:
ATTACK-I's assault, delivered cold, and ATTACK-II's claim-complete verification
and extension of it. The three attack seats carry one charge differing only by
inheritance, and this seat inherits both products — it reads the plan fresh from
disk, stands only on what it verifies, and spends everything else finishing the
job. It writes only under `$NODE_DIR/tmp/resolve/`: its entire product is the
resolution record and the staged drafts beside it — REVIEW alone opens the
corpus. The deployable step file is `fractal/nodes/crew/steps/05-ATTACK-III.md`,
a surface of the crew template fractal reads at the child's fork commit
([[nodes/node_types|node_types]], Deploying step files); this page explains that
file's purpose. Keep the source and the relevant guide consistent when behavior
changes.
