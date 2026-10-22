---
name: weaving
desc: |
  The weaving contract: how a labeled edge is written into the corpus,
  what its label owes, where an edge may and may not live, the
  dependency-row duty, the roadmap currency test, the library hook
  form, and optional navigation diagnostics. Complements anatomy.md
  (the law of labeled edges) and math_authoring.md (the CLI
  mechanics); this page is the weaving how-to, with the Collatz-specific
  rules in their own section.
tags: []
sources: []
created: 2026-07-25T06:00:00Z
updated: 2026-10-19T19:45:29Z
---

# weaving

***

Anatomy (`docs/anatomy.md`) rules that every wikilink woven between claims,
literature, and corpus states *why* — a labeled edge, never a naked link. This
page is how that edge is written so it is true, so it survives the tooling, and
so a reader can tell a load-bearing edge from a decorative one.

## The standing hunt

The weave is not only maintenance. Look for connections the work exposes: a
mechanism one claim shares with a distant one, an object two areas compute under
different names, or recorded results that may compose toward an open question.
When both ends are recorded and their relationship can be justified, preserve
that relationship as a labeled edge. A useful connection should be
understandable from the corpus without a conversation or execution log.

A proposed chain belongs in `wiki/research/`, linked to the claims it would
connect. Explain the intended conclusion, established inputs, provisional
assumptions, and missing steps; use whatever organization makes those
distinctions clear. Sustained attacks keep an editable proof sketch under
[[anatomy]], and may replace its links or decomposition. No special headings,
numbered map, or lead/route/door sequence is required. Researchers may share and
build on provisional connections with qualifications inherited downstream;
writing the link neither raises a tier nor triggers independent verification.

## What an edge owes

An asserted dependency needs a reason supported by both endpoint pages **as they
stand** — read the consuming page's proof or `statement:` to learn the role the
input plays, then read the target's statement and scope to confirm what it
supplies. A proposed bridge can be linked in research before it is proved; state
the missing implication instead of presenting it as an established edge.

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
- **Scope qualifiers are part of the reason.** Make clear whether the source
  supplies a premise, a comparison, or background, and preserve its conditions.
  Labels such as *consistency-only* or *reference-only* can help when prose has
  not already explained the role. A contextual citation does not ground a
  theorem merely because the pages are linked.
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
- **Resolve unsupported dependencies.** If a frontmatter `depends_on` row lacks
  support in the argument, inspect the mathematical use and correct the source
  when warranted. Adding a decorative link does not resolve a missing premise.
  If the connection is still conjectural, describe it that way in research.
- **Verify the name, not the echo.** An author name can denote two different
  results — corpus prose citing "Kesten" may mean Furstenberg-Kesten
  subadditivity, not the 1966 bounded-remainder theorem — so match the
  mathematical content, never the surname. And a page can name the right claim
  but the wrong door: when the stated content is missing from the named door,
  check the relevant sibling pages before concluding that the cited result is
  absent.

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
  **Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this claim's
  cell-threshold lane: the floor, strip, and determinant-certificate machinery
  L371 unifies]].
  ```

  That form round-trips `wiki update` unchanged and lints clean; the generated
  `..` breadcrumb stays exactly as the tool writes it.

- **Approaches are reached through prose.** A theory claim links to related
  research through labeled prose edges. Do not hand-add an approach to the
  claim's generated child rows: the research belongs in a different subtree.

- **Wikilink form is the explicit `/_index`, and `wiki lint` will not save you
  from a stale target.** A link whose target names a claim, door, or shelf
  **directory** without `/_index` does not resolve as a wikilink, and
  `wiki lint` fails it; a target whose page does not exist is only noted by
  `wiki lint`, and the repository gate fails on that stale-link note (the test
  is whether the target plus `.md` exists under the wiki root). Repairing this
  form is a weave task in its own right: it converts an edge that does not
  arrive into one that does, and a dependency row linked this way still reads as
  unwoven to any census. A label may wrap across lines — the corpus does this
  widely — but the target may not.

- **Wikilinks resolve within one wiki root only.** A reference from `docs/` to
  `wiki/` is a plain path, and the reference linter checks any inline markdown
  link on disk; naming a corpus path in backticks is the quiet form. Cross-root
  links between the mathematics wiki and the library use the wiki tool's
  external links, as `[[../library/...]]` and `[[../wiki/...]]`.

## The dependency-row duty

Every id in a claim's frontmatter `depends_on` is an input the claim consumes,
so each one earns a labeled body edge to that claim's index. A link into one of
the target's doors does not discharge the duty — the door is an approach, not
the claim. The house shape that carries a whole dependency list at once is a
single **Dependency roles.** paragraph below the separator, one clause per
input, grouped by the part of the claim each serves.

## The roadmap currency test

For theory claim Roadmaps, anatomy has the section rewritten in place and a
discharged item checked in the change that discharges it. Research notes are not
required to carry Roadmaps. A rewrite may fold a delivered item into the
standing prose or drop its box; folding is the step that gets skipped, so it is
the step to check:

1. **Read the item's fact, then look for it on the page.** A delivered item
   whose fact is already stated in the standing prose (or in the page's `desc:`)
   drops cleanly. A delivered item stating a fact the page states nowhere else
   is folded into the prose *before* the box is deleted. The fact most often
   lost this way is a tier warrant — the sentence recording that the claim
   survived an independent adversarial pass. Dropping it leaves the tier number
   in frontmatter with no warrant on the page, which is the one loss this
   corpus's tier honesty cannot absorb. The converse defect also occurs: a body
   sentence asserting a *lower* tier than frontmatter, left stale by a later
   promotion. Before repairing either side, read the independent verification
   record and the exact statement it covers. Git history may help locate the
   record, but does not replace the warrant retained with the claim. A weaving
   edit may repair prose when the record unambiguously warrants the existing
   tier; it never changes the tier itself. If the record is ambiguous, expose
   the unresolved warrant and investigate the relevant evidence. Do not resolve
   the ambiguity by choosing the more favorable tier; the decision to commission
   independent review follows [[verification]].
2. **Keep obligations distinct from tactics.** A necessary mathematical gap
   remains visible until it is discharged or the argument is replaced. Research
   suggestions can be revised or retired when a better approach emerges;
   preserve the reason and any independently useful mathematics. A gap may move
   onto the research page that explains it, with the claim linking to that page.
3. **Explain useful next moves.** Suggested continuations are judged by what
   they could establish, not by ease of checking a box. They do not bind future
   researchers to this decomposition. A closed claim with nothing open says so
   in one line.
4. **The section is prose plus checkboxes, never a changelog.** No dates, no
   session references, no history.

## Library hooks

A shelf catalog's card names the mathematics wiki's hooks that consume it, as
labeled edges rather than bare ids:
`[[…/L183_hercher_thm21_repair/_index|L183's in-tree Theorem 21 repair]]`, not
`(L183)`. A run of consuming claims is woven as a range with both ends linked,
so the chain is navigable from either direction. The claim side links back only
where the grounding is real — the card names a source the page actually
consumes, at the strength the page consumes it. A card whose hook is prospective
says so; a decorative literature edge is worse than none, because it invites a
reader to look for grounding that is not there.

Acquisition follows the same rule from the other side: identify the mathematical
use a new holding serves and link it to the relevant corpus material. The source
holding and extraction policy is owned by `library/_index.md`; provenance-grade
citations (page, display, equation number) are read against the PDF's own page
image. A holding that defeats page-image reading is recorded as blocked with the
conflict named, never worked around with a companion the tree does not hold.

## Fences

- `statement:`, `status:`, `tier:`, `lean:`, `id:`, and `depends_on` are never
  touched by a weave. Neither is `desc:` — it is the source of generated link
  rows, so editing it edits a generated surface. A weave that wants to correct
  mathematical content in any of these is a separate mathematical edit, with its
  own justification and applicable verification checks.
- `_proof.md`/`_refutation.md` mathematical content, `evidence/`,
  `wiki/lemmas.md`, `wiki/standing.md`, and the generated link rows above `***`
  are out of bounds.
- One lint gotcha to save a cycle: a fenced block or a **code span that wraps
  across lines inside a list item** makes the *next* bullet lint as a "Wrapped
  list marker". Keep code spans on one line inside a list, or leave a blank line
  before the following item.
- After a batch: `collatz ledger` with empty `wiki/lemmas.md` and
  `wiki/standing.md` diffs, `wiki update --path wiki` and
  `wiki lint --path wiki`, then the same pair for `--path library`, until
  silent, and the reference linter clean where the repository has one.
  `wiki update` rewrites `updated:` on every file it touches — that is the
  tool's own write, not a fence break.

## Optional navigation diagnostics

A connectivity census can locate navigation defects during a maintenance task:
for each claim page, count frontmatter `depends_on` rows that are labeled body
edges (*linked*), appear only as bare ids (*named-only*), or appear nowhere in
the body (*absent*). These are prompts to read the argument, not findings of
false mathematics or measures of research progress. There is no requirement to
run a corpus-wide census after ordinary mathematical work. Two counting rules
matter when using this diagnostic:

- `depends_on` appears in two frontmatter syntaxes, inline `[L2, L328]` and
  block form with `- L2` rows. A field regex that lets whitespace cross the
  newline swallows the first block item, silently dropping one dependency per
  block-form page.
- A door's generated breadcrumb targets its own `doors/_index`. Excluding every
  target that ends in `doors/_index` also excludes links to *other* claims'
  doors, which are exactly the substantive cross-claim edges being counted.

Use a real YAML parse and distinguish a page's own parent breadcrumb from links
to other research pages. Check the meaning of any flagged relationship before
editing it. A bare ID can be a lawful contextual citation under [[anatomy]], and
a self-contained page may need no additional edge. If reporting census counts,
derive them from the tree being described instead of quoting an old run.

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

These examples, from the collatz repository, show the forms described above when
a concrete model would help:

- `wiki/theory/g0_cycles/L80_primitive_part_effectivity/_index.md` — a
  **Dependency roles.** paragraph carrying five inputs with per-clause roles,
  plus a consistency-only literature edge that says so.
- `wiki/theory/g0_cycles/L371_t_equals_f/_index.md` — an edge routed through the
  claim that imports the source rather than at the source directly.
- `library/hercher_2023_no_mcycles_91/_index.md` and
  `library/laurent_2008_two_logs_interpolation_ii/_index.md` — source cards
  whose hooks are labeled edges, including an unheld reference-only card labeled
  as such.
- `wiki/theory/spine_potential/L315_reaching_one_iff_kills/_index.md` — roadmap
  and door prose at the shape the currency test expects.

## Collatz-specific

The rules below are specific to this repository and hold in addition to the
shared text above; a sentence that differs from the shared text says that it
governs here.

The exemplar pages named above are pages of this repository.
