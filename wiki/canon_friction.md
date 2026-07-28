---
name: canon_friction
desc: |
  The standing register of where the canon chafes: ceremony that costs
  more than it buys, fences that mis-fit the work, laws that fight the
  docket, and tooling whose defaults fail closed. Entries are pruned as
  the canon absorbs them.
tags: []
sources: []
created: 2026-07-27T10:54:37Z
updated: 2026-07-27T10:54:37Z
---

# canon_friction

The friction watch files here. An entry states the friction, where it bites, and
what would resolve it — never when it was noticed, and never who noticed it. An
entry leaves this page when the canon absorbs it, not when the run that filed it
ends.

## Tooling defaults that fail closed

**Wiki trust is per-worktree, and every fresh worktree starts untrusted.**
`math/` carries a `.wiki/wiki.py` hook (the ledger hook). `wiki` refuses to load
a hook from an untrusted root and exits 1, and the trust store keys on the
absolute resolved wiki-root path. A worktree is a new absolute path, so every
node spawned into a fresh worktree begins unable to run `wiki update` or
`wiki lint` on `math/` — the two gates the corpus law requires before any
commit, and the mechanism that regenerates `math/lemmas.md`. The failure is loud
at the first gate run but arrives with no diagnosis attached, and a node that
meets it unattended spends its window rediscovering a one-line cure. Resolution:
`wiki trust --path math` belongs in the spawn ceremony for every node whose
scope includes `math/`, and the same line is cheap enough to sit idempotently at
the head of a node's gate battery. What the canon should carry is the rule, not
the rediscovery.

**The trust store is one HOME-level file, and every `wiki trust` call rewrites
it.** The store (`~/.wiki/settings.json`) is a single JSON map keyed by resolved
root path, and each `trust` performs an unlocked read-modify-write that
refreshes its own entry's timestamp even when the root is already trusted —
atomic against torn files, not against lost updates. Concurrent trust calls from
parallel nodes — spawn ceremonies, or gate batteries that self-heal on every run
— can therefore drop each other's freshly added entries. Resolution: serialize
spawn-time trust (the parent trusts each child's roots one at a time), keep an
idempotent self-heal line at the head of each gate battery so a dropped entry
re-adds on its next run, and fix durably upstream with a lock or a
write-only-if-absent trust mode. The same store shape bites screening clones: a
gate that copies `math/` into scratch cannot load the copied hook without
writing HOME-level trust state for a throwaway path, so the honest screen strips
the hook from the clone and runs its sole action (the ledger regeneration)
explicitly, recording the divergence — a fallback worth naming as canon rather
than leaving to each screen to invent.

**A pinned interpreter resolves the shared package to the main working tree's
editable install.** The shared `tools` package is installed editable from the
primary working tree, so any process using the pinned environment imports that
tree's source no matter which worktree's bytes it is verifying: branch-added CLI
commands are invisible from a worktree or merged clone whose own tests collect
the branch code, and a subprocess spawned without an explicit import path can
read a different branch's implementation while printing green — a silent-green
hermeticity hole, not a loud failure. Resolution: batteries, gates, and their
child processes that import the shared package inject the tree-under-test's own
`tools/` onto the import path explicitly, and an instrument that must be
hermetic records which tree served its imports as part of its output.

**Scratch instruments that locate the repo by their own file depth break when
moved.** An instrument that computes the repo root as `Path(...).parents[N]`
stops resolving when an archive, retry, or copy shifts it one level — several
independent instances of the same defect can appear in one fleet's scratch.
Resolution: scratch instruments take an explicit `--root` argument instead of
deriving the root from their own location. The same fragility bites frozen
instruments through paths they read rather than paths they live at: a
hash-frozen gate that reads a scratch directory hardcoded in its source, with
the freeze declaration never naming that dependency, breaks when an archive move
relocates the directory — mid-run, with the freeze pin still matching.
Resolution: a freeze declaration lists every path the instrument reads, so a
move that breaks it is visible before it runs.

**Spawn seeding commits a vendored scaffolding tree per node.** Each node's
committed seed carries an engine scaffolding directory (system skills, licenses,
assets) that no corpus work reads; across a fleet the branch accumulates over a
thousand such committed files and several megabytes, inflating every merge diff
and burying the load-bearing changes reviewers and merge screens must read.
Resolution: engine scaffolding is git-ignored or materialized at runtime, never
committed with the seed.

## Fences written for one pose, applied to another

**The transfer/sign-site lens presumes a mathematical pose.** A step fence that
requires every claim bearing on the transfer to name its additive `+1` sign-site
has nothing to bind when the pose is a management or integration instrument —
commissioning a fleet, reconciling a merge, auditing a docket. The honest
response is to declare the lens inapplicable and say why, but a reader of the
fence alone cannot tell that declaration from an evasion. Resolution: the fence
should distinguish a mathematical pose from a management pose before demanding a
sign-site, so that the declaration is a recognized move rather than a hole.

**Two step fences can name incompatible product paths.** When a plan's
done-condition names one scratch directory and the step's containment rule
requires another, literal simultaneous compliance is impossible and the node
must pick a fence to break. Containment is the right one to keep — it is the
stronger and the more checkable — but the choice should be canon, not
improvisation. Resolution: name containment as the tiebreaker, and require the
divergence to be recorded where downstream steps will read it.

**A status-label fence can be dead letter under a detached-swing charge.** A
plan fence restricted to "open-status skeletons only" assumes the docket
outlives the iteration; when the detached seats complete the docket
in-iteration, the fence's subject vanishes and the resolving seat must
adjudicate the fence against the completion requirement it now contradicts.
Resolution: a fence over work-in-progress status should state its behavior when
the work completes within the same swing.

**An owned-surface grant can collide with an empty-diff completion requirement
on the same directory.** A repair leaf granted lead filings under the defect
row's `leads/` while its completion requirement demands an empty diff on that
row's directory cannot satisfy both readings, and parallel leaves resolve it in
opposite directions — one files under the grant, one relocates its lead to the
successor row. Both outcomes are defensible; the divergence is the defect.
Resolution: the seed template picks one — name the grant as an explicit
exception to the empty-diff requirement, or route leads to the successor row.

**Wiki gates regenerate link rows outside the child's authored surface and from
directories that are not corpus entries.** A child fenced to write only its own
entry directories still runs the wiki gates, which rewrite generated link rows
in area indexes outside the fence — the letter of the fence is broken by the
tool on every conforming run, and every conforming child meets the contradiction
independently. A second failure comes from discovery: an evidence runner can
materialize an ignored directory such as `data/` beneath a tracked entry;
`wiki update` scaffolds an `_index.md` inside it and writes a link row into the
tracked parent index. When the runtime directory is absent from a fresh
checkout, that row dangles, and a later update preserves it rather than proving
that the target belongs to the corpus. Gate ordering makes the defect recurrent:
a runner before the wiki sweep recreates the directory and therefore recreates
the tracked row. Resolution: fence wording carves out tool-regenerated link rows
explicitly, and wiki discovery skips paths ignored by git. Until discovery is
fixed, scratch-emitting runners under tracked trees clean at exit before the
first wiki sweep, and an already-generated row is removed explicitly (or pruned
under a reviewed update) before regeneration.

**An authoring seat's containment rule bars it from the gates that accept its
own product.** A seat fenced to write no tracked path cannot run the corpus gate
battery in situ on a claim it is authoring — the ledger check cannot pass until
the generated ledger regenerates, and regeneration writes a tracked file — so
the authored product ships gate-unchecked unless the seat improvises. The
working shape exists: copy the corpus into scratch, run the write-bearing gates
there, and carry only the verdict. Resolution: the canon names the scratch-clone
pre-flight as the authoring seat's gate path, rather than leaving each seat to
choose between breaking containment and shipping unchecked.

**Plans can assign work to seats whose charters forbid it.** A plan or close-out
manifest that hands memory-drain edits, tracked-path repairs, or one-keystroke
fixes to a detached seat collides with that seat's own write-fence; the seat
must either break its charter or hand the work back, and parallel instances
resolve it in both directions. The friction recurs at wind-down, where the seat
that finds a defect is often the seat least licensed to fix it. Resolution:
plan-continuation vocabulary names, per artifact class, which seat may execute
the edit — and a defect found by a write-fenced seat is staged in scratch with
its exact fix, never applied.

## Seed templates that cannot be deployed as written

**A step profile declared a verbatim fill can contain a placeholder that needs
substitution.** A verifier profile pinned as copy-this-exactly carries
`git cat-file -e <commit>`; copied literally, the shell parses `<commit>` as an
input redirection and the isolation check is unusable, so every deployer must
substitute — against the profile's own verbatim declaration. Resolution: a
template is either verbatim (no placeholders) or a fill (placeholders named,
substitution table beside it); a declared-verbatim surface containing an
angle-bracket slot is a canon defect, not a deployment option.

**Seed fidelity checks that stop at frontmatter let body drift ship.** A
spawn-time seed check that byte-verifies pins and frontmatter but never diffs a
step's BODY against its canonical fence cannot catch drift in the instructions
themselves; and a canonical fence that itself contains fenced code blocks needs
a four-backtick outer fence, or mechanical extraction silently corrupts the
nesting. Resolution: spawn batteries byte-diff whole step bodies against the
canonical fences, and canonical fences carry four-backtick outers so extraction
is mechanical.

**A quick-accepting gate battery never exercises full scope on green.** The
shipped battery pattern `main.py --quick || main.py` runs the full evidence leg
only when quick mode FAILS, so a green battery proves quick scope only, on every
claim whose driver accepts `--quick` — and every lane that copies the template
inherits the hole. Resolution: batteries carry explicit full-mode legs for
filings of record; quick mode is a fast pre-check, never the acceptance.

**Generated verify indexes lint incomplete until a human fills them.** The
verify-adoption flow emits index pages whose desc and content need hand-filling
before the wiki lint is note-free, so a mechanically generated adoption cannot
pass the very gate it exists to satisfy without an undocumented manual step.
Resolution: the generator takes desc/content inputs, or emits lint-clean stubs
and names the fill as part of the ceremony.

**A cloned step template can carry a charge naming the wrong subject.** A
steward seed cloned from an earlier wave kept the earlier wave's claim id in its
charge sentence while every binding surface of the deployment pinned a different
claim — a template variable filled in one place and stale in another.
Resolution: a seed's charge takes its subject from one declared slot, and the
spawn battery greps the charge against the binding pins.

**Commission templates ship mechanical details that fail at their boundary.** A
generic verification instruction can be inapplicable at a boundary case the
template never names (an order-certificate check whose defining premise
degenerates at the smallest parameter), and a template-mandated artifact can be
emitted in a format its own consumer cannot parse (a checksum manifest written
space-separated where the standard verifier requires two-space form), or not
emitted at all while the template names it. Each defect is small; each deployer
meets it alone. Resolution: templates state their boundary behavior and their
artifact formats by example, and the format example is one the standard verifier
accepts.

## Report contracts without a report surface

**A substantive report contract with no mandated skeleton makes every mechanical
pre-check an invention.** When a charter states what a report must establish but
not the shape it takes, a battery that pre-checks reports must invent its own
anchors — and an invented anchor set can produce false findings on every real
report while silently skipping the substantive core it cannot locate.
Resolution: keep the charter substantive, and mandate a per-commission report
skeleton (exact second-level headings) at seed level; the skeleton is what makes
a mechanical pre-check legitimate.

**Reports filed only on child branches are homeless at teardown.** When filed
reports live under a child's node tree, merge-up strips them; durability then
rides on grading records quoting them and on keeper-leg adoption before teardown
— a race the contract never names. Resolution: the charter names a durable
report home at filing time.

## Commissions that outrun the record

**A commission can aim a probe at ground the corpus has already recorded dead.**
Probe targets fixed at commissioning are not re-reconciled against the graves
and their reopen conditions at the worker's PLAN, so a worker can spend its
window on a recorded-dead route unless it re-derives the reconciliation itself.
Resolution: wherever a commission aims probes at previously walled ground,
probe-vs-graves reconciliation is a named PLAN-time duty, with retargeting
authority stated.

**A commission's edit-site list can name generated views as edit targets.**
Sites enumerated for repair sometimes live in files that regenerate from other
sources; an executor that edits them as instructed loses the edit at the next
regeneration, or hand-edits a surface the corpus law forbids hand-editing.
Resolution: commission edit-site lists name source surfaces only, with the
generated echoes listed as verification sites. The converse bites packet
appliers: a byte-exact edit packet that repoints statement-internal citations is
not a complete patch, because ledger rows carry full statement text and index
link-descs follow the source — the generated views move non-trivially after the
packet applies. Resolution: every packet-apply recipe ends "regenerate the
generated views, then run the gates"; the packet's file list is never the change
set.

**A commission's completion criterion can outrun the docket its lanes were
chartered to satisfy.** A closure requirement drafted before the charters are
cut can quantify over more than any charter does — a board requirement asking
that four route candidates be probe-backed while the commissioned docket names
two backfills — so no lane's correct completion clears the requirement as
written, and every lane is nonetheless correct by its own charter. The gap is
invisible while the lanes run, because each lane reports against its charter and
none is asked about the requirement's count; it surfaces at the closure audit,
where the seats still standing are precisely the ones that cannot commission the
missing work. Read from the closure side it also mis-reads as a lane shortfall
rather than a drafting fact, and the audit that names it must say which it is.
The captain owned this mismatch: the drafting error was the captain's own, not a
lane's shortfall. Resolution: closure requirements and lane charters reconcile
when the charters are cut — a requirement quantifying over more than its
charters is narrowed to them, or the charter covering the remainder is cut with
it — and a closure audit reports an unchartered requirement as a drafting
defect, never as a lane's shortfall.

## Attestation the harness does not carry

**Detached-step model stamps are self-declared, not harness-attested.** The
activity record carries no model column, so a detached record's model stamp can
be checked only against circumstantial artifacts — an engine's error-file
timestamps, a session's stated identity — while the deployed pin names intent
and nothing attests execution. The intent surface itself can also move: seat
pins swapped orchestrator-side mid-run make stamp-vs-pin a NO-OP for records
written under the old pin, so the check certifies configuration history, not
execution. Resolution: the harness records the serving model per step in the
activity surface, making stamp-vs-pin a mechanical check against execution
rather than intent.

**Radio listings are not a delivery-complete view at either endpoint.** In the
sender-side mode, a send can be delivered yet absent from its own outbox
listing; grading that record from the sender listing alone turns a visibility
defect into a false-record verdict even though the recipient archive settles
delivery. In the receiver-side mode, a newly created directive can be absent
from one inbox listing and appear on a later read, so one listing is not a
stable cut of the directives that govern the reader. Resolution: listings expose
a delivery sequence or freshness watermark and provide read-after-write
consistency. Until then, claimed sends are audited against the recipient
archive, and every action that depends on current directives begins with a fresh
inbox read.

## Verification fences that the shape of the evidence defeats

**A read-only fence over evidence can be unsatisfiable against the very
reproduction the fence demands.** A verifying step is required to re-run every
computation from the artifacts as they were left, and forbidden to edit any
artifact. Both hold only if the reproduction command does not write into the
evidence directory. A driver script that logs beside itself — the natural shape,
and the one a producing step's own containment rule encourages, since that rule
confines the producer's writes to exactly that directory — makes the documented
rerun command an edit to the evidence it is meant to confirm. The verifier must
then either break the read-only fence or improvise, and an improvisation that is
not canon is indistinguishable from an evasion. Resolution: require a produced
driver to take its output destination as an argument, defaulting to its own
directory; and name the fallback as canon — copy the driver into the verifying
step's own scratch, prove byte equality by digest against the producer's
manifest, and run it there, recording the digest proof so the reproduction is
auditably of the same bytes.

**A per-harness refutation clause reads as single-input, which a route-disjoint
harness cannot satisfy.** A contract line demanding "an input that would make
every harness leg fail" is literally unsatisfiable when the legs partition the
input space by construction — no one input reaches every leg — so a conforming
harness fails a literal reading of the contract it conforms to. Resolution: the
clause names a defect or witness input per leg, not one input across all legs.

**A one-entry-point evidence law fights multi-probe evidence.** The evidence
shape law expects one `main.py` per evidence directory, but a claim can
legitimately carry two independent probes whose independence is the point —
forcing them into one entry point couples what the evidence needs decoupled, and
parking one probe outside the canonical home hides it from the battery.
Resolution: the anatomy names the multi-probe shape — per-probe subdirectories
under `evidence/`, each with its own runnable leg, and an aggregating entry
point whose only job is to run them all.

**Ancestry of a mutable ref is not merge identity.** A post-merge certification
that decides "the lane's work landed" by testing whether the lane branch's tip
is an ancestor of the integrated head tests a predicate that is monotone under
history growth and rewritten by ref motion: it can already be true before the
merge under test (an earlier merge absorbed an older tip), it stays true forever
after, and the same head can flip between certified and refused on nothing but
the branch pointer moving. Such a predicate carries no information about which
merge landed and cannot distinguish the screened candidate from any other state
that dragged the ref along; parameterizing the ref name does not revive it,
because any mutable name has the same defect. Resolution: merge identity is
decided against the hashes the screen recorded — the head under certification is
a two-parent merge whose parents are exactly the screened target and the
screened candidate, with the candidate strictly past any previously absorbed tip
and new to the target line — and a ref-ancestry check is at most a convenience
display, never the certifying predicate.

**A battery that reads the working tree must first prove the tree is the commit
it certifies.** A verification battery that reads files from a working tree,
while its verdict is quoted as evidence about a committed state, silently
assumes the two are identical: an uncommitted edit, an untracked overlay, or a
generated view drifted from its source makes every downstream green describe a
state no commit pins and no later re-run can reproduce. The hole is invisible in
the battery's own output — every check honestly passes against what it read —
and no check downstream of the reads can close it. Resolution: a battery whose
inputs are working-tree reads carries an explicit cleanliness precondition — the
tracked surface clean against the revision under certification, untracked
overlays named or excluded by rule — and refuses, rather than warns, when the
precondition fails; a green taken without the precondition is evidence about the
tree that was read, never about a commit.

**A certification bound to screened hashes still expires if its anchor is
`HEAD`.** Binding a post-merge gate's verdict to operator-screened commit
hashes, rather than to a branch ref's ancestry, is the right repair for a
verdict that a mutable ref could make vacuous. It is only half the repair. The
revision those hashes are *checked against* is a second anchor, and leaving it
hard-wired to `HEAD` re-imports exactly the mutability the hashes removed: the
gate certifies only during the window in which `HEAD` is the merge, and the next
ordinary commit — even one touching nothing but a node's own memory — flips it
to a refusal whose message names a corpus failure that did not occur. The
instrument is then single-use, and a later audit ordered to re-run it reads a
false alarm; that the refusal is recoverable at all depends on an unrelated
implementation choice (resolving the instrument's own package from its file
location rather than from the root under test), which no contract promises.
Resolution: the revision under certification is a first-class parameter —
defaulting to `HEAD` for the ceremony, settable to a hash for any later audit —
and the canon states the rule behind it: a certification whose anchor is not
itself pinned is a one-shot ceremony receipt, not re-runnable evidence, and must
not be ordered re-run as if it were.

## Defaults that contradict across surfaces

**Sync policy has two sources.** The node-type canon specifies `--no-sync` for
every node of every type; a commission rider may require sync on for a whole
class of children. The rider settles its own run, but a spawner reading only the
type canon receives the opposite instruction and has no way to know a rider
exists. Resolution: one surface should own the default and name the exception
mechanism explicitly, rather than leaving the two to be reconciled by whoever
happens to have read both.

**A step charge to spend everything collides with a commission's
wind-down-at-done.** A detached step's charge to spend the whole remainder on
verification depth contradicts a commission rider that requires a done-docket
leaf to finish rather than iterate; a leaf meeting both must pick, and parallel
leaves pick differently. The ruled precedence: wind-down-at-done wins once the
docket is met — the spend-the-remainder charge applies only while the docket is
unmet. Resolution: the step fence states that precedence itself, so the ruling
does not have to be re-made per fleet.

**The fixed step order can invert a filing manifest's merge-before-apply
condition.** A grade lane's filing seat runs before its subtree-intake seat in
the fixed loop, while its manifest conditions filing on the children being
merged; the seat must improvise (read-only screening of child branches plus an
explicit handoff to the intake seat) or violate one surface. The improvisation
held; it is not canon. Resolution: the canon blesses the pattern — read-only
screening plus an explicit intake handoff — for filing seats whose inputs live
on unmerged branches, or the manifest template orders its conditions against the
loop it will run in.

**A commissioned filing map can restate canon and get it backwards.** A lane's
filing map instructed recording content hashes in page provenance where the
corpus law rules the opposite (origin commit and diff history — no hashes, no
seals); nothing screens a map against the law it paraphrases, so the
contradiction survives until a careful seat happens to check. Resolution: filing
maps cite the anatomy's provenance rule instead of restating it; any map
sentence that paraphrases canon carries the citation beside it.

**The evidence law says verify legs are wired into the suite; the batteries run
primary legs only.** The anatomy requires verification legs to follow the same
law as primary evidence legs — deterministic, exit 0, wired into the suite — but
the shipped battery pattern derives its leg list by mapping every changed
evidence path back to the claim's primary `main.py`, so adopted
`evidence/verify/` legs are never executed by any battery: the corpus already
holds over a hundred such legs with no automated coverage, and a green battery
silently under-claims. The law asks for what the tooling does not do, and the
mismatch is invisible from either side alone. Resolution: a ruling — either the
law narrows "wired into the suite" to primary legs with verify legs run at
adoption and at promotion ceremonies, or the batteries widen to execute verify
legs; the silent middle is the state to leave.

## Width laws that outrun their caps

**A one-worker-per-item directive can exceed the descendant cap it ships with.**
When a docket enumerates more items than the node's descendant allowance permits
workers, the node must bundle — which is the right call, but it is made against
the letter of the directive. Resolution: a width directive should be expressed
as a preference ordered against the cap ("one per item where the cap permits;
otherwise bundle by coherent family and keep a per-item ledger"), so that a
complete docket and a respected cap are never in tension.

## Source capsules that omit what their propositions quantify over

**A dormant-source capsule may assert exceptions it never names.** A capsule
that states a bound holding "except two explicit stems", without naming the
stems or carrying the table, is not a filing source: it cannot be carried, only
reconstructed. A node that treats such prose as warrant files a placeholder.
Resolution: flag a source capsule whose proposition quantifies over objects the
capsule does not exhibit, so the obligation to reconstruct is visible before a
lane budgets for carriage.

## Ownership boundaries that leave an unwritten merge obligation

**Disjoint file ownership between parallel siblings can strand a cross-link.**
When one node owns a page's prose and a sibling concurrently creates the claims
that page will need to link, neither can complete the link: the owner cannot
reference claims that do not yet exist on its branch without failing reference
lint, and the sibling must not edit a page it does not own. The contract works
only because the parent silently inherits the reconciliation. Resolution: make
the merge-time obligation explicit in the ownership contract — a named parent
task, not a gap that happens to be filled.

**Disjoint source ownership does not make a merge conflict-free, because
generated views are jointly written.** An ownership contract that assigns each
parallel sibling a disjoint set of source files still leaves them all writing
the same generated view — the claim ledger regenerates from every branch that
mints or edits a claim. Two siblings whose source edits do not overlap by a
single line therefore conflict in the generated file, on every merge after the
first. The conflict is mechanical and its resolution is fixed (take either side
of the generated file, then regenerate), but nothing in the contract says so, so
it reads as a contract violation to whoever meets it first — and the first to
meet it is a lane manager merging its own sub-children, not the node that wrote
the contract. Resolution: the ownership contract should name generated views as
jointly-written surfaces, state their resolution as mechanical, and say plainly
that a conflict confined to them is expected rather than a breach. A merge
screen should likewise distinguish "cannot build the tree" from "the candidate
is defective".

## Scope gates that admit paths, not content

**A path admission granted for a named edit class licenses every edit to those
bytes.** A merge screen's scope check rules on paths: when a docket authorizes a
mechanical edit class on a page outside the lane's prefixes (a citation
re-point, a promotion-only reconciliation) and the gate admits the page by exact
path, the admission cannot distinguish the authorized mechanical edit from a
substantive one arriving in the same diff — new argument paragraphs and
retargeted citations ride through the same admitted path, and the screen is
correct by its own law while the merge decision still needs a reader. The
screen's own limits section names the class; the allocation grant is where it
bites. Resolution: an admission carries its license class in the ruling record,
and a merge whose diff touches an admitted path is read against that class
before the verdict is consumed — path admission is entry, never license.

## A stale law written as an edge rule, practiced as a content rule

**The transitive-dependent stale sentence is contradicted by the corpus's own
practice.** The verify canon's mechanical sentence marks every transitive
dependent of a refuted row stale on the dependency edge alone. The corpus's
practice distinguishes three categories: a row that consumes refuted content
takes `standing: stale`, as ever; a successor that cites the predecessor it
repairs takes no mark (the repair-lineage precedents); and a consumer of a
proven-surviving fragment of a refuted row is conservatively marked pending a
ruled exemption — rule the categories, not the exemption. The substantive test
in the corpus law survives all three categories untouched; only the mechanical
edge sentence conflicts. Ids never move in any category: mint discipline belongs
to the immutability law, the mark to the stale law — a category decides the
mark, never the id. Resolution: the canon adopts the category framing in place
of the edge sentence; the fragment-consumer category's final form is a sponsor
ruling, with the conservative mark as the interim.

## Dependency graphs the frontmatter undercounts

**Prose-only citation edges are invisible to mechanical blast-radius sweeps.** A
row can consume another row's content in statement or proof prose while
declaring no dependency edge, and a row can cite a construction whose own proof
cites back the other way — so the frontmatter graph undercounts the true reads
in both directions. A refutation's dependent inventory built from declared edges
alone misses exposed rows, and an adjudication that trusts a relayed site list
inherits its omissions. Resolution: the anatomy states when a citation owes a
declared edge (substantive consumption of a result — never prose context, and
never the reverse direction where the cited row realizes this row's
construction); blast-radius sweeps are defined over prose citations, with the
frontmatter edge as an index into the sweep, not the census.

**Decorative declared edges make mechanical blast-radius sweeps over-count.** A
row can name another row in frontmatter `depends_on` even though no statement or
proof site consumes the cited result; L302's declared L204 edge is the verified
instance. A sweep over declared edges then books the row as exposed to the cited
row's defect and inflates the blast radius. This is the explicit mirror of the
prose-only undercount above: the frontmatter graph can omit substantive reads
and include non-consumption edges, so it is neither complete nor sound as a
dependency census. Resolution: `depends_on` is maintained as a
substantive-consumption assertion, decorative lineage or context is recorded on
a different surface, and a blast-radius ruling audits the cited statement and
proof sites before assigning exposure.

## Promotion ceremony that stops at the frontmatter

**The tier ceremony never reconciles the card's own standing prose.** The
claim-card tier flow instructs the commissioner to assert the tier and add a
verification record naming pin, verdict, keeper leg, and grader — but never to
reconcile the card's existing standing paragraph and roadmap boxes with the new
tier. Followed exactly, it lands cards whose frontmatter asserts the promoted
tier while the body still records author-standing prose and an open verification
box; lint and the ledger cannot see the contradiction, and a superseding note
beside the stale prose is what the ceremony's silence invites. Resolution, one
sentence in the tier-flow list: the tier assertion is not complete until the
card's standing paragraph and roadmap boxes state the new standing — a
superseding note is not a repair, and the checked-box law applies to the
verification box like any other.

**Separate-verifier chains graded in one filing have no direct ordering rule.**
The report contract's batch-internal-dependency clause covers one batched
report, but the common case is a chain of separate verifiers graded in a single
filing, reachable only through a dual-reading sentence written as a
doubt-resolution device rather than the ordering rule it is doing the work of.
Resolution: state the rule directly — the cited row is graded and promoted first
in the same filing, with the order recorded on both cards.

## Failure paths the canon leaves unnamed

**Reserve-mode landing mid-iteration inverts audit-before-filing.** When the
budget reserve arrives between the detached verification and the attached audit,
the resolving seat files and commits directly rather than strand the product —
disclosed, it works, but it bypasses the audit-before-filing order the canon
wants and the move is improvised each time. Resolution: the canon names the
wind-down filing protocol — what may file without an audit, at what rung, and
how the next reader is told.

**A loop force-commit can swallow a child's finish and the done node keeps
iterating.** The force-commit backstop can land over a child's wind-down
sequence so its finish never books, and a node whose docket is met burns further
iterations as an active node. Resolution: the backstop preserves a pending
finish, or the finish ceremony is idempotent across a swallowed commit.

**Detached seats die at a real rate, and a same-iteration retry inherits
current-stamped scratch.** The step contract's clear-scratch-and-start-fresh
line is right across iterations but ambiguous for a retry after a mid-run death:
the leftover partial record carries the CURRENT stamp, so a retry can inherit a
dead seat's half-finished record as its own. Archive-and-reverify held where it
was improvised. Resolution: the canon names the crash-retry rule — archive the
partial record, never delete it, re-verify from scratch — and record intake
treats a current stamp as unproven until matched to the pass that is actually
running.
