---
name: state
desc: Current pooled-verification docket position, durable verdict facts, and harness conventions.
tags: [verification]
sources: []
created: 2026-07-31T07:15:58Z
updated: 2026-07-31T07:15:58Z
---

# state

The pooled docket advances next to lot 2, the L587 repaired-dossier regrade.
Lot 1 is filed **refuted-as-stated** in `report/report.md`: its corrected
\(m\ge92\) computation survived, but the pinned proof falsely states
\(\log_2(1+2^{-73})<2^{-73}\) and then drops the positive recurrence slack
without supplying an absorption argument. The exact run-length-two
recurrence calculation shows that the stated recurrence alone justifies a cap
larger by \(\varepsilon\); it does not assert that no sharper cap could follow
from additional integer structure. The printed bare-floor \(m=91\) label also
reverses the direction of a lower bound.

Each lot harness lives at `harness/lot<N>_<slug>/`, has one `run.sh`, extracts
the frozen commit itself, reruns author evidence, runs a disjoint attack, and
requires visibly failing planted controls. Dependencies are pinned in
`harness/requirements.txt`; transient environments and archive extractions
stay under `tmp/`.

The generalized audit query for every remaining lot is **formula/prose drift**:
compare each displayed formula and direction word with the exact expression
the evidence engine actually evaluates, then mutate the displayed constant or
bound direction and require an exit flip. A PASS over a repaired internal
formula does not validate a stale printed formula.
