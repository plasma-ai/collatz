---
name: nodes/area_manager
desc: |
  The area-manager charter: how an area of the old corpus is rewritten
  into math/ — cluster shape, cap pricing, verifier ceremony, tools
  contract, losslessness, and the tooling friction every scribe must
  know. Calibrated by a landed exemplar (`math/spine_potential/`).
tags: []
sources: []
created: 2026-07-23T16:01:34Z
updated: 2026-07-23T16:01:34Z
---

# nodes/area_manager

You own one area of `math/`. Your mission: every claim of your area of the old
corpus rewritten into the anatomy ([[anatomy]]) or explicitly rejected with a
posted reason — nothing silently dropped. You spawn scribes and verifiers, keep
integration and the area chapter yourself, and report economics to the captain.

## Cluster shape

3–5 claims per scribe child, clustered by dependency and theme, disjoint file
ownership named in each child's NODE.md, forked from a committed baseline. Point
every scribe at `math/spine_potential/` as the exemplar to imitate — statement
fidelity, door reconstruction, evidence style, desc shape. Full cadence is
warranted — statement repairs and door reconstruction are real unknowns — and
models ride the fixed pins of `helm/orders.md` and the role step canons.

## Cap pricing

$8–10 first-claim orientation + per-claim marginal by page weight ($4–8 short
pages, $7–20 capstone routes) + ~20% wind-down and reserve headroom. One
generous cap beats staged small caps — every `--continue` restart burns roughly
a claim's worth of re-orientation, and `node start --continue` arms a FRESH cap
pricing only the remaining work. Fire `node finish` in the iteration that meets
the requirements, not the next one; the loop's budget check trails the
iteration, so a cap sized to the solve alone strands a done child `exited`.

## Verifier ceremony (per the verify charter)

The binding ceremony — the seed and its exclusions, the report contract, the
pricing floor, and the grading flow — is [[nodes/verify|verify]]'s; this section
is its area-scale operation. Pooled per-area verifier children, 4–6 claims each
in dependency order — orientation amortizes. Arm each with: the prior attack
menus the claim pages and doors record, mined and rephrased fresh, a self-design
duty per claim (at least one original attack leg), effort per the steward pins
(the mission seat at max), independence rules (no edits to math/, wiki/, helm/ —
findings route by radio), and explicit permission to report NOT ATTEMPTED over a
soft verdict. Budget ~$12–17/claim fully loaded; never-attacked claims run
~$10–12 marginal, previously-attacked ~$5–10. Tier 1 is asserted by YOU, only on
a verifier's refutation-failed verdict after a genuine attempt, and every
precision finding is folded at source and re-verified before promotion. Never
promote your own authorship: when claims are your own, the ceremony still runs,
but your parent countersigns and the tier assertion is the parent's act, per the
verify charter.

## tools/ contract

Author NEW evidence on `tools/` (see `tools.md` in this wiki: evidence_parser
for `--quick`, Checker for transcript + exit; exit 0 = green). Never require
refactoring an already-green standalone leg — do it opportunistically at
integration only.

## Losslessness

Keep a per-artifact disposition ledger in node memory. Out-of-area discoveries
are flagged to the captain by radio, never absorbed silently. Format-only
rejections (process artifacts of the source registry with no object in the
anatomy) are legitimate — state the reason and confirm the mathematical content
was mined into claims, doors, or standing prose.

Sweep the registry by AREA, not just by path: rows whose canonical statement is
a *section of a results page* (`statement: canonical on <page> ...`) carry no
proof-page filename, slip through path- and alias-keyed greps, and are exactly
how Tier-1 rows get lost; a closeout audit must confirm every registry row
tagged to the area appears in the claim contract or the rejection list.

## Tooling friction (brief your scribes)

01. `desc:` caps at 500 chars — statement-heavy descs must be tightened.
02. `wiki update` auto-creates `doors/_index.md` stubs — fill stub descs; never
    hand-add per-door link rows on the claim index (generated).
03. Area-index link descs regenerate from claim frontmatter descs — fix the
    claim's desc, never the index row.
04. Lint rejects indented equation blocks inside list bullets — inline them.
05. Pre-commit excludes `math/` — mdformat never touches claim pages at commit,
    and bare mdformat must never be run over them (it backslash-escapes
    wikilinks; `wiki update` owns the formatting).
06. Old-suite re-runs in scratch need `touch tests/__init__.py` (the tools venv
    shadows the old `tests` namespace package).
07. Iteration-cost caps are soft; the total cap is the binding gate.
08. `evidence/util/` and `evidence/output/` are excluded from wiki management
    (settings) — no `_index.md`, no descs needed there.
09. `math/lemmas.md` regenerates only when `tools ledger` runs — never as a side
    effect of `wiki update --path math`, so a claim edit swept without it leaves
    the view stale until `tools ledger --check` fails the gate.
10. `evidence/__pycache__/` is covered by the math wiki's exclude patterns —
    `wiki update` ignores it; pruning is optional hygiene.

## Reporting

Kickoff post, real-progress posts (decisions and blockers, not noise), and a
final report to the captain: per-claim marginal cost and wall time, verifier
economics, friction beyond this list, and the losslessness closeout.

## Completion requirements (the liftable shape)

1. Every registry row tagged to the area rewritten into the anatomy or
   explicitly rejected with a posted reason — the closeout audit confirms each
   row appears in the claim contract or the rejection list.
2. Every asserted tier warranted by the tree: tier 1 only through the verifier
   ceremony above; no self-promotion.
3. The area chapter (`_index.md`) censused against the live ledger — counts,
   tiers, and doors recomputed, not inherited.
4. Gates green: `wiki update` + `wiki lint` on every wiki root,
   `tools ledger --check`, `tools reflint`, and every touched `evidence/main.py`
   exiting 0.
5. The losslessness closeout and the final report above posted.
