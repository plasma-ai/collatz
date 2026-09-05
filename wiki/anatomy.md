---
name: anatomy
desc: |
  The corpus law: repository layout, precise claims, free-form research,
  evidence, verification tiers, source records, and naming. Binding for
  every contribution to collatz/, regardless of the tools used.
tags: []
sources: []
created: 2026-07-23T11:32:25Z
updated: 2026-09-05T00:00:00Z
---

# anatomy

`collatz/` is one mathematical wiki with three children:

- `library/` holds source digests and individual literature results.
- `research/` holds approaches, attempts, useful partial results, and dead ends.
- `theory/` holds precisely stated claims, including open and refuted claims,
  with their proofs or refutations, evidence, and independent verification.

The distinction is purpose, not maturity: an open proposition belongs in theory;
an approach to proving it belongs in research, even if it concerns only that
claim. A source result has one canonical library page, linked wherever consumed.

`lean/` holds the kernel corpus. `tools/` holds shared Python APIs, maintained
commands, generators, and required checks. Repository-root `scripts/` holds
durable standalone helpers that do not need the shared package. `wiki/` holds
repository conventions and method; none of its rules requires an agent harness.
Optional integration instructions and templates have their own home under
`fractal/`.

The corpus on `main` and public contribution branches is timeless: it states
what is known, why, and what remains unresolved. It carries no current
assignments, active budgets, run logs, checkpoints, or cleanup instructions
inherited from a previous run. Scratch and operational records belong in ignored
repository-root `tmp/` or private runtime storage, never in corpus citations.
Mathematical verification records and useful witnesses are durable evidence, not
operational logs. A fresh clone must support continuing the mathematics without
recovering someone's private runtime state.

Understand material before importing it: identify its statement, scope,
dependencies, and warranted standing, and run available executable checks.
Reorganization preserves useful mathematical content, evidence, and
obstructions; a substantive omission needs an explicit mathematical reason.
Removing duplication or run administration must not erase the only explanation,
witness, or warrant.

## Claims

A claim is a single, precisely stated mathematical proposition. Every claim gets
a folder under an area in `collatz/theory/`, at any depth: thematic organizing
subtrees are encouraged wherever related claims read as a unit. A **claim
directory** is exactly a directory named `L<id>_<slug>` whose `_index.md`
carries the matching `id:`. The ledger generator enforces the bijection and
rejects mismatches or duplicates. An **organizing directory** has a plain name,
no `id:`, and a description. Claims never nest inside claims. Reorganizing a
subtree updates its links in the same change.

```
collatz/theory/<area>/L<id>_<slug>/
├── _index.md          # required: metadata, statement, standing, roadmap
├── _proof.md          # proof, when one exists
├── _refutation.md     # refutation, when one exists
├── <freely named>.md  # supporting mathematical pages
└── evidence/
    ├── main.py        # verification entry point: exit 0 = green
    ├── util/          # claim-local Python helpers
    ├── assets/        # exact inputs: fixtures, witnesses, pinned data
    ├── verify/        # independent reports and runnable verification legs
    └── output/        # ignored, reproducible run output; never committed
```

`_index.md` frontmatter carries `id` (an immutable L-number), `statement` (exact
prose, with the map convention named), `status` (`open`, `proved`, or
`refuted`), `tier` (0, 1, or 2; absent while open), `lean` (declaration name,
when formalized), and `depends_on` (claim IDs). Coordinate new IDs with a
maintainer before allocating them; concurrent work may use disjoint allocated
blocks. An existing ID never changes or gets reused. Neither allocation nor
verification requires a particular agent role or communication system.

The optional `standing` key takes exactly one sanctioned value, `stale`: a
refuted premise has invalidated the claim's verification, so the ledger row
warrants nothing until re-verified. A stale card may carry a fragment-survival
note, with committed runnable evidence, showing that its reads consume only
fragments surviving the refutation. That analysis is useful but does not lift
the mark; independent re-verification of the dependent whole does. The claim's
body states its significance, how to verify it, current standing, and roadmap. A
refuted statement remains precise, with its reason visible.

`depends_on` declares substantive consumption, neither more nor less: a row owes
a declared edge exactly when its statement or proof consumes the cited row's
result — never for prose context, and never in the reverse direction, where the
cited row realizes this row's construction. The frontmatter graph is therefore
an index, not a census: a refutation's blast-radius sweep is defined over prose
citations — the statement and proof sites read — with declared edges as an entry
point into the sweep, never its boundary. Decorative lineage or context recorded
in `depends_on` is a defect the same way — it books exposure the cited sites do
not warrant — so lineage rides labeled links or bare-id prose instead, and a
blast-radius ruling audits the cited statement and proof sites before assigning
exposure to any declared edge.

Every claim's body carries a `## Roadmap` section describing its current
mathematical obligations and linking relevant research. Checkbox items may mark
held and open obligations; any suggested next steps explain what they would
establish. Detailed approaches live in research instead of being copied onto
claim cards. A closed claim with nothing open says so in one line.

Roadmaps are rewritten in place. They do not carry assignments, run dates,
prices, session references, or wind-down markers. An outstanding audit remains
an explicit mathematical verification obligation until it is discharged, even if
the process that produced it has ended. When a result discharges a roadmap item,
changes standing, or resolves verification debt, reconcile the owning page in
the same change: check the item, rewrite the debt sentence, and state only the
tier warranted by the accepted record. A superseding note beside incorrect
standing prose is not a repair.

`_proof.md` and `_refutation.md` are reserved for claims — only propositions
have proofs and refutations. `_proof.md` holds the claim's proof as recorded —
on a refuted-as-stated row the original argument remains the artifact of record;
`_refutation.md` holds the disproof itself — the counterexample, the
failed-premise walkthrough, the killing computation — and the two may coexist on
one claim. The canonical proof is a judgment call; alternates live as supporting
pages.

## Research

Research pages are free-form. Their useful content is the idea, its mathematical
support, the obstruction or gap, and what would resolve it. They need no fixed
headings, mandatory roadmap, promotion ladder, or campaign authorization. Review
an idea for mathematical value and search existing material before adding it;
raw brainstorming transcripts and chronological work diaries stay in scratch. If
an idea is already ruled out, sharpen or extend the existing obstruction instead
of creating a duplicate page.

**Lead**, **route**, and **door** remain optional descriptions: an observation,
a developed approach, or a way into a target. Existing folders with those names
may be retained for navigation. They are not required stages, and a funded or
unfunded assignment never changes the mathematical category of an approach.
Existing `open`/`dead` and `open`/`walled`/`dormant` status words can remain as
compact descriptions; no research page needs that taxonomy. Conditionality and
convention sensitivity belong in the prose.

A dead end states its obstruction precisely enough to prevent rediscovery and,
where appropriate, the condition that would justify reopening. Distinguish a
proved obstruction, linked to its claim, from a tentative judgment. Reopening
explains how the condition is met; it does not silently weaken or erase the old
obstruction. Correcting a mistaken obstruction is an explicit, justified change.
When a claim closes, reconcile research that the result settles while retaining
independently useful ideas and refutations.

A reformulation states its implication direction: equivalent, stronger, or
weaker but informative. An unproved bridge remains an open obligation; a
rephrasing does not acquire the target's warrant. Explain whether the idea
weakens the problem sufficiently, imports a tool, or changes vocabulary. In the
last case, name the concrete computation, theorem, or reduction the new wording
enables. A missing ingredient can itself be useful research when the page says
what must exist, what it would establish, and how one might construct it.

A proposed end-to-end argument distinguishes **held links** from **gaps**. A
held link cites the supporting claim, reads its current tier and standing, and
carries every scope qualification. A gap states the missing mathematics and
links the research or open claim that describes it. Explain how adjacent links
compose, especially where their conventions or hypotheses differ. An argument
with a gap proves nothing about its target; its established prefix has at most
the weakest warrant of its inputs. A navigation sketch is not a new claim or an
independently verified proof. When a result fills a gap, or a supporting row is
refuted or becomes stale, reconcile the map accordingly.

An assertion quantifying over objects it does not exhibit is marked as owing
reconstruction: unnamed exceptional stems, unavailable finite data, or an
unidentified exceptional set cannot serve as warrant. Research may explain the
missing reconstruction, but does not silently import the conclusion. Precise
results of independent value receive claim pages in theory, linked from the
research that uses them; speculation itself carries no claim tier.

Topic-specific probes live with the research in `evidence/`, under the evidence
contract below. A probe checking an obstruction exits successfully when the
stated obstruction holds. Such probes are run when their mathematical content is
assessed; their presence does not make every exploration a global gate. Shared
or reusable maintenance helpers belong in `tools/` or repository-root `scripts/`
according to their scope.

## Evidence

`main.py` is deterministic, states what it checks, exits nonzero on failure, and
documents expected runtime. Offer `--quick` when a full run is expensive; the
default run is the full check. Every statement clause needs an evidence leg that
would fail if it were false. Any uncovered clause remains an explicit open
obligation and cannot inherit the warrant of neighboring checks. A passing
computation cannot establish a clause it never tests. For each check, be able to
name a failing input; tautological checks warrant nothing.

Every file in `evidence/` has a defined home:

- `util/` contains Python helpers.
- `assets/` holds exact inputs read by the checker: fixtures, pinned data,
  witnesses, useful finite coverage, or partial constructions. Inputs are part
  of the mathematics and open to a verifier's scrutiny, even when generated by
  an earlier search. Preserve the actual data and its scope, not just a prose
  description or success summary.
- `output/` contains only disposable files generated by a run. It is ignored and
  never committed. Captured terminal output and cached success summaries carry
  no evidentiary weight.
- `verify/` holds independent assessments and runnable verification legs,
  governed by [[verification|the independent verification contract]]. It is not
  a home for commissioning budgets, inbox transcripts, or process logs.

A claim's independent verification legs are alternative derivations or
constructions made by a fresh-context verifier. They follow the same executable
contract as `main.py`: deterministic, with failure reported by a nonzero exit.
They are frozen records, not continuously gated checks. Re-run them for
adoption, promotion, re-verification, and removal of a stale mark.

Verification legs are **maintained, never re-derived**: mechanical maintenance
of paths, filenames, comments, or self-containment is legal and recorded in Git;
the substantive checks are not quietly changed. A changed check is a new leg, or
the old leg is explicitly retired. Preserve the exact audited subject and its
attribution. If a history reset would remove a necessary source revision, retain
those exact inputs in durable assets first. Never relabel a repaired statement
as the subject of an earlier audit. Wiki-generated `_index.md` cards are
tool-owned and exempt from the evidence-file layout rule.

Where two or more independent probes carry a claim, use per-probe subdirectories
under `evidence/`, each following this contract. The top-level `main.py`
aggregates every probe and fails if any fails. Keep the probes independent and
their required inputs available.

A gate that reads cached artifacts instead of rerunning the computation it
vouches for is defective. Re-execute the relevant generators and read their
outputs; exit 0 over stale summaries certifies nothing. A checker may validate a
retained mathematical witness instead of repeating its discovery search, but
must establish the property actually claimed from that witness. If several
drivers print the same named constant, rerun every affected driver when its
statement or calculation changes and reconcile contradictory outputs. A
successful exit code alone does not establish agreement.

## Tiers

Tier is the kind of scrutiny a claim has survived, warranted by this tree alone:

- **2:** the named Lean declaration exists here, passes the axiom audit
  (`propext`, `Classical.choice`, `Quot.sound`; no `sorry`, no `native_decide`),
  and faithfully renders the claim's whole statement, confirmed by a non-author
  statement audit.
- **1:** the claim survived independent, fresh-context adversarial verification
  charged to refute it.
- **0:** the claim is recorded by its author.

Never assert a tier the tree cannot warrant. Never promote your own work. A Lean
declaration proving only a fragment is a **partial kernel warrant**: the claim
keeps its evidence-earned tier and its standing prose explicitly names the
covered scope. A populated `lean` field is not whole-statement coverage.

Verification is required when an author-recorded claim becomes a load-bearing
input: another proof consumes it, another line of work adopts it, or it is sent
for kernel formalization. Authors can continue a provisional chain in their own
line of work, provided that every dependent claim inherits the provisional
standing and the entire chain's audit debt stays visible. An unverified claim
may inform an independent line of work, but cannot support its established
results. Kernel handoff, tier promotion, and independent adoption as a warranted
premise wait for the verification verdict. Related provisional claims may be
verified as one dependency-ordered batch. Earlier review is permitted; becoming
load-bearing is the minimum trigger. The complete neutral procedure is
[[verification|independent verification]].

## Generated views

`collatz/lemmas.md` (the ledger) is generated from claim frontmatter —
hand-written sources, generated views; the gate is regenerate-and-diff-empty. On
the Lean side there is no hand-maintained roster: `lake exe audit` walks every
declaration in the corpus (axiom hygiene has no opt-out and no silence), checks
the claim surface (`Collatz.L<id>.statement` / `.claim` / `.refutation`), and
emits `lean/Manifest.json`, committed and freshness-checked. Each manifest claim
row records `depends` — the kernel dependency check: the ids of the other claims
whose namespace constants the claim triple's proof closure reaches — and the
reference linter gates every recorded id against the claim page's `depends_on`,
so a page always discloses what its kernel proof rides on. A claim's `lean:`
field names a fully qualified declaration in that claim's own namespace
(`Collatz.L<id>.*`) — the cell certifies the claim's own
statement/claim/refutation triple and never points into another claim's
namespace; a card whose statement is kernel-held only by an interior theorem of
another claim leaves the cell empty and names the holding theorem in its
standing prose. The reference linter's forward check verifies the pin against
the manifest for tier-2 claims only — a `lean:` pin on a claim below tier 2 (a
partial-warrant or vocabulary-landing pin) is not covered by the forward check —
a pin naming no surfaced declaration rests on source grep, while a claim that
surfaces in the manifest has its pin gated by the backward check at any tier,
which enforces the own-namespace rule for surfaced claims; the rule binds
unsurfaced pins by the same law even though only source grep can check them.

## Library cards

The library organizes sources in folders, with a source digest in `_index.md`
and individual lemma or theorem pages where useful. Preserve original result
labels in their filenames and headings. The source digest links its result
pages; a result has one canonical statement and proof discussion, linked from
its consumers rather than duplicated. A bibliography entry or a held PDF does
not imply that all of its results have been extracted or verified.

Each source digest in `collatz/library/` carries a **read status** identifying
which statements the corpus consumes and at what depth: **unread** means the
consumed statements have not been checked against the primary text; **claims
checked** means their hypotheses and statements were read clause by clause;
**proof verified** means the proofs of the consumed statements were checked,
with links to those checks. A missing status is an open prior-art debt. A
consumer of a merely claims-checked result discloses that limitation where it
uses it. A result page can refine the source digest's coverage; it must not
imply more coverage of its source than the record establishes.

## Naming

Use underscores, never dashes. Claim IDs are `L<n>`, immutable and never reused;
claim-shaped names belong only to claim directories in theory. The mathematical
areas include `g0_cycles`, `g1_tower`, `g2_divergence`, `wall`,
`models_computation`, and `spine_potential`.

Wikilinks resolve within one wiki root. `library/`, `research/`, and `theory/`
share the `collatz/` root; cross-root references use relative Markdown links,
checked by the reference linter. Links woven between claims, literature, and
research state why the target matters. A claim mentioned as a **bare ID**, with
no linked proof-chain edge, supplies reading or interpretive context; any
substantive consumption must still be disclosed in `depends_on` and explained in
the proof. Committed content never depends on a machine-local path, a private
session artifact, or a file absent from the repository.
