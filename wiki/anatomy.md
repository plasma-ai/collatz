---
name: anatomy
desc: |
  The law of the corpus shape: the repository layout, the claim
  anatomy (claims, leads, routes, doors, evidence), tier definitions,
  and naming. Binding for every node that writes into math/.
tags: []
sources: []
created: 2026-07-23T11:32:25Z
updated: 2026-07-24T21:03:07Z
---

# anatomy

The repository has six layers. `math/` holds the mathematics — a wiki whose
fundamental object is the **claim**. `lean/` holds the kernel corpus (one lake
project). `tools/` holds the shared Python package, generators, and the
reference linter. `wiki/` (this wiki) holds the ship's method. `helm/` (a wiki)
holds the present: chart, orders, ledger, doctrine, runbook — single-writer,
captain only, kept by rewriting and pruning: the past is deleted, never appended
or struck through. `nodes/` holds the node templates — the deployed bytes every
agent node starts with (charter, steps, scripts, skills, agent settings, a
config preset), one folder per node kind, read by the harness at the child's
fork commit: edit, commit, spawn. The doctrine those files carry is
`wiki/nodes/`; the bytes are `nodes/`; a page describes, a template deploys.
`tmp/` (git-excluded) holds the transient: scratch work and workflow outputs
that never enter version control and are never cited by corpus content; its
layout is the operator's own. The past lives in git; the working tree is
timeless: no logs, no memos, no append-only files anywhere outside `helm/`.

## Claims

A claim is a single, precisely stated mathematical proposition. Every claim gets
a folder under its area — at any depth: areas may organize their claims into
thematic subtrees (`g2_divergence/bx/L96_.../`), and deeper nesting for
navigation is encouraged wherever a family of claims reads as a unit. A **claim
directory** is exactly a directory named `L<id>_<slug>` whose `_index.md`
carries the matching `id:` — the ledger generator enforces the bijection both
ways and fails on mismatches or duplicates. An **organizing directory** is
anything else: plain name, no `id:`, just a desc. Claims never nest inside
claims. Reorganizing a subtree moves path-based links with it — fix them in the
same commit; lint and the reference linter catch strays.

```
math/<area>/L<id>_<slug>/
├── _index.md          # REQUIRED: all metadata + statement + standing prose
├── _proof.md          # conventional: the proof, when one exists
├── _refutation.md     # conventional: the refutation, when one exists
├── <freely named>.md  # supporting pages
├── evidence/
│   ├── main.py        # verification entry point: exit 0 = green
│   ├── util/          # claim-local helpers — python only (imports tools/)
│   ├── assets/        # hand-placed inputs main.py reads: fixtures, pinned data
│   └── output/        # written by main.py runs only; zero evidentiary weight
├── leads/<slug>/      # one durable observation per lead (see Leads and routes)
├── routes/<slug>/     # one researched approach per route; same ladder shape
└── doors/<slug>/      # one approach per door; same shape, minus doors/ and
                       # minus _proof.md/_refutation.md (claims stay the
                       # fundamental object)
```

`_index.md` frontmatter carries: `id` (L-number, immutable, minted from a
captain-allocated block per `helm/orders.md`), `statement` (exact prose, map
convention named), `status` (open | proved | refuted), `tier` (0/1/2; absent
while open), `lean` (decl name, when formalized), `depends_on` (claim ids). An
optional `standing` key takes exactly one sanctioned value, `stale` — a refuted
premise has invalidated the claim's verification: the ledger row carries the
mark, and the row warrants nothing until re-verified. A stale card may carry a
fragment-survival note — a body section recording, with committed re-runnable
evidence, that the claim's reads of the refuted row are proven to consume only
fragments that survived the refutation; the note preserves the analysis and
prices down the eventual re-verification, but it never lifts the mark: only the
verify channel, re-proving the dependent whole, does that. The body:
significance, how to verify, current standing, and the roadmap — timeless prose.
A dead end reads like a textbook: this cannot work, because xyz.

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

Every claim's body carries a `## Roadmap` section: the claim's work state at a
glance. Checkbox items — `[x]` delivered, `[ ]` open — followed by a short
**Next** list of moves aimed at the claim's fall, ranked by what each buys
toward it, never by ease of the flip. Wherever the corpus aims a node — a Next
list, a pose, a mission cell, a charge — the verb names the fall, never the
attempt: refute, not attempt to refute; the fan-out attacks, it does not
explore. An idea climbs the approach ladder — lead, route, door (see Leads and
routes below) — and its item links whichever rung holds it: the roadmap points
at leads, routes, and doors, never duplicates them. Roadmaps are pruned in place
like every timeless surface: no dates, no session references; a checked box is a
current fact, not a log entry, and delivered items fold into the standing prose
(or drop) whenever the section is rewritten. A record that discharges a roadmap
item, a verify-debt sentence, or a tier read trues the owning page in the same
act that lands it: the box is checked, the debt sentence rewritten, the read
raised, in the landing edit itself — never left for a later polish. A record
landed without the pages it discharges manufactures stale facts at the scale of
the landing, so an integration brief that lands records carries the
true-the-page duty as part of the landing, not as a follow-up. One debt item is
sanctioned verbatim: a wind-down filing's owed-audit item — the `[EXITED AFTER`
marker of [[nodes/steps|steps]] — stands until the parent audit clears or
reverts the filing, never pruned as a session reference. A closed claim with
nothing open says so in one line.

`_proof.md` and `_refutation.md` are reserved for claims — only propositions
have proofs and refutations. `_proof.md` holds the claim's proof as recorded —
on a refuted-as-stated row the original argument remains the artifact of record;
`_refutation.md` holds the disproof itself — the counterexample, the
failed-premise walkthrough, the killing computation — and the two may coexist on
one claim. The canonical proof is a judgment call; alternates live as supporting
pages.

## Leads and routes

The approach ladder is **lead → route → door**: an observation worth the shared
record files as a lead, research that makes it actionable promotes it to a
route, and commitment makes it a door: whoever prices funded work on an approach
— the owning front, or the captain where no front owns the ground — files the
door in the same motion, before the work starts. The first two rungs live under
the claim as two graded folders, one directory per idea, and every rung shares
one directory shape, so promotion is a `git mv`: the directory moves whole, its
`_index.md` opening is rewritten for the new rung, and links move in the same
commit — never a pointer stub left behind, and the source folder's card
rewritten to match what remains (or removed with an emptied folder) in the same
commit. A lead or route directory is the claim shape again, minus `doors/`,
minus `_proof.md`/`_refutation.md`, and minus nested `leads/`/`routes/` of its
own — a lead about a route is a sharper route, never a sub-lead — and most
entries are a lone `_index.md`. An entry's slug never takes the claim
directory's `L<n>_` form — the ledger generator pattern-matches that shape at
any depth, and a matching non-claim directory breaks the build (the ledger
scanner refuses ladder-resident claim shapes) rather than minting a false claim
row. A door, sharing the claim shape, may carry its own `leads/` and `routes/`
for approach-specific research.

A **lead** (`leads/<slug>/`) is a durable observation: where it points, what it
rests on, what would upgrade it. A **route** (`routes/<slug>/`) is a researched,
actionable approach: the mechanism — why it could work — the evidence it stands
on as labeled links, the posed sub-problem, and the first cheap probe. A
reformulation entry, at either rung — a related statement that could become
equivalent to or stronger than the claim, opening tools the claim resists —
additionally states its implication direction (equivalent, stronger, or
weaker-but-informative) and its bridge obligation: until the bridge to the claim
is proved and filed as its own claim, a "stronger statement" is two open
problems, and any grade prices the bridge, not just the reformulation. It also
declares which of three things it is — a genuine weakening that would still
suffice, an import of an outside tool, or a restatement in other vocabulary —
and a restatement names the concrete move it enables (the tool, computation, or
reduction the original phrasing resists) or files as an index entry rather than
a page; no funded work prices a restatement without a named payoff. A lead may
equally name missing mathematics, designed: what must exist, what it would
deliver against the claim, and the first construction step — what should exist
is corpus material, never a wish.

A route may run all the way to a kill: an **end-to-end map** is an ordinary
route whose posed target is the claim itself, written as an ordered chain from
the corpus as it stands to the fall, every link exactly one of two kinds — a
**held link** (a labeled edge to a live ledger row carrying no standing mark —
or a bundle of rows consumed together — tier read live and never strengthened,
scope-qualified) or a **gap link** (missing mathematics in the designed-lead
form above, pointing at the rung or open claim that owns its prosecution — an
out-of-tree executor is noted on the owning rung; a gap with no owner files as a
lead in the same commit). The composed warrant prices the contiguous held prefix
only: the minimum tier over its held links, every scope qualification carried —
a chain with any open gap warrants nothing about the target, and the map entry
itself stays tier-0. The ordered gap docket is the map's posed sub-problem set,
its first open gap the posed sub-problem of record; the first cheap probe
falsifies the weakest joint — typically that two adjacent held rows' fence
conditions actually compose — and every path states its sign-site. The notation
is a numbered list, one link per entry in chain order, each entry a paragraph
that argues its link — a few sentences where the link is plain, quite a bit
longer where the argument needs it: a held entry names its rows as labeled
edges, reads the tier live, carries its scope qualification, and says what the
link buys toward the fall; a gap entry names its owner and states the missing
mathematics in the designed-lead form — what must exist, what it delivers
against the target, the first construction step. A bare arrow-chain is a sketch
on the way to a map, never the filed form. The shape, variable parts in angle
brackets, with elisions where a real map carries more:

```
1. HELD -- <rows>, <what the link is> (tier <read live>, <scope
   qualification as the rows state it>). <Why these rows hold this
   link: what they prove in their own terms, how their fences meet
   the chain's frame, and what the link buys toward the fall -- as
   long a paragraph as the argument needs. ...>
2. HELD -- <the next rows> (tier <n>, conditional on <the stated
   hypotheses>). <...>
3. GAP -- <what must exist> (owner: <the rung or open claim that
   owns its prosecution>). <The designed-lead form argued in place:
   what must exist, what it delivers against the target, the first
   construction step, and why the gap is priced where it is. ...>
   ...
n. GAP -- <the widest gap, stated honestly> (owner: <...>). <...>
```

Lead language throughout — a map asserts navigation, never standing — and a
claim expecting a long campaign keeps several genuinely distinct end-to-end maps
live at once — a newly opened portfolio grows to that state as its front's
iterations land — unless the remaining path is obvious and short: when a landed
row closes a gap the link flips to held in the same filing pass, and when a held
row is refuted or marked stale the link flips back to gap at the next
reconciliation. A sparse map shelf reads as a young portfolio owing growth,
never as evidence the corpus works without maps: a kill shell with few or no
maps is unfilled ground and an invitation to author them, and every seat that
sights a path files it.

Both rungs carry `status:` in `_index.md` frontmatter — exactly `open` or
`dead`, every nuance in body prose — and a dead entry states its obstruction
precisely enough that nobody re-walks the path, plus the condition that would
justify reopening: the walled-door grammar at lighter weight; at the door rung
the vocabulary widens to the door law's own. A dead entry reopens exactly by
meeting its stated condition, the meeting recorded in the entry's prose — never
a silent `status:` flip — and no edit, sharpening or a promotion's opening
rewrite included, weakens or removes a recorded obstruction: a grade correction
is its own deliberate change, per the door law. Everything under both folders is
tier-0 by construction and speaks lead language — never claims of record. Filing
is graded: raw brainstorm output never reaches the corpus — an entry lands
because a grading pass judged it worth the record — and filing begins by
searching the existing entries: a re-surfaced dead idea means the obstruction
prose was too vague, and the fix is sharpening the existing entry, never a
duplicate. And filing flags under-specified sources on sight: prose whose
proposition quantifies over objects it does not exhibit — a bound holding
"except two explicit stems" with the stems unnamed, an exceptional set asserted
but never carried — is flagged at filing as reconstruction-owing: it cannot be
carried as warrant, only reconstructed, and the flag makes the reconstruction
obligation visible before any lane budgets on carriage. Python never sits loose
beside `_index.md`: a probe files under the entry's `evidence/` with the
standard legal homes and the same contract — deterministic, states what it
checks, exit 0 = green (an obstruction-confirming probe checks that the
obstruction holds) — run by whoever grades it, never a global gate. Ranking
lives in the claim's roadmap; the folders are the complete unranked record —
speculation accumulates there, never on the claim's `_index.md`, whose roadmap
only ranks and points. When the claim closes — proved or refuted — the ladder
closes with it: entries the closing fact moots are marked dead citing it or
pruned, and material of independent value graduates to its own claim. The scout
loop's grading pass is the canonical filing machinery
([[nodes/scout/scout__05_review|scout__05_review]]).

## Doors

A door is an approach to its claim. Status vocabulary: **open** (live way in),
**walled** (cannot work — citing the walling claim when the brick is a theorem,
prose judgment when it is not; the difference is visible and deliberate),
**dormant** (nothing wrong, nobody has pushed — a door waiting for its pusher,
never a resting grade). Status lives in the door's `_index.md` frontmatter as
`status:` with exactly one of those three words; every nuance — conditionality,
convention-sensitivity — lives in body prose, never in the status value. An open
door receiving funded work states its bar — the fixed, mechanical test agreed
before the pushing begins (`helm/doctrine.md`'s door law) — in its own
`_index.md` prose before the work is priced, and the bar is edited only as a
deliberate grade correction, the same law that binds walling prose. An open door
under work also keeps its frontier current in the same prose — the ground held,
the standing obstruction, where the next push enters — pruned in place like
every timeless surface, so a fresh mind resumes the siege at the frontier, never
at the threshold. Dead ends are graded, not forbidden: a walled door whose brick
is not airtight states in that prose the condition that would justify digging
again, and reopening is legitimate exactly by meeting the stated condition,
recorded on the reopening work with the wall cited. The reopen never edits,
weakens, or re-grades the original walling — a grade correction is its own
deliberate change to the walled door's prose. Anything a door produces of
independent value graduates to its own claim and is linked.

## Evidence

`main.py` is deterministic, states what it checks, exits nonzero on failure, and
documents expected runtime; `--quick` where a full run is expensive (the default
run is the full check). Every file in `evidence/` has exactly one legal home:
`util/` is Python only; `assets/` holds hand-placed inputs `main.py` reads
(fixtures, pinned data — inputs are part of the claim and fair game for a
verifier's scrutiny); `output/` contains exactly what `main.py` writes when it
runs — nothing else may exist there. A claim may additionally carry
`evidence/verify/`: independent verification legs written by the claim's
fresh-context verifier (an alternative derivation or construction, written blind
from the statement and preserved runnable) — they follow the same law as
`main.py` legs (deterministic, exit 0 = green). A verify leg is a frozen
verification record, not a continuously gated check: the per-commit batteries
run a claim's primary `main.py`, and verify legs re-run at the ceremonies that
touch their claim — adoption, promotion, re-verification, un-staling. Verify
legs are **maintained, never re-derived**: mechanical maintenance — paths,
filenames, comments, self-containment repairs — is legal and lives in git like
every other edit, but the checks themselves are never edited; a check that needs
changing gets a new leg (or dies honestly), never a quiet patch. Provenance is
the origin commit and the diff history against it — no hashes, no seals. (The
`_index.md` cards the wiki tooling maintains throughout are tool-owned and
exempt from the legal-home rule.) Committing `output/` is a courtesy snapshot of
one run, carrying zero evidentiary weight: the philosophy is to make
verification on the reader's machine as frictionless as possible, not to exhibit
bytes produced on ours.

A claim legitimately carried by two or more independent probes — where the
independence is the point — takes the multi-probe shape: per-probe
subdirectories under `evidence/`, each a runnable leg under the same contract
(deterministic, exit 0 = green, the standard legal homes inside), with the
top-level `main.py` an aggregating entry point whose only job is to run every
probe and fail if any fails. The probes stay decoupled, and no probe ever parks
outside the canonical home.

A gate that reads cached artifacts instead of re-running its generators is
DEFECTIVE: a final check that parses previously written summaries — return-code
green over stale bytes — certifies nothing, and a false computed leaf sits green
under it until an adversarial re-run pays to notice. Every gate re-executes the
computation it vouches for, and verifiers check for the cache-wrapping gate
explicitly ([[nodes/verify]]'s audit checklist). The same discipline covers a
repair's blast radius across drivers: no two drivers under one claim or door may
print contradictory values for the same named constant, so a prose repair to a
statement whose constants are printed by more than one committed driver re-runs
every affected driver and READS its output — a driver can print a value its own
sibling engine refutes and still exit 0.

## Tiers

Tier is the kind of scrutiny a claim has survived, warranted by this tree alone:
**2** — the named Lean declaration exists here, passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry; no native_decide), **and renders the
claim's whole statement faithfully**, confirmed by a non-author statement audit;
a declaration proving a fragment of the statement is a *partial kernel warrant*
— the claim keeps its evidence-earned tier and its card carries an explicit
kernel-scope disclosure naming what the fragment covers, so the ledger's `lean`
column is never read as whole-statement coverage; **1** — survived an
independent, fresh-context adversarial verification charged to refute it; **0**
— recorded by its author. Never assert a tier the current tree cannot warrant.
Never promote your own work.

The trigger for verification is objective, never self-assessed: going
load-bearing — another claim's proof chain citing it, another line of work
consuming it, a kernel send ahead — is the event that commissions the pass,
priced into the consuming plan; "the node feels done" is not the event, and the
commission never halts the authoring chain's building. Three waits are hard: the
kernel send, the tier assertion itself, and consumption from outside the
authoring subtree — the author's own line, its descendants and the ancestors
that grade and adopt its work; a sibling's tier-0 claim informs, never supports.
Until the pass lands an author-recorded claim is usable within the authoring
subtree but provisional, and provisional standing propagates: anything built
there on a tier-0 claim inherits it until the foundation is verified — a
late-caught error's blast radius is thereby bounded to the subtree that built on
the provisional claim. Early verification to de-risk a big bet is permitted at
discretion; the trigger is the floor. The machinery of the pass lives in
[[nodes/verify]].

## Generated views

`math/lemmas.md` (the ledger) is generated from claim frontmatter — hand-written
sources, generated views; the gate is regenerate-and-diff-empty. On the Lean
side there is no hand-maintained roster: `lake exe audit` walks every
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

Every card in `math/library/` — one per held PDF — carries a **read status**
line naming which of its statements the corpus consumes and at what depth:
*unread* (held, its consumed statements not yet read against the text — an open
prior-art debt named as such), *claims checked* (the consumed statements were
read against the primary text, hypotheses clause by clause), or *proof verified*
(the proof of each consumed statement was checked by the corpus, with the
check's location). A card without the line is an unpaid prior-art debt, and a
consumer of a merely claims-checked statement says so where it consumes it.

## Naming

Underscores, never dashes. Claim ids are `L<n>`, never reused. Areas: g0_cycles,
g1_tower, g2_divergence, wall, models_computation, spine_potential. The
literature lives at `math/library/` (PDFs canonical, domain-organized).
Wikilinks resolve within one wiki root only; cross-root references are plain
relative markdown links, checked by the reference linter. Every wikilink woven
between claims, literature, and corpus states *why* — a labeled edge, never a
naked link. A claim cited as a **bare id** — the `L<n>` alone, no wikilink —
marks a read or interpretive context rather than a linked proof-chain edge;
pages that consume an input this way say so explicitly.
