---
name: anatomy
desc: |
  The corpus law: repository layout, precise claims, free-form research,
  evidence, verification tiers, generated views, source records, and
  naming, followed by the Collatz-specific area names and rules for problem
  pages and the library. Binding for every contribution to wiki/ and
  library/, regardless of the tools used.
tags: []
sources: []
created: 2026-07-23T11:32:25Z
updated: 2026-12-05T08:18:54Z
---

# anatomy

***

`wiki/` is the mathematics wiki, whose children include:

- `research/` holds approaches, attempts, useful partial results, and dead ends.
- `theory/` holds precisely stated claims, including open and refuted claims,
  with their proofs or refutations, evidence, and independent verification.

The library is a second wiki beside it: `library/` holds source digests and
individual literature results, and the two wikis link each other through the
wiki tool's external links (`[[../library/...]]` from `wiki/`, `[[../wiki/...]]`
from `library/`).

The distinction is purpose, not maturity: an open proposition belongs in theory;
an approach to proving it belongs in research, even if it concerns only that
claim. A source result has one canonical library page, linked wherever consumed.

`lean/` holds the kernel corpus. `tools/` holds shared Python APIs, maintained
commands, generators, and required checks; root `tests/` holds its test suite
and repository-wide checks, outside the mathematical corpus. `scripts/` holds
standalone maintenance programs run from the repository root. Root
`pyproject.toml` owns packaging and check configuration, and tracked `uv.lock`
pins the local `.venv/`. `docs/` holds repository conventions and method; none
of its rules requires AI agent tooling.

The corpus on `main` and public contribution branches is timeless: it states
what is known, why, and what remains unresolved. It carries no current
assignments, active budgets, run logs, checkpoints, or cleanup instructions
inherited from a previous run. Scratch and operational records belong in ignored
repository-root `tmp/` or private runtime storage, never in corpus citations.
Mathematical verification records and useful witnesses are durable evidence, not
operational logs. A fresh clone must support continuing the mathematics without
recovering someone's private runtime state.

Prose carries no as-of dates and no change logs. A page states what is known,
not when its author looked or how the page once read: it gives no date on which
the corpus read or checked a source that does not change, such as a printed
paper or a fixed arXiv version ("read on the page images on 2026-09-18"), no
date on a sentence that only records that a search was done, and qualifies no
statement by a date ("as of 2026-10-07"). When what is known changes, the page
is corrected in place: it never records what it used to say, when it changed or
who changed it, since git holds that history. A date stays only where it is a
fact in its own right: the date a review examined or accepted something; the
date a Lean clean check or carry-forward check ran; the date of a literature
search whose findings the page reports, found or not found, since the literature
changes ("no journal version was found in a search on 2026-09-17"); a snapshot
of an outside source that can change and that the page relies on, such as a
forum thread, a registry, a live page ("page last edited 2026-04-06") or a
repository ("its commit of 2026-09-15"), and the reading of a license page,
whether or not the release holds the file; and an outside event in the history
of a problem or a source, such as a publication, posting, submission, revision
or a problem catalog's decision, with the dates a claim page's name and a link's
`date` carry. A filed review whose subject has since changed may say so on the
owning page, without a date. When an as-of date is removed, an observation that
held only on that date ("the repository had no statement file on 2026-09-27") is
dropped or kept as a dated observation of the outside source, never restated in
the present tense as if it still holds.

Understand material before importing it: identify its statement, scope,
dependencies, and warranted standing, and run available executable checks.
Reorganization preserves useful mathematical content, evidence, and
obstructions; a substantive omission needs an explicit mathematical reason.
Removing duplication or run administration must not erase the only explanation,
witness, or warrant.

## Claims

A claim is a single, precisely stated mathematical proposition. Every claim gets
a folder under an area in `wiki/theory/`, at any depth: thematic organizing
subtrees are encouraged wherever related claims read as a unit. A **claim
directory** is exactly a directory named `L<id>_<slug>` whose `_index.md`
carries the matching `id:`. The ledger generator enforces the bijection and
rejects mismatches or duplicates. An **organizing directory** has a plain name,
no `id:`, and a description. Claims never nest inside claims. Reorganizing a
subtree updates its links in the same change.

```
wiki/theory/<area>/L<id>_<slug>/
├── _index.md          # required: metadata, statement, standing, roadmap
├── _proof.md          # proof, when one exists
├── _refutation.md     # refutation, when one exists
├── <freely named>.md  # supporting mathematical pages
└── evidence/
    ├── main.py        # verification entry point: exit 0 = green
    ├── util/          # claim-local Python helpers
    ├── assets/        # exact inputs: fixtures, witnesses, frozen data
    ├── verify/        # independent reports and runnable verification legs
    └── output/        # ignored, reproducible run output; never committed
```

`_index.md` frontmatter carries `id` (an immutable L-number), `statement` (exact
prose, with its conventions named), `status` (`open`, `proved`, or `refuted`),
`tier` (0, 1, or 2; absent while open), `lean` (the claim's own Lean
declaration, when its triple is landed; see Generated views), and `depends_on`
(claim IDs). Coordinate new IDs with a maintainer before allocating them;
concurrent work may use disjoint allocated blocks. The next free ID is one more
than the highest ID in `wiki/lemmas.md`, never a lower number that no card
holds. A block reserved for concurrent work is recorded where the maintainers
coordinate, so ask a maintainer which blocks are reserved before allocating. An
allocated ID never changes or gets reused, even when its card is no longer in
the tree. Neither allocation nor verification requires a particular contributor
role or messaging system.

The optional `standing` key takes exactly one sanctioned value, `stale`: a
refuted or no-longer-warranted premise has invalidated the claim's verification.
The row no longer warrants its prior verified standing, though qualified
provisional use remains available. A stale card may carry a fragment-survival
note, with retained mathematical evidence, showing that it consumes only
surviving fragments. That analysis is useful but does not lift the mark;
independent re-verification of the dependent whole does. The claim's body states
its significance, how to verify it, current standing, and roadmap. A refuted
statement remains precise, with its reason visible.

The optional `assumes` key takes exactly one sanctioned value, `compiler`: the
claim's own Lean proof uses `native_decide`, so the axiom audit admits compiler
axioms for it under [[compiler_trust]] after re-evaluating each one, lists them
in the claim's row of `lean/Manifest.json`, and the card says so. It requires
`lean` to name the claim's own `claim` or `refutation` declaration
(`Collatz.L<n>.claim` or `Collatz.L<n>.refutation`), sits directly before
`lean`, and is independent of `tier` and of `status`; status-to-role coherence
stays the reference linter's job. It is dropped in the change that lands a
kernel-only proof of the same declaration. The reference linter fails a card
without the key whose manifest row lists compiler axioms and whose claim surface
includes a `claim` or `refutation` declaration, and a card with the key whose
row lists none; the card's standing paragraph carries the compiler sentence
under [[compiler_trust]].

`depends_on` declares substantive consumption, no more and no less. A claim
declares an edge to another claim exactly when its statement or proof uses that
claim's result, or when its statement is written in terms of that claim's
statement or definitions: a conditional claim names the other's statement as a
hypothesis, and the standing prose says so. A claim whose statement concludes
another claim ("then L527 holds") declares no edge to it: the implication does
not use the claim it concludes, and an edge would make a proved implication
depend on an open claim. Its Roadmap names that claim instead, as the claim it
works towards. A Lean proof uses every result its proof closure reaches, one
reached only through another claim's Lean proof included. It declares none for
prose context, none for a Lean import alone, and none in the reverse direction,
where the cited claim carries out this claim's construction. The frontmatter
graph is therefore an index, not a complete census. When a claim is refuted, the
search for the claims it affects (its blast radius) runs over prose citations:
the statement and proof sites that cite it. Declared edges are an entry point
into that search, never its boundary. Lineage or context recorded in
`depends_on` is a defect for the same reason: it marks claims as exposed when
the cited sites do not warrant it. Record lineage with labeled links or a bare
ID in prose instead. Before treating any declared edge as exposed, a
blast-radius assessment audits the cited statement and proof sites.

Every claim's body carries a `## Roadmap` section describing its current
mathematical obligations and linking relevant research. Checkbox items may mark
held and open obligations; any suggested next steps explain what they would
establish. Detailed approaches live in research instead of being copied onto
claim cards. A closed claim with nothing open says so in one line.

Roadmaps are rewritten in place. They do not carry assignments, run dates,
costs, references to work sessions, or notes that work is ending. Unresolved
mathematical gaps and limitations on verification remain visible when work
stops; a change of plans does not discharge them. When a result discharges a
roadmap item or changes standing, reconcile the owning page in the same change:
check the item, rewrite the limitation, and state only the tier warranted by the
accepted record. A superseding note beside incorrect standing prose is not a
repair.

`_proof.md` and `_refutation.md` are reserved for claims — only propositions
have proofs and refutations. `_proof.md` holds the claim's proof as recorded —
on a refuted-as-stated row the original argument remains the artifact of record;
`_refutation.md` identifies what was refuted: the statement, or a supplied
argument. A counterexample or disproof defeats the statement; an invalid proof
alone leaves its truth unresolved. Preserve failed-premise analyses with that
distinction explicit. Proof and refutation records may coexist on one claim. The
canonical proof is a judgment call; alternates live as supporting pages.

## Research

Research pages are free-form. Their useful content is the idea, its mathematical
support, the obstruction or gap, and what would resolve it. They need no fixed
headings, mandatory roadmap, promotion ladder, or approval from agent tooling.
Review an idea for mathematical value and search existing material before adding
it; raw brainstorming transcripts and chronological work diaries stay in
scratch. If an idea is already ruled out, sharpen or extend the existing
obstruction instead of creating a duplicate page.

**Lead**, **route**, and **door** are optional descriptions: an observation, a
developed approach, or a way into a target. Existing folders with those names
may be kept for navigation. They are not required stages, and whether anyone is
assigned or paid to work on an approach never changes its mathematical category.
Existing `open`/`dead`, `open`/`walled`/`dormant`, and `complete` status words
can stay as compact descriptions; no research page needs that taxonomy.
Conditionality and convention sensitivity belong in the prose.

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

Every sustained attack maintains an editable **proof sketch**, on its research
page or a linked page. Exploration may find routes before a sketch exists. The
sketch states the precise target and scope, proposed argument, dependencies and
gaps, and current mathematical standing. Explain how the argument would reach
the target, including how adjacent steps compose when their conventions or
hypotheses differ. Prose is the default; no fixed headings, graph format, or
Lean development is required. Contributors may improve or replace the
decomposition, and wholly new routes are welcome.

A sketch distinguishes **held links**, **provisional premises**, and **gaps**. A
held link cites its supporting argument or claim with its actual verification
standing and scope qualifications. Distinguish an author-recorded proof from an
assumption still lacking proof. A gap states the missing mathematics and links
relevant research or an open claim when available. Shared provisional premises
are normal: state them precisely in an accessible place and expose their use in
the dependent argument. Contributors and separate lines of work may build on
them without an audit or repeated per-use disclaimers.

A composition of author-recorded proofs remains author-recorded. An argument
using an unproved premise establishes at most an implication conditional on that
premise; verifying the implication does not establish its antecedent. A sketch
with unresolved gaps does not prove its unconditional target. State what the
route does establish and what remains unsupported. Update the sketch when a
premise changes, an argument fills a gap, or a supporting result is refuted or
becomes stale, preserving valid conditional results and useful obstructions.
Closing a gap, sharing a result, or drawing a complete sketch does not itself
change a claim's tier.

An argument using an inventory, witness, exceptional set, or computed data
provides its construction or a proof of existence and of every property it
consumes. Preserve exact data needed for computational checks. Merely naming an
object with desired properties leaves an obligation; a valid nonconstructive
proof does not require displaying every element. Precise results of independent
value receive claim pages in theory, linked from the research that uses them;
speculation itself carries no claim tier.

Topic-specific probes live with the research in `evidence/`, under the evidence
contract below. A probe checking an obstruction exits successfully when the
stated obstruction holds. Such probes are run when their mathematical content is
assessed; their presence does not make every exploration a global gate. Shared
or reusable maintenance helpers belong in `tools/`.

## Evidence

`main.py` is deterministic, states what it checks, exits nonzero on failure, and
documents expected runtime. Offer `--quick` when a full run is expensive; the
default run is the full check. Every asserted clause needs a proof or evidence
of explicitly stated scope. Each computational check must test the property it
claims and fail when its specified obligations fail. A clause outside that
coverage remains unsupported by the check; a finite computation proves a broader
claim only through a justified reduction. Preserve independent mathematical
arguments for noncomputational results; do not manufacture code to stand in for
a proof. Tautological checks warrant nothing.

Every file in `evidence/` has a defined home:

- `util/` contains Python helpers.
- `assets/` holds exact inputs read by the checker: fixtures, frozen data,
  witnesses, useful finite coverage, or partial constructions. Inputs are part
  of the mathematics and open to a verifier's scrutiny, even when generated by
  an earlier search. Preserve the actual data and its scope, not just a prose
  description or success summary. A committed input is identified by its path; a
  checker does not pin it by byte hash unless the pin is on the closed gold list
  under 'Gold pins' in the
  [[verification#collatz-specific|verification contract]]. The other values the
  identity binding convention admits are tool data, the listed expected digests
  of objects a program recomputes, and an external source's commit where a
  record relies on that exact content, as that contract lists them; a held paper
  or upstream archive carries no SHA-256 line on its source card, since Git LFS
  records the size and SHA-256 of every held PDF and every file over 1 MB in its
  pointer and a smaller held file is identified by its path. Generated views
  keep whatever their tooling writes, and a verbatim copy keeps the digests it
  prints: a quotation of a source, an external URL, a transcription or retained
  copy of a third-party file, or a preserved snapshot of reviewed text. Any
  other 64-hex digest in the tree is a pin, legal only when the gold list names
  it and the page that holds it states its reason — a new pin is added to the
  list in the change that lands it.
- `output/` contains only disposable files generated by a run. It is ignored and
  never committed. Captured terminal output and cached success summaries carry
  no evidentiary weight.
- `verify/` holds independent assessments and runnable verification legs,
  governed by [[verification|the independent verification contract]]. It holds
  no review budgets, message transcripts, or process logs.

Either `util/` or `assets/` may also hold one `README.md` that says what its
files are. Neither holds a wiki page: the wiki tool does not read these folders,
so no `_index.md` is written for them; a filed record under `verify/` that has
one keeps it.

A claim's independent verification legs are alternative derivations or
constructions made by a fresh-context verifier. Computational legs follow the
same executable contract as `main.py`: deterministic, with failure reported by a
nonzero exit. Noncomputational legs retain the mathematical derivation and
attacks. These are frozen records, not continuously gated checks; the evidence
command (`collatz evidence`) runs only the legs enrolled as its entry points (a
`main.py`, or a program declared `# evidence: entry`) in its reports, which gate
nothing; [[tools]] "Evidence command contract" states which programs it starts
and which program regions it reports as coverage gaps. Re-run relevant
computational legs when assessing their content and for promotion,
re-verification, and removal of a stale mark.

Verification legs are **maintained, never re-derived**: mechanical maintenance
of paths, filenames, comments, or self-containment is legal and listed on the
record's index page; the substantive checks are not quietly changed. A changed
check is a new leg, or the old leg is explicitly retired. Preserve the exact
audited subject and its attribution. A leg names the paths it audited and the
date; it carries no commit and no hash list of the files it read, since a
history reset removes the commit and a hash list breaks under the mechanical
maintenance this paragraph permits. Every input the leg needs to rerun stays in
durable assets, or the leg is marked historical, naming the date of the text it
read. Never relabel a repaired statement as the subject of an earlier audit.
Wiki-generated `_index.md` cards are tool-owned and exempt from the
evidence-file layout rule.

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
  (`propext`, `Classical.choice`, `Quot.sound`, and the compiler axioms
  `native_decide` mints, each re-evaluated by the audit and recorded on the card
  as `assumes: compiler`; no `sorry`, no custom axiom), and faithfully renders
  the claim's whole statement, confirmed by an independent whole-statement
  fidelity audit under [[verification|the verification contract]]: a
  fresh-context review graded by a separate fresh-context grader, each given
  only its assignment, with the clean-checkout Lean gate run by a non-author at
  promotion, its report of any compiler axioms cited in the acceptance. The
  grader asserts the tier; where a separate decision record applies the grader's
  accepted judgment, that record asserts it — its decider is a non-author
  distinct from author, reviewer and grader, it cites the grade and the clean
  gate, and whoever files it supplies no tier assertion. The warrant is bound to
  the Lean tree that the dated clean gate checked, keyed to the build inputs
  under `lean/`, and carries forward over later changes to them while the
  ordinary gate passes and the claim's statement is unchanged in meaning, the
  carry-forward rule of [[verification]] "Exact subjects and durable evidence";
  a change to the statement's meaning (its declaration, a definition it reaches,
  its manifest row over every field both rows carry except `module`, or the
  card's statement field) ends coverage of the new tree until the claim is
  re-graded. A later change to the build inputs does not by itself lower the
  card: the tier field keeps the tier the warrant established, the card names
  the dated gate, and a change that ends coverage is listed on the card, without
  its date, with what it touched until a grade or decision for the claim
  re-binds the warrant. A record's own validity condition governs: when a
  condition it states ("holds only while", "takes effect only when", "falls if",
  or a condition on a premise's tier) fails, its assertion is not in force and
  the card states what its other retained records warrant; only a grader can
  waive a grader's condition, except where the carry-forward rule governs a
  later change to the Lean build inputs, or a change touches only Markdown,
  license texts or attribution records under `lean/`, or only comments in a Lean
  file. A card promoted under an earlier wording keeps tier 2 only if its
  records meet the tier law as it stands.
- **1:** the claim survived independent, fresh-context adversarial verification
  charged to refute it.
- **0:** the claim is recorded by its author.

Never assert a tier the tree cannot warrant. Never promote your own work. A Lean
declaration proving only a fragment is a **partial kernel warrant**: the claim
keeps its evidence-earned tier and its standing prose explicitly names the
covered scope. A populated `lean` field is not whole-statement coverage.

A locally rebuilt, kernel-replayed external formal proof whose whole statement a
graded fresh-context review found faithful counts as documented independent
acceptance of that external result. It confers no tier on a repository claim
unless the proof is landed in the accepted Lean closure under the tier law.

An external Lean proof may also be accepted, as a named exception, on a
published verification record in place of the local rebuild and kernel replay of
the preceding paragraph. Its statement still has the graded fresh-context
review. Its source card states the exception, each record it rests on and what
that record covers, and that this repository made no rebuild or replay of its
own. The exception covers exactly the theorems the card lists, not the source's
other declarations, and it confers no tier. The Lean proof of the Riemann
hypothesis and of the generalized Riemann hypothesis for Dirichlet $L$-functions
released on 20 November 2026 is accepted this way
([its card](../library/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index.md)).

A declaration of the Lean proof of the Riemann hypothesis and of the generalized
Riemann hypothesis for Dirichlet $L$-functions other than the five theorems is a
conditional premise wherever a page uses it: its statement is read and its proof
is not, until a check of its own accepts it. Such a check accepts one
declaration at a time, and only when the declaration proves useful for an Erdős
problem or for the Collatz conjecture: its statement is read clause by clause
against the Lean at the pinned commit, the axioms its proof depends on are
listed and checked against those that this section admits, and the record of
both, with its date, is filed under the Lean proof's card's `evidence/verify/`.
The acceptance covers that declaration's statement alone, as the record states
it, and confers no tier; a result that uses an inner declaration not so accepted
holds only on the condition that the declaration does.

Independent review is commissioned only when pivotal mathematical uncertainty
plainly threatens substantial wasted downstream effort on a credible route to a
meaningful result. A promising route, candidate gap closure, or reuse makes a
statement eligible for review; none is an automatic trigger. Shared provisional
work keeps its explicit dependencies and inherited qualifications without
creating an audit requirement. Dedicated formalization follows independent
mathematical verification; Lean may be used earlier when it helps discovery. A
proof or disproof of the target problem must receive whole-conclusion
independent scrutiny before it is presented as an accepted solution, and a
solution resting on a compiler-assumed proof says so where it is presented and
owes the kernel-only pass under [[compiler_trust]]. Intermediate complete
arguments may be retained as author-recorded proofs without automatically
commissioning review. The [[verification|independent verification contract]]
distinguishes focused reviews for research decisions from whole-statement audits
that warrant a tier.

## Generated views

`wiki/lemmas.md` (the ledger) is generated from claim frontmatter: the sources
are hand-written and the views are generated, and the gate regenerates the views
and requires an empty diff. `wiki/standing.md` is a second generated view of the
same frontmatter: the compact standing table (readable claim name, area, status,
tier, Lean declaration), without the statements. The same `collatz ledger` run
regenerates it.

On the Lean side there is no hand-maintained roster. `lake exe audit` walks
every declaration in the corpus; its axiom check has no opt-out and cannot be
silenced. It checks the claim surface (`Collatz.L<id>.statement` / `.claim` /
`.refutation`), and `lake exe audit --emit` writes `lean/Manifest.json`, which
is committed and checked for freshness. Each claim row of the manifest records,
among other fields, `depends` and `compiler`. `depends` is the kernel dependency
check: the ids of the other claims whose namespace constants the proof closure
of the claim's triple reaches. The reference linter gates every recorded id
against the claim page's `depends_on`, so a page always discloses what its
kernel proof relies on. `compiler` lists the compiler axioms that
`native_decide` minted in the triple's closure, each with a declaration whose
proof term uses it and that declaration's module; the reference linter matches
them to the card's `assumes: compiler` in both directions.

A claim's `lean:` field names one of that claim's own triple declarations
(`Collatz.L<id>.statement`, `.claim` or `.refutation`). The field certifies the
claim's own statement/claim/refutation triple. It never points into another
claim's namespace or at a declaration outside every claim namespace. When a
card's statement is held in the kernel only by an interior theorem of another
claim, or only by a disclosed fragment landed outside its own namespace (a
vocabulary landing), the card leaves the field empty and names the holding
declarations in its standing prose. The ledger scan enforces this rule on every
pin, at every tier. The reference linter's forward check verifies the pin
against the manifest for tier-2 claims only. A pin on a claim below tier 2 that
names no surfaced declaration is therefore not covered by the forward check;
only a source grep checks that its declaration exists. The backward check gates
the pin of every claim that surfaces in the manifest, at any tier.

Generated files carry whatever their tooling writes, including the manifest's
statement fingerprints. They are never hand-edited and never cited by digest:
cite a generated view by name, and in a record, with the date it was read.

## Library cards

The library organizes sources in folders, with a source digest in `_index.md`
and individual lemma or theorem pages where useful. Preserve original result
labels in their filenames and headings. The source digest links its result
pages; a result has one canonical statement and proof discussion, linked from
its consumers rather than duplicated. A held source file — a downloaded paper or
an upstream archive — is described on its source card (`_index.md`) by what it
is, the URL it was fetched from, and the license or usage terms observed for it:
a `license` frontmatter term per held file, with the place and the date the term
was read stated in the card's text (`library/_index.md` "Holding policy" gives
the vocabulary). The card carries no SHA-256 line: Git LFS records the size and
SHA-256 of every held PDF and every file over 1 MB in its pointer, a smaller
held file is identified by its path, and result pages and consumers link the
source card instead of repeating its provenance. A bibliography entry or a held
PDF does not imply that all of its results have been extracted or verified.

Authored library pages are the corpus's own exposition of a source, never a copy
of it. A result page states the result in the corpus's own words, keeping the
source's hypotheses, quantifiers and parameter ranges, and gives a proof pointer
or a sketch written here; it does not transcribe the source's proof. A quotation
is short, marked as one, attributed to its page, and used only where the exact
wording matters: a definition, a conjecture as posed, a phrase whose reading is
disputed. Digests and hook sentences follow the same rule. The held PDF, and a
transcription kept beside it as a reading aid, are the only files that carry the
source's text.

Every short work the library holds under an open license has its full
transcription beside its PDF, the markdown file of the PDF's stem
(`author_year_slug.md` beside `author_year_slug.pdf`,
`author_year_slug_arxiv_v2.md` beside `author_year_slug_arxiv_v2.pdf`). Three
cases may go without one, and the card says which in a sentence and in its
`transcription` key: `book` for a whole book, `terms` for a work whose holding
terms forbid a full copy, and `unreadable` for a source the converter cannot
read. The key is a scalar for a card holding one PDF and, like `license`, maps
each untranscribed PDF's file name to its reason for a card holding several.
Where the holding policy admits only open licenses, a work not under an open
license has no transcription, since the library holds no file of it; where a
repository holds works under the terms their cards record, a transcription
shares its PDF's term, and a work whose terms are reserved is not transcribed in
full: it is held as its PDF under the reason `terms`, and each theorem that is
used is restated on a result page of its own and checked against the print. A
transcription the converter has made of such a work stays as it is. The license
audit checks each held PDF for its transcription or a reason ([[tools]] "License
audit contract").

Each source digest in `library/` carries a **read status** identifying which
statements the corpus consumes and at what depth: **unread** means the consumed
statements have not been checked against the primary text; **claims checked**
means their hypotheses and statements were read clause by clause; **proof
partially verified** means the proofs of some of the consumed statements, or
named parts of them, were checked, with links to those checks and a statement of
what remains unchecked; **proof verified** means the proofs of the consumed
statements were checked, with links to those checks. Each source digest records
the read status of the statements the corpus consumes; a consumed statement with
no recorded read status is an open prior-art debt. A consumer of a merely
claims-checked result discloses that limitation where it uses it. A result page
can refine the source digest's coverage; it must not imply more coverage of its
source than the record establishes.

## Problems and claims

A problem is a folder under the mathematics wiki's `problems/` tree whose
`_index.md` is the problem page; the results claimed about it from outside the
project are claim pages in a `claims/` folder beside that page, one page per
claimant's result, named `<YYYY_MM_DD>_<claimant>.md` by the claim's date (for a
claim not yet public, the day its page was filed) and its claimant. When one
claimant has more than one public claim page for the same day, every one of them
takes a lowercase roman suffix, the first included, numbered from `_i` without a
gap up to at most `_x` (`2026_10_19_plasma_ai_i.md`,
`2026_10_19_plasma_ai_ii.md`, and so on); a lone page keeps the plain name. A
last word reads as a suffix only when it is `_i` or another page of the same day
and claimant has a suffix too, since a claimant's own name may end in such a
word. A page not yet public (`published: null`) carries a temporary name: its
filing day, with a suffix from `_i` when the plain name is taken or another
pending page of the claimant shares that day. The release renames it to the
release day and assigns the final suffixes, and never renames a public page. The
claim's date is the earliest date the result was public, such as an arXiv
posting or an online-first date before the print issue. No day or month is
invented: where only the year or the month is known, the name fills the rest
with `01` (`1936_04_01` for April 1936), and the claim page's `published` gives
only what is known (`1936-04`, not `1936-04-01`). The project's own theorems are
claim cards (`L<n>`) and keep their form. When one of them settles a problem,
the problem derives its standing like any other: a claim page names the project
as claimant, under the name it uses for itself, links the card under **Depends
on.** and lists only the evidence that exists, `formalized` when a landed Lean
proof checks the statement and `reviewed` only for an outside reviewer; without
either it stays `claimed`.

A problem page carries `status`, `claim` and `tags`. `status` is derived from
the claim pages: `solved` when an accepted claim of scope `full` settles the
problem, `claimed` when a pending full claim would settle it, else `open`.
`claim` names what the settling or pending full claims assert: `none`, `proved`,
`disproved`, `answered` (an answer that is neither a proof nor a disproof, such
as a value the question asks for), `independent`, or `contested` when pending
full claims disagree. A problem whose statement asks several questions may list
its definite ones as `parts`, short labels; a partial claim then names the parts
it settles under `settles`, labels from that list. A question is definite when
it says what counts as an answer: yes or no, a value, an order of magnitude or
an asymptotic formula. A question that asks only for unspecified information,
such as what can be said, a description, or an estimate with no target, is
open-ended: it is not a part, so it never blocks the standing, and the page text
records it with what is known about it and whom it is credited to. Such a
problem is also `solved` when accepted claims settle every part and `claimed`
when accepted and pending claims together settle every part, its `claim` the
settling claims' common value or `answered` when they differ across parts; a
part counts as settled only by claims that answer it, never by a reduction to a
finite check, and claims that answer one part differently disagree. A result
that the statement is not provable, or that it is not disprovable, is one-sided:
its claim page carries `not_provable` or `not_disprovable` with scope `partial`,
and on its own it leaves the problem, or the part it names, open; one of each,
accepted, settles the problem or that part as `independent`, and with one of
them pending it is `claimed`. `tags` lists the problem's tag strings; the
repository-specific section says where they come from. The problem page never
carries a hand-set standing: a problem without a claim page keeps a provisional
standing, which the schema check counts and, in its settled mode (the release
mode), fails, unless that standing is `open` with claim `none`, which needs no
claim page.

A claim page carries `authors`, `status` (`claimed`, `accepted`, `rejected` or
`withdrawn`), `claim` (the problem values without `none` and `contested`, plus
`not_provable` and `not_disprovable`, which are always partial, and `decidable`,
a reduction to a finite check, which is always partial), `scope` (`full`,
`partial` or `conditional`), `evidence`, `published`, `submitted`, `claim_id`
when the site the claim was submitted to gave it one, `links` and, on a partial
claim of a problem that lists its parts, `settles`. `authors`, after `desc` and
before `status`, lists the authors the claim's publication credits with the
result, in the order printed, each name as the paper, preprint, book, post or
file prints it; a result first reported in someone else's paper or survey lists
the author it is credited to there. An organization or an AI system that the
publication prints as an author is listed as printed, as are the formal authors
a Lean file's header names; an AI system credited only with assistance is named
in the body. A work that prints no author's name lists the real name of the
person who posted it when that name is clearly tied to the posting account (a
note posted under its author's own account takes that person's name); a username
or account name is never listed, so when no real name is known `authors` is the
empty list `[]` and the body names the handle where there is one. A claim of the
project's own lists the project, under the name it uses for itself. The schema
check counts any claim page without `authors` in its summary line and, in its
settled mode, fails it. `evidence` lists the kinds of acceptance evidence in the
fixed order `reviewed`, `refereed`, `formalized`; an accepted claim lists at
least one, and its prose names who reviewed, naming a reviewer within the
project in the form the repository-specific section gives. `links` lists every
posting of the claimant's result as `{url, kind, date?}`, `url` first, `kind`
one of `paper`, `preprint`, `formalization`, `code`, `record` or `discussion`,
`date` the posting's date as `YYYY-MM-DD`, or `YYYY-MM` or `YYYY` when only the
month or the year is known. A link names an external commit only where the claim
relies on that exact content, as the external-version case of [[verification]]
"Exact subjects and durable evidence" states; a release, DOI or arXiv version is
preferred, and a link that only points at a project uses the project URL.
`published`, just before `submitted`, is the claim's date as the page name gives
it: the earliest day the result was public, a preprint, arXiv posting or forum
post included, and not the date a journal printed it, whose refereeing
`evidence` records as `refereed`. It is written to the precision known:
`YYYY-MM-DD`, or `YYYY-MM` or `YYYY` when only the month or the year is known,
so that filling its missing parts with `01` gives the name's date. A claim not
yet public, such as the project's own unreleased result, has `published: null`,
and its page name carries the day the page was filed, which the check does not
compare; its `links` are `[]` or list only postings that will be public by its
release day, such as the project's formalization repository. On the day the
claim is made public, `published` becomes that day, the page is renamed to it
and its public postings are added. `links` is empty only while `published` is
`null`. `claim_id`, just after `submitted`, is the claim's id on the site the
claim was submitted to, so that the site can match the claim page to that claim;
it is absent unless the site gave one, never `null`, and no two claim pages
carry the same id. `submitted` is `null`, and `claim_id` absent, on this
repository's claim pages, since collatz has no catalog site or registry to
submit a claim to. The body says what a partial claim settles under **Covers.**,
what the claim rests on under **Depends on.** (wikilinks to wiki pages, or to
library result pages, which the check reports with their read status and never
counts toward the standing; an accepted claim depends on no unaccepted wiki
page, a `solved` problem page counting as accepted), and states unproven
hypotheses in prose. Claims are scoped and valued against the statement the
problem page shows: a theorem of the whole statement is `full`, one on a
narrower range is `partial`, and the claim value follows the statement's
polarity. A result that answers only a variant, a reading or version of the
problem that the problem page sets aside, settles no instance of the problem and
has no claim page; the problem page records it among its known results as
answering the variant. On a problem that asks for an order of growth or a best
bound, a bound has a partial claim page only when it improves the best
established bound (accepted, or published and refereed) that the problem page
lists from before its date; a pending claim's bound counts once it is accepted.
A bound that does not improve it is recorded among the page's known results. A
submitted claim (one with a `submitted` date) that does not improve it keeps its
claim page, with `status` `rejected` and the reason "does not improve the best
known bound". That a problem is falsifiable or verifiable is a body note on an
open problem, not a claim.

Acceptance lives on the claim page: a claim moves from `claimed` to `accepted`
only with the evidence it lists, and the problem's `status` and `claim` follow
by derivation. The `problem claims` gate leg checks the keys and their
vocabularies, the claim names and the `published` date each name gives, the
evidence order, the shape of `links` and `submitted`, the uniqueness of
`claim_id`, the **Covers.** and **Depends on.** paragraphs, the dependency rule,
the `parts` and `settles` labels and the derivation; the `problem-claims`
command runs the same check and, with `--write`, sets the derived values, both
over the problems `--problem` selects when it is given.

## Naming

Use underscores, never dashes. Authored file and folder names carry no commit or
digest; tool-owned names under `.convert/` are tool data. A record folder is
named by its role, with ordinals in subject order where one owner holds several
(`statement_fidelity/`, `statement_fidelity_2/`). Claim IDs are `L<n>`,
immutable and never reused; claim-shaped names belong only to claim directories
in theory.

Wikilinks resolve within one wiki root. `research/` and `theory/` share the
`wiki/` root, and `library/` is its sibling root; links between the two use the
wiki tool's external form (`[[../library/...]]`, `[[../wiki/...]]`), and other
cross-root references use relative Markdown links, checked by the reference
linter. Links woven between claims, literature, and research state why the
target matters. A claim mentioned as a **bare ID**, with no linked proof-chain
edge, supplies reading or interpretive context; any substantive consumption must
still be disclosed in `depends_on` and explained in the proof. Committed content
never depends on a machine-local path, a private working file, or a file absent
from the repository, and it names a committed file by path, never by commit or
digest; a record adds the date of its examination.

## Collatz-specific

The rules below are specific to this repository and hold in addition to the
shared text above; a sentence that differs from the shared text says that it
governs here.

The mathematical areas include `g0_cycles`, `g1_tower`, `g2_divergence`, `wall`,
`models_computation`, and `spine_potential`, each a folder under `theory/` and
under `research/`.

A claim folder may hold one derivation package (a supporting folder, such as
`derivation/`, with its own `_index.md`, pages and `evidence/`), which is
theory, not research, carries no `status:` word, and takes its standing from the
claim cards that cite it.

**A card for a proof that its author did not find.** A statement taken from
working notes, or from a text by another author, goes first on a research page
as a report ([[research]] "Collatz-specific"). It becomes a claim card when a
second reader's report on the argument is in and the card's author has derived
the proof for the card. The card's standing then says where the statement and
the argument came from; who read the source text, by role and model, and whether
that reader is independent of the writer and of the card's author; what the
card's author derived; what was read once and not derived; and how each
dependency is used. A section of its own says what the claim does not give. Such
a card stays at tier 0 until a review under [[verification]] is filed: a reading
that the standing names is not that review.

**A published theorem that a claim rests on.** `depends_on` takes claim IDs
only, so the card names a theorem in print in other places. The `statement:`
field names it as a hypothesis, or says which clause is conditional on it. The
standing's **Dependency roles.** paragraph carries a labeled link to the
theorem's result page in the library, and says what the theorem supplies, in
which clause it is used, with which parameters, and at which read status the
library holds it ([[weaving]] "The dependency-row duty"). Recent cards also list
the work under `sources`, as a bibliographic entry that ends with the theorem's
label; other cards leave `sources` empty and name the work in the text only.

### Problem pages

- **A problem is named in words.** This corpus follows no problem site, so a
  problem is the folder `wiki/problems/<area>/<slug>/`, its slug a short name in
  words (`collatz_conjecture`, `kourovka_21_74_ct_decidability`), whose
  `_index.md` is the problem page and whose `claims/` holds its claim pages as
  the shared section Problems and claims states. The areas are `collatz` (the
  conjecture, its two weak forms and Collatz's 1932 permutation),
  `class_transposition_groups` (Kohl's groups and the Kourovka Notebook problems
  posed on them) and `diophantine` (Mahler's 3/2 problem); a problem taken from
  a catalog keeps the catalog's label in its title. The owner approves the list,
  and a problem is added by a landing that creates its folder.
- **Tags are the library's shelves.** `tags` draws from the closed vocabulary
  `PROBLEM_TAGS` in `tools/constants.py`, the subject shelves of the library
  (`collatz_cycles`, `dynamics_padic`, ...), so a problem's tags name the
  shelves whose sources bear on it; the schema check rejects any other word.
- **The project's own claims stay claim cards.** A problem page names the claim
  cards and leads that bear on it as labeled edges in prose (the Lean-proved
  reduction L315 for the conjecture, the kill shells L526 and L529 for its two
  weak forms). When a card settles a problem, the shared section states how the
  problem derives its standing: a claim page names Plasma AI, the name the
  project uses for itself, as its claimant and author, with the card under
  **Depends on.**; none of the problems here is settled by a card.
- **The project's results are credited to Plasma AI.** Plasma AI is the name the
  project uses for itself: a claim of its own lists `Plasma AI` as its author,
  and the corpus credits its own results and checks to Plasma AI, never to a
  person. Acceptance prose names its reviewers, each an agent, by role and
  model, as [[verification]] "Independence and the assignment" states for review
  records.

#### Page layout

Begin the authored body, below the generated rows and the `***`, with
**Statement.** (the problem in the corpus's words, with the map or group it
concerns fixed) and **Standing.** (the derived values in prose, with the claim
pages that derive them or the note that none is recorded), then the sections
`## Project claims and leads` (labeled edges to the claim cards, research pages
and registers that bear on the problem) and `## Sources` (labeled edges to the
library cards and result pages). Problem pages carry LaTeX and are formatted by
hand, wrapped at 80 columns; the problems index and the area indexes stay
formatter-owned.

### Library

- **Conversion sidecars sit beside the PDF.** An arXiv source may carry
  `.arxiv/` (the arXiv record of the held version: its id, version, dates and
  license), `.tex/` and `.html/` (its extracted source and rendered pages) in
  its folder; a source bundle from outside arXiv may sit in `.tex/` the same
  way, without an `.arxiv/` record, its terms recorded on the card; `.convert/`
  holds the converter's working output, its renderings and each work's records
  (state file, ledger, review notes and repair page payloads). Of these only the
  `.arxiv/` record is tracked, since the license audit reads it ([[tools]]
  "License audit contract"), and it is never edited by hand. The others are
  working files: the root `.gitignore` ignores them, so a clone has none, and
  the tools that fetch and convert sources rebuild them in the checkout where
  they run; the converter's records stay there. A converter pass in a fresh
  clone finds no record for a canonical, so it treats a tracked canonical as
  curated and never replaces it without a deliberate re-conversion. The
  canonical `author_year_slug.md` beside the PDF is kept out of the library wiki
  by the exclude patterns in `library/.wiki/settings.json`, and it lands
  byte-exact, as the `.arxiv/` record does: pre-commit's rewriting hooks skip
  them. The converter writes one canonical `author_year_slug.md` beside each
  PDF: a faithful conversion of the paper, the one place the paper's own words
  are kept in full, distinct from the card and result pages written in the
  corpus's own words. A hand-made transcription already at that name is kept as
  it stands.

#### Source identity and local artifacts

For a new or revised source, make its author, title, stable bibliographic
identifier when available, selected version, and local artifact clear in the
digest. Multi-version or ambiguous sources also need a compact local-artifact
list linking each retained file and explaining its version, role, and material
differences. Result locators identify the artifact actually used; give a page or
label mapping when versions differ. Text extraction and transcriptions are
reading aids, not interchangeable primary versions.

Keep source slugs and result paths stable when version labels change. Record
aliases separately from identity. A matching file hash is evidence of identical
bytes, not sufficient reason to merge source homes without checking their
identity, annotations and incoming links. Preserve substantive annotations and
review the old-to-new mapping when consolidating a confirmed duplicate.

A page-range extract, excerpt, or local typesetting the repository produced
carries no provenance line of its own; the card of the downloaded volume or
source file supplies it.

#### Taking in a source

"Library cards" above and `library/_index.md` "Holding policy" and "Extraction
policy" state what a card and its result pages hold. The steps below give the
order. The commands run from the repository root.

1. **Open the source first.** A page says what a source states only after the
   source itself was opened and the statement read against it ([[evidence]]
   "Source fidelity"). A search result, an abstract or another page's account of
   the source does not replace that reading. The card's read status records how
   far the reading went.
2. **Decide what the source gets.** Every source gets a library card, in a
   folder `library/<slug>/` whose slug has the form `author_year_slug`. A result
   that the corpus uses gets a result page in that folder. A result that someone
   outside the project claims about a problem the corpus tracks also gets a
   claim page in the problem's `claims/` folder ("Problems and claims" above),
   which links the result pages it rests on under **Depends on.**
3. **Check that the library does not hold it.**
   `git ls-files library | grep -i <author>` lists a folder that is already
   there, and `grep -rl '"id": "<arXiv id>"' library/*/.arxiv/` finds a held
   arXiv paper by its record.
4. **Fetch the file, where the holding policy allows one.** Make the folder with
   `mkdir -p library/<slug>` and fetch the exact file under the slug's name,
   `curl -fsSL -o library/<slug>/<slug>.pdf '<url>'`. Run
   `file library/<slug>/<slug>.pdf` to confirm that a PDF arrived: a login page
   or an error page saved under that name is not the paper. A file from a code
   repository is fetched at a full commit, never at a branch name, and the card
   names that commit as the external version convention 9 allows. A PDF is a Git
   LFS file by the pattern in `.gitattributes`; any other held file over 1 MB
   needs its own path line there.
5. **Give the PDF its transcription or a reason.** The transcription is
   `<slug>.md` beside the PDF, written by the tool that converts sources or by
   hand; "Library cards" above names the three reasons a card may record
   instead. A transcription whose name the patterns in
   `library/.wiki/settings.json` do not cover needs an exclude line there before
   the next step, so that it stays out of the library wiki.
6. **Write the card and the result pages.** The card's `license` key and its
   provenance text follow `library/_index.md` "Holding policy"; the result pages
   and the read status follow "Extraction policy" there. Link the card from the
   pages that use it ([[weaving]] "Library hooks").
7. **Regenerate and check.** Run `uv run --no-sync wiki update --path library`,
   then `uv run --no-sync wiki lint --path library`, then
   `uv run --no-sync collatz license-audit`, which prints one line for each
   defect of a card's `license` key or of a missing transcription. A change that
   also touches the mathematics wiki runs `wiki update` and `wiki lint` there
   too.
