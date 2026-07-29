---
name: weaving
desc: |
  The weaving contract: how a labeled edge is written into the corpus,
  what its label owes, where an edge may and may not live, the
  roadmap currency test, the library hook form, and the per-area
  work-list the weave is measured against. Complements anatomy.md
  (the law of labeled edges) and math_authoring.md (the CLI
  mechanics); this page is the weaving how-to.
tags: []
sources: []
created: 2026-07-25T06:00:00Z
updated: 2026-07-25T06:00:00Z
---

# weaving

Anatomy (`wiki/anatomy.md`) rules that every wikilink woven between claims,
literature, and corpus states *why* — a labeled edge, never a naked link. This
page is how that edge is written so it is true, so it survives the tooling, and
so a reader can tell a load-bearing edge from a decorative one.

## The standing hunt

The weave is not only maintenance. Every seat that works the corpus is charged
to hunt connections its work exposes: a mechanism this card shares with a
distant one, an object two areas compute under different names, a recorded
result that composes with the one under attack toward a docket the chart ranks.
When both ends are recorded, wire the connection as a labeled edge then and
there — an edge that dies in a step transcript is corpus the ship paid for and
never received. The hunt binds every seat; the wiring surface does not — a seat
whose mandate stops short of claim prose (a scout's ends at its target claims'
`leads/` and `routes/`) discharges the hunt by filing the connection as a lead
on the claim it would move or raising it to its parent, never by writing prose
outside its mandate. When the connection is a chain worth real work — two or
three recorded results that, composed, would move a kill — it files as a lead on
the claim it would move, in the end-to-end map grammar where the chain runs to
the kill itself ([[anatomy]]'s map form: a numbered list, one link per entry
argued in a paragraph, held links labeled, gaps named with owners), under
[[anatomy]]'s lead law: where it points, what it rests on, what would upgrade
it. The bar for filing is the lead law's own, and tier honesty is untouched: a
hunted connection asserts navigation and possibility, never standing.

## What an edge owes

An edge is a claim about two pages. It is written only when its reason can be
stated from both endpoint pages **as they stand** — read the consuming page's
proof or `statement:` to learn the role the input actually plays, then read the
target's `statement:` or `desc:` to confirm the target really supplies it.

- **The label states the role, not the name.**
  `[[…/L73…/_index|L73 supplies the order-divisibility link]]` is an edge;
  `[[…|L73]]` is a footnote. A label that only renames its target cannot be
  false, and cannot be useful either.
- **The reason may sit in the sentence instead of the label.** A link whose
  immediately surrounding clause states the role — "of the nine exponent pairs
  that L227 proves are the only candidates", with the id itself as the link
  anchor — is already a labeled edge: the edge states why, which is what the law
  asks. Label-carried reasons are required where the prose does not carry one,
  and the **Dependency roles.** shape exists for exactly that case. Rewriting
  good prose to stuff the reason into the label twice is not a compliance step;
  it is damage.
- **Scope qualifiers are part of the reason.** When an input is consumed at
  printed strength, say so; when a source is cited for consistency and is not a
  dependency, the label says *consistency-only*; when a shelf card is
  reference-only, the label carries that word. An edge that quietly upgrades a
  consistency citation into a grounding claim is the characteristic weaving lie.
- **An edge never moves standing.** Tier language is read off the live page at
  the time of writing and never strengthened: weaving asserts navigation
  reasons, not mathematical standing. A page's tier claim is warranted by audit,
  never by connectivity.
- **Route through the consumer, not around it.** When a page consumes a source
  only through another claim's import, the edge says so — link the shelf as the
  chain behind *that claim's* imported input rather than implying the page reads
  the source directly.
- **A bare id is a legal citation with a different meaning** — anatomy's bare-id
  rule. A weave pass converts a bare id to a labeled edge only where the page's
  own prose shows a consumed input; where the page states an
  interpretive-context use, the bare id stays and the statement stays with it.
- **A posture line is a fence; a consumption paragraph beats it.** Pages declare
  dependency posture in explicit phrases — "cited as a bare id", "bare row", a
  Standing list opening "Cited in prose, outside this cluster:" — and the ids
  those cover stay unlinked under anatomy's bare-id law. But the fence covers
  only what actually reads as posture: when a separate paragraph on the same
  page shows committed consumption (a theorem of record cited "at full
  strength", a classification the verdict inherits, the face a kill closes), the
  consumption wins, the edge is written at that paragraph, and the posture line
  stays bare where it stands.
- **Pre-kill rule.** An edge whose reason cannot be stated from the two endpoint
  pages is not written. If the unstatable edge is a frontmatter `depends_on`
  row, that row is a *suspected-false dependency* — recorded for a later pose
  that repairs frontmatter with the proof stated, never silently linked to make
  the audit go quiet.
- **Verify the name, not the echo.** Two traps recur before the pre-kill
  verdict. An author name can denote two different results — corpus prose citing
  "Kesten" may mean Furstenberg-Kesten subadditivity, not the 1966
  bounded-remainder theorem — so match the mathematical content, never the
  surname. And a page can name the right claim but the wrong door: when the
  stated content is missing from the named door, read the sibling doors before
  killing the edge — the reason is often statable one door over.

## Where an edge may live

- **Below the separator, always.** The region above a claim index's `***` is
  generated from `desc:`; hand edits there are overwritten on the next
  `wiki update`. Every labeled edge lives in body prose below `***`.

- **The area edge is a separate edge, not a relabeled breadcrumb.** The parent
  breadcrumb `[[<area>/_index|..]]` is generated: the wiki CLI emits a parent
  row with the literal label `..`, so a reason-bearing label written into that
  row is destroyed by the next update. The durable form is a distinct
  below-separator edge whose label states what the chapter frames for this
  claim:

  ```
  **Area frame.** [[g0_cycles/_index|The g0_cycles chapter frames this claim's
  cell-threshold lane: the floor, strip, and determinant-certificate machinery
  L371 unifies]].
  ```

  That form round-trips `wiki update` unchanged and lints clean; the generated
  `..` breadcrumb stays exactly as the tool writes it.

- **Doors are reached through prose.** Per-door link rows written onto a claim
  index lint as broken. A claim reaches its own doors, and another claim's
  doors, through labeled prose edges.

- **Wikilink form is the explicit `/_index`, and `wiki lint` will not save
  you.** A link whose target names a claim, door, or shelf **directory** without
  `/_index` does not resolve as a wikilink — `wiki lint` does not flag it;
  `tools reflint`'s wikilink sweep does, as a dangling wikilink (the test is
  whether each target plus `.md` exists on disk). Repairing this form is a weave
  task in its own right: it converts an edge that does not arrive into one that
  does, and a dependency row linked this way still reads as unwoven to any
  census. A label may wrap across lines — the corpus does this widely — but the
  target may not.

- **Wikilinks resolve within one wiki root only.** A reference from `wiki/` to
  `math/` is a plain path, and the reference linter checks any inline markdown
  link on disk; naming a corpus path in backticks is the quiet form.

## The dependency-row duty

Every id in a claim's frontmatter `depends_on` is an input the claim consumes,
so each one earns a labeled body edge to that claim's index. A link into one of
the target's doors does not discharge the duty — the door is an approach, not
the claim. The house shape that carries a whole dependency list at once is a
single **Dependency roles.** paragraph below the separator, one clause per
input, grouped by the part of the claim each serves.

## The roadmap currency test

Anatomy rules that delivered items fold into the standing prose or drop when the
section is rewritten. Folding is the step that gets skipped, so it is the step
to check:

1. **Read the item's fact, then look for it on the page.** A delivered item
   whose fact is already stated in the standing prose (or in the page's `desc:`)
   drops cleanly. A delivered item stating a fact the page states nowhere else
   is folded into the prose *before* the box is deleted. The fact most often
   lost this way is a tier warrant — the sentence recording that the claim
   survived an independent adversarial pass. Dropping it leaves the tier number
   in frontmatter with no warrant on the page, which is the one loss this
   corpus's tier honesty cannot absorb. The converse defect also occurs: a body
   sentence asserting a *lower* tier than frontmatter, left stale by a later
   promotion commit. Before repairing either side, read the history —
   `git log -S` on the page plus the helm promotion commits decide which surface
   is stale; the repair is always to the prose (the warrant sentence), never to
   the frontmatter, and an ambiguous case goes to the tier owner instead of
   being edited.
2. **Open items are lossless.** No open item's substance may vanish. An open
   item may move onto the lead, route, or door that owns it — but only after
   reading that page and confirming it carries the substance; the roadmap points
   at leads, routes, and doors and never duplicates them.
3. **Rank what remains.** The **Next** list is moves aimed at the claim's fall,
   ranked by what each buys toward it, never by ease of the flip. A closed claim
   with nothing open says so in one line and carries no Next list.
4. **The section is prose plus checkboxes, never a changelog.** No dates, no
   session references, no history.

## Library hooks

A shelf catalog's card names the corpus hooks that consume it, as labeled edges
rather than bare ids:
`[[…/L183_hercher_thm21_repair/_index|L183's in-tree Theorem 21 repair]]`, not
`(L183)`. A run of consuming claims is woven as a range with both ends linked,
so the chain is navigable from either direction. The claim side links back only
where the grounding is real — the card names a source the page actually
consumes, at the strength the page consumes it. A card whose hook is prospective
says so; a decorative literature edge is worse than none, because it invites a
reader to look for grounding that is not there.

Acquisition follows the same rule from the other side: a new holding is bought
only when a woven edge demands a source the shelves lack, and only from
open-access print. The PDF is the canonical object. A holding that is unwieldy
or unreliable to read as page images is converted once, up front, never fought
repeatedly: `mdconvert convert <in> <out>` (mdconvert is not published — install
it from the workspace clone, editable (`pip install -e "../mdconvert[all]"` from
the repo root — the clone sits at the workspace root beside this repository) or
at least locally (`pip install "../mdconvert[all]"`); the `[all]` extra matters,
since the patch adjudication below needs the non-default converters) writes the
Markdown via its marker backend — the one converter that reconstructs display
math as LaTeX — and captures every other converter's disagreement as a git-style
patch under a hidden `.<file>/` directory beside it. Adjudicate before use: read
the patch files, settle each real disagreement against the PDF's own page image,
fold the fixes into the `.md`, then delete the patch directories. The
adjudicated `.md` is held beside its PDF as a reading companion — the PDF stays
canonical, and provenance-grade citations (page, display, equation number) are
still read against it. A holding that defeats even conversion is recorded as
blocked with the conflict named.

## Fences

- `statement:`, `status:`, `tier:`, `lean:`, `id:`, and `depends_on` are never
  touched by a weave. Neither is `desc:` — it is the source of generated link
  rows, so editing it edits a generated surface. A weave that wants to correct
  mathematical content in any of these has left its mandate and needs its own
  pose.
- `_proof.md`/`_refutation.md` mathematical content, `evidence/`,
  `math/lemmas.md`, and the generated link rows above `***` are out of bounds.
- One lint gotcha to save a cycle: a fenced block or a **code span that wraps
  across lines inside a list item** makes the *next* bullet lint as a "Wrapped
  list marker". Keep code spans on one line inside a list, or leave a blank line
  before the following item.
- After a batch: `tools ledger` with an empty `math/lemmas.md` diff,
  `wiki update --path math` and `wiki lint --path math` until silent, and
  `tools reflint` clean. `wiki update` rewrites `updated:` on every file it
  touches — that is the tool's own write, not a fence break.

## The work-list

Weaving is measured against the corpus's own connectivity census: for each claim
page, how many frontmatter `depends_on` rows are labeled body edges (*linked*),
how many appear only as bare ids (*named-only*), and how many appear nowhere in
the body at all (*absent* — the suspected-false candidates). Two counting rules
decide the numbers, and both are easy to get wrong:

- `depends_on` appears in two frontmatter syntaxes, inline `[L2, L328]` and
  block form with `- L2` rows. A field regex that lets whitespace cross the
  newline swallows the first block item, silently dropping one dependency per
  block-form page.
- A door's generated breadcrumb targets its own `doors/_index`. Excluding every
  target that ends in `doors/_index` also excludes links to *other* claims'
  doors, which are exactly the substantive cross-claim edges being counted.

Under a real YAML parse and a parent-matched door rule, the census reads clean
when every claim page's dependency rows are labeled body edges across all six
areas, every claim carries its area frame, door flags stand adjudicated under
the two overstatement classes below, and the shelf catalogs carry converted
hooks — the bare ids that remain are lawful interpretive-context citations under
anatomy's bare-id rule, each beside a real edge or a recorded reason. The census
is re-derived, never quoted: re-run it before relying on any number, and measure
fresh whenever new claims land.

Two reasons a census overstates the work, both worth checking before a page is
touched. First, **a row absent from the body is often recorded in `statement:`**
— the page is already honest, and the weave only moves the reason into the body
where a reader meets it; the rows that genuinely need frontmatter adjudication
are far fewer than the flag count. Second, **a named-only row may already be
linked in the non-`/_index` form** — a form repair, not new prose.

The door count overstates the same way, in two classes adjudicated by reading
rather than woven quiet. A door whose only substantive edge targets a **sibling
door of the same claim** reads as bare to a parent-matched census; and a
**self-contained wall or dormant program** — one whose prose reads only its own
claim's clauses, proof, and evidence — owes no outbound edge at all, because
there is no second endpoint to state a reason from. What a flagged door most
often genuinely owes is the conversion of a named-only cross-claim reference
already in its prose (a cited brick, a conditional wall's condition, a named
downstream consumer) into the labeled edge that prose justifies.

## The exemplars

Read these before drafting; they are the forms this page describes, in place:

- `math/g0_cycles/L80_primitive_part_effectivity/_index.md` — a **Dependency
  roles.** paragraph carrying five inputs with per-clause roles, plus a
  consistency-only literature edge that says so.
- `math/g0_cycles/L371_t_equals_f/_index.md` — an edge routed through the claim
  that imports the source rather than at the source directly.
- `math/library/diophantine/linear_forms/_index.md` and
  `math/library/collatz/cycles/_index.md` — shelf cards whose hooks are labeled
  edges, including a reference-only card labeled as such.
- `math/spine_potential/L315_reaching_one_iff_kills/_index.md` — roadmap and
  door prose at the shape the currency test expects.
