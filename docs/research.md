---
name: research
desc: |
  Develop editable arguments, preserve useful partial work and obstructions,
  connect research to precise targets, source results, and evidence, and
  state the lead page format, with the Collatz-specific target identifiers,
  status words, and generated views in their own section.
tags: []
sources: []
created: 2026-09-17T00:00:00Z
updated: 2026-09-17T00:00:00Z
---

# research

***

## Homes and identities

The mathematics wiki's `research/` holds free-form approaches, unpublished
arguments, proposed connections, unresolved verification tasks, and attack
plans. Canonical source results remain in the library. New precise claims of
independent value belong in theory under [[anatomy]], including open or refuted
propositions. An exploration need not turn every observation into a claim;
existing research proofs need no bulk extraction or relabeling.

Choose a descriptive page or folder for the mathematical approach or unresolved
task, rather than its current priority or an agent assignment. Lead, route, and
door are optional descriptions, not mandatory stages. New work need not use a
`leads/` folder or a fixed template. One approach may concern several targets,
and one target may have several approaches. Preserve useful failed and
superseded records; explain their outcome and link successors instead of reusing
their identities.

Write each argument as a self-contained mathematical account with its required
evidence and ordinary source citations. Link to its canonical research page and
evidence record rather than duplicating them under a lead. Reuse an existing
lead when the target and approach coincide. Create a distinct lead when the
mathematical route or obstruction is materially different, and explain the
relationship.

Shared method or obstacle pages may be added when they have substantive content
or connect several leads. They summarize the common mechanism and its limits and
link the precise source results under [[weaving]]. Do not create empty category
trees or one lead per target. Use reciprocal body links between leads, the pages
of their targets, and shared research pages where they support useful navigation
in either direction. The wiki tool continues to own index link rows.

Priority may be recorded in prose with its current reasons. Do not turn a
priority ranking into a mathematical confidence score. Mathematical status lives
on the target's canonical page; a lead's research state never changes that
status by itself. A blocked lead may have a reviewed and useful explanation of
its gap.

## Develop the argument

State the exact target, conventions, quantifiers, and variant. Before selecting
an open target for a sustained attack, establish its current status under
[[anatomy]]. Link the current assessment of the target and explain any different
target or incomplete search. Read relevant primary literature when choosing an
attack or claiming an advance; a search alone does not certify novelty.

Every sustained attack keeps an editable proof sketch on its page or a linked
page. Scouting can precede a sketch. Explain the proposed implications, the
support for each established link, provisional premises, consequential gaps, and
the conclusion currently supported. Use the shape the argument needs;
researchers may replace its intermediate statements or entire decomposition.

Scouting names the strategic question, the sources or mechanisms compared, and
the observation that would change the next move. A supported source finding or
precise obstruction can complete a scouting commission. Once the work becomes a
sustained attack, carry its surviving arguments into the editable sketch. Use
[[approach_vetting]] for scoped tests of implications, obstructions, and
computational claims; no fixed decomposition is an entrance requirement.

A bounded commission identifies the target or exact variant, reachable inputs,
allowed reading and authored surfaces, expected consumer, resources, and useful
completion condition. Keep those operational terms outside the mathematical
page. For independent review, identify the mathematical subject by its frozen
paths and the date they were frozen (a private commission also names the pinned
revision), and separately name the permitted operating instructions and narrow
dependency-standing reads under [[verification]]. General reading links do not
enlarge a frozen review set.

Check interfaces between steps: objects, hypotheses, quantifier order,
constants, parameter ranges, and conventions. Cite source versions and precise
specializations. An author-recorded proof differs from an assumption without a
proof; composing author-recorded arguments does not confer independent review.
An implication with an unproved premise remains conditional, and a sketch with
unresolved gaps does not prove its unconditional target.

Provisional work may be retained and reused with these qualifications visible,
including across contributors and lines of work. Completing or sharing an
intermediate argument does not automatically require independent review. Attack
first and state the qualifications of each result. Spend on verification, an
independent review or a Lean construction, only once a result becomes
load-bearing, is about to be built on or contested, or is claimed as a solution,
never on every partial result. Lean used for discovery is not verification
spending. Commission review when pivotal uncertainty threatens substantial
wasted effort on a meaningful route, choosing the scope that addresses that
uncertainty under [[verification]]. A new proof or disproof claimed to resolve
the target problem requires independent scrutiny of the whole conclusion before
acceptance as a solution. Keep one current account of what review actually
covered. Review of a plan or artifact inventory does not verify the proposed
mathematics.

Move between constructions, examples, counterexamples, and general arguments.
Check boundary cases, signs, uniformity, and exchanges of limits where they
could change the next move. State what an experiment distinguishes and what it
cannot prove; finite passing samples leave universal claims open. Explain
dependence between samples before using their counts for statistical inference.
Exploratory patterns are discoveries, not predictions made before observation.
Evidence follows [[evidence]]; neither Lean encoding nor a filing checklist is
required before investigating an idea.

A reformulation states its implication direction: equivalent, stronger, or
weaker. Explain which construction, estimate, operation, or theorem it enables.
Giving the difficult assumption a new name leaves it unproved. New routes need
not fit existing decompositions, and counts of claims or completed checks do not
measure progress toward the mathematical target.

## Partial progress and failures

Preserve useful partial results, exact witnesses, conditional arguments, and
failed approaches. A counterexample refutes an implication only when it meets
the hypotheses and defeats the conclusion. A defective proof leaves its target
unresolved; failure of one route does not prohibit an entire research direction.
Cost bounds constrain their specified mechanism and resource model, not every
possible proof.

A dead end explains its obstruction precisely enough to prevent rediscovery,
distinguishes a proved obstruction from a tentative judgment, and states what
would justify reopening it. Preserve narrower surviving results. A correction to
an old obstruction must explain why it was wrong; do not silently erase or
weaken it.

For a missing input or access gap, identify what was checked, what remains
missing, and the next useful recovery or verification action. For a proposed
construction, provide the object or justify its existence and every property the
argument consumes. Naming a desired witness leaves an obligation.

Keep useful next investigations with their required inputs and what a positive
or negative outcome would establish. Separate routine reconstruction from new
mathematics. When a premise changes or a gap closes, reconcile the owning
argument and affected reviews, retaining valid alternatives and conditional
results. Explain superseded directions in place; current records and exact
historical assessments follow [[evidence]].

Operational assignments, model routing, pass counts, budgets, and coverage
ledgers belong in local working storage. Mathematical dependencies, failed
routes, source qualifications, and plans needed by later researchers belong
here.

## Updating and checking

When a source, target, or key premise changes, assess dependent leads and mark
affected reviews as needing rechecking until rechecked. Close a lead only with
its actual outcome: resolved, refuted, superseded, or no longer applicable. A
refuted route can remain valuable evidence for another lead.

Before integrating a lead, verify target identifiers and link destinations,
exact source versions, the separation of claims from proposals, and the scope of
its review labels. Regenerate affected generated views and run every wiki root
when changing shared guidance. Structural checks do not establish mathematical
truth.

## Lead pages

A lead page is the `_index.md` of a folder directly under a `leads/` folder,
never the `leads/` folder's own index. It records one route and carries the lead
metadata below in its frontmatter, with the ordinary frontmatter under
[[anatomy]]. Whether a lead page also carries a target field, and which, is
stated in the repository-specific section at the end of this page.

- `research_state`: `candidate`, `ready`, `blocked`, `deferred`, or `closed`. A
  candidate needs assessment; ready means a bounded next investigation has its
  necessary inputs; blocked means a stated prerequisite is missing; deferred
  means a known next investigation is reserved for later work, and the page
  records the reason, which one run's choice is not; closed names its outcome:
  resolved, refuted, superseded, or no longer applicable. A dead lead with an
  obstruction record and a reopening condition counts as refuted. Current
  activity on a lead is operational state and belongs in local working storage.
- `review_status`: `unreviewed`, `reviewed`, or `needs_update`. It describes the
  route the folder records. Reviewed means a retained independent review, named
  in the body by path, covered that route as the page stated it on the review's
  date; a review of a component result only leaves the page unreviewed, and the
  body names those reviews. `needs_update` means a record or grade asks for a
  change, or the reviewed text or a premise it relied on has changed since; a
  mechanical edit that convention 9 or [[evidence]] allows (a path move, or
  removing a commit id, hash or name) does not change the reviewed text.
- `last_reviewed`: optional. A retained date is provenance, not a substitute for
  current review scope. Do not add dated activity entries after each review.

The one-off audit `collatz lead-audit` ([[tools]] "One-off audits") checks these
keys and their vocabulary, reading `last_reviewed` as a calendar date
`YYYY-MM-DD`, a target field as a nonempty list of distinct positive integers,
and a closed lead's `desc` as beginning with `Closed (<outcome>): ` (the outcome
one of the four named above), a prefix no unclosed lead's `desc` carries.

A strong route that lives on a route or door page gets a lead page in its
collection's `leads/` folder, linking the route page. A run's ranking of leads
stays a private file outside the repository.

## Collatz-specific

The rules below are specific to this repository and hold in addition to the
shared text above; a sentence that differs from the shared text says that it
governs here.

A target identifier is a claim ID `L<n>`, looked up in the generated ledger
`wiki/lemmas.md`. The current assessment of a target is the standing prose on
its claim card; `wiki/research/frontiers.md` maps the open directions and
obstructions across the mathematics wiki and is the shared obstruction map, and
there are no separate method or obstacle folders. Existing `leads/`, `routes/`,
and `doors/` folders under research topics may be retained for navigation under
[[anatomy]].

### Lead metadata

A lead page carries no target field: its targets are the claim IDs its body
names and links. The optional `status:` word (`open`, `dormant`, `walled`,
`dead`, or `complete`) remains only on a research page that carries no lead
metadata, a route or door page, as a compact description under [[anatomy]]; a
lead page carries `research_state` and `review_status` in its place, and no
research page needs a `status:` word.

Changing shared guidance affects the wiki index rows, which `wiki update`
rewrites on each of the four wiki roots (`wiki/`, `library/`, `docs/`, and
`campaign/guides/`), each followed by `wiki lint`. The claim views
`wiki/lemmas.md` and `wiki/standing.md` are regenerated by `collatz ledger`, and
`lean/Manifest.json` by `lake exe audit`, under the generated-views rules in
[[anatomy]].
