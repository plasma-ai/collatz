---
name: nodes/verify
desc: |
  The verify charter: how a fresh-context verifier is commissioned,
  seeded, priced, and graded — the only road to tier 1. Seed contents
  and exclusions, subscription independence, the report contract, the
  grading flow on the claim card, vehicle isolation, and the audit
  checklist of canonical failure modes.
tags: []
sources: []
created: 2026-07-24T21:07:58Z
updated: 2026-07-24T21:07:58Z
---

# nodes/verify

The commissioning ceremony behind [[anatomy]]'s tier law: tier 1 is earned by
surviving an independent, fresh-context adversarial verification charged to
refute the claim, and this page is the machinery of that pass. The author's own
hygiene — an in-loop AUDIT step, a tandem exchange — can demote a claim, never
promote it; the isolated vehicle commissioned here — a verify child or an
operator-run verification workflow, per Vehicle isolation below — is the only
road up. Nothing on this page carries route or approach information: any manager
at any depth may run the ceremony.

## When to commission

Commission a verifier when the claim — or a batch of related claims from one
branch — is a tier-1 candidate: a concrete frozen artifact (claim page, proof,
construction, computation) the author believes complete, with the author's own
hygiene already run. Never for exploratory sketches, status reports, or anything
still being revised: freeze first — the seed pins a commit. When a claim's
canonical statement is a section of a shared page, the freeze pins the whole
page and the seed names the section; partial-page freezes are not a thing. The
trigger is objective, never self-assessed — consumption commissions the pass,
and all three of the tier law's hard waits — the kernel send, the tier assertion
itself, and consumption from outside the authoring subtree — wait on its
verdict, per [[anatomy]]'s tier law. A rolling branch's staged tier-0 chain
back-fills as ONE pooled, dependency-ordered batch — the batch-internal citation
rule and the disjoint reproduction leg below carry the mechanics — and piecemeal
out-of-order promotion of a chain voids at the citation clause by construction.
The staged docket survives the chain: a node finishing or winding down with a
staged-but-unrun docket runs it, hands it to its parent as a named intake item,
or files the debt as an owed verification task on each surviving claim's roadmap
— teardown never discharges it.

## Who commissions, who verifies

The commissioning manager is whoever needs the promotion graded — typically the
author's parent, or the author itself for claims it publishes upward. The
verifier is structurally independent: never the author, never the author's
tandem partner, never a node that built on the claim. One verifier may batch
related claims from one branch, filing per-claim verdicts.

When the commissioning manager IS the author, the seed-exclusion compliance
check and the report grading cannot rest with the conflicted party alone: the
author's parent independently re-checks the seed against the exclusion rules and
re-grades the report against the contract before any tier change, and the claim
card names both graders. Authors still run the ceremony; the parent
countersigns, and the tier assertion itself is the countersigning parent's act,
never the author's.

**Subscription independence.** Spawning auto-wires child subscriptions at
unpredictable moments — a check that passes right after init can still be
invalidated when the node starts — so the load-bearing control is seed-side, not
parent-side. Every verifier seed carries the first-plan self-check: "You are
deliberately not subscribed to anything — verify your subscription table is
EMPTY at your first PLAN, unsubscribe anything auto-wired, record the check in
your report, and do not subscribe to any channel before your verdict is filed."
The parent-side post-start check (unsubscribe anything auto-wired, verify zero
rows, record it in the commissioning record) is an advisory backstop — run it,
but never treat it as sufficient alone. When subscription rows are found late,
read-forensics decide: zero messages consumed means the blind held
(caught-and-fixed, recorded); nonzero means contamination, and the verdict
requires a replacement verifier. Tandem cross-subscription is a recipe for
tandem siblings only — never pattern-match it onto verifiers.

## Pricing and configuration

The cost cap is at least max($50, 25% of the author's attributable spend on the
claim(s)); estimate and round up when attribution is unclear. The commissioning
record shows the arithmetic explicitly — "cap $X vs author spend ~$Y → 25% = $Z,
floor $50" — so graders can check the effort floor without reconstructing it;
"well above the floor" without numbers is noncompliant. The record rides the
commissioning manager's node memory while the pass runs and lands with the
graded report under the claim's `evidence/verify/` at adoption — graders read it
there. Measured per-claim verification economics (pooled dockets,
previously-attacked vs never-attacked pricing) live in
[[nodes/node_authoring|node_authoring]] — read them there; the formula here is
the binding minimum.

Configure as a single-mission leaf: `--no-sync`, spawn allowances 0/0/0, and a
step timeout sized up when the harness re-runs are heavy (millions of checks,
kernel builds) — a detached step killed by its timeout force-commits with no
output, which silently voids the pass. Steer by editing the seed (re-read every
step) and require a one-line outbox update at each COMMIT so the verifier never
looks dead.

## The seed — the whole seed, nothing else

01. The seed opens per [[nodes/node_authoring|node_authoring]]'s preamble law
    (the binding context every NODE.md carries, read in its stated order).
02. The refutation charge: "Your mission is to REFUTE the claim(s) below. You
    succeed by finding a real error, a counterexample, an unproved load-bearing
    step, or a banned move from the audit checklist. You do not succeed by
    agreeing. If your strongest attacks fail, file a refutation-failed report
    meeting the report contract — a report that does not exhibit real attacks is
    void."
03. The exact claim statement(s), copied from the claim card, each with its map
    convention named, and the row-context list naming EVERY ledger row the
    frozen page consumes — walked from the frozen bytes, not from the author's
    summary: a schedule sentence can consume a live tier-1 row the headline
    premises never mention. A seed that omits a consumed row forces the sealed
    verifier to discover the dependency itself and file a priority seed-defect
    notice mid-run; the omission books as a commissioning-record defect.
04. The frozen artifact: branch, commit, and the paths of the claim pages and
    any code. The verifier reads committed bytes (`git archive <commit>` into a
    scratch directory), never the author's working tree. Three fences ride the
    freeze. Search hygiene: every search the verifier runs names an allowed file
    or path — path-scoped reads of the extracted archive only, never repo-wide
    `grep`/`rg` over the working tree, which can surface contaminating surfaces
    (predecessor records, sibling verdicts) and voids the blind. Process-listing
    fence: process-listing commands whose output carries other processes'
    COMMAND LINES — `ps` with a command column, `pgrep -fl`, `top`-family with
    command display, reading other processes' `/proc`-style state — are
    forbidden: sibling node sessions' command lines carry seeded prompt
    surfaces, and printing one into the verifier's context voids the blind
    exactly like a repo-wide grep. Diagnostic process checks use pid-files or
    the verifier's own shell's job table, or do not happen; a breached fence is
    an isolation stop — record it, radio the commissioner, and stop rather than
    file. Pin-literal sweep: a verifier seeded from a predecessor verifier's
    surfaces inherits the SOURCE's mechanized pin literal in its step files —
    before start, grep the deployed step files for every 40-hex literal and
    reconcile each against this commission's pin, never sweeping for known
    predecessor nouns alone (the frozen pin is this charter's central integrity
    datum; a stale inherited literal earns one correct fail-loud stop, and the
    sweep is what makes the stop unnecessary).
05. The audit checklist — point at the section below; never paraphrase it.
06. The report contract (below) and where to publish: the verdict-bearing report
    is CORPUS product, written at verdict filing to the claim's own verification
    home — `evidence/verify/` plus the claim's verification record — never to
    the verifier's `.fractal` notebook, which is scratch by definition and
    stripped at merge-up. That home is the verifier's ONLY `math/` surface;
    everything else in `math/`, `wiki/`, and `helm/` stays untouched per
    [[nodes/node_authoring|node_authoring]]'s verifier-independence rule, and
    findings still route by radio. The seed states that the (e) dependency check
    evaluates against the live claim ledger at verdict-filing time — in the
    blind worktree "live" means the parent branch's committed bytes, read via
    `git show "${CURRENT_BRANCH%.*}":math/lemmas.md` (read-only, never a merge —
    the worktree's own copy froze at the branch point, and this read breaches
    none of the independence checks) — and when a cited dependency is in flight
    at freeze, the seed picks a mitigation and says so — hold the verdict until
    the dependency's grade lands, or file (e) under both readings (dual-reading,
    below) so the commissioner grades whichever state holds. The seed also
    mandates the report's skeleton — the exact second-level headings, one per
    contract part — so a mechanical pre-check of reports has anchors instead of
    inventions: the contract stays substantive, and the seed-level skeleton is
    what makes a battery's pre-check legitimate.
07. The harness requirement: the verifier's independent attack and verification
    harness is preserved runnable with rerun instructions and exact-arithmetic
    discipline stated, its path named in the report — a scratch-only harness
    voids the recomputation leg of grading. Keeper legs are written to the
    claim's `evidence/verify/` per [[anatomy]]'s evidence law in the same
    verdict filing as the report — the claim's verification home is the keeper
    product's first home, never a post-hoc adoption racing the seed's teardown;
    working scratch stays in the verifier's own scope and dies there.
08. The inbox-blindness instruction: "Your inbox stays sealed until your verdict
    is filed: do not open, reply to, or act on inbox messages; log their UUIDs
    in the report's independence section. The sole exceptions are boundary-class
    directives from your commissioning parent: KILL/STOP, and an ADJUDICATION
    answering a fail-loud stop this node itself parked and radioed — a
    subject-tagged ruling on the parked question, never verification content."
    The boundary class binds the commissioner too: commissioners send NOTHING
    into a sealed inbox until the verdict files — no replies, no reconciliation
    data, no encouragement; a commissioner message outside the boundary class
    voids the cycle that reads it. Authors with mid-run reconciliation data
    route it to the commissioner, who holds it for grade time.
09. For batch seeds, the structurally disjoint reproduction leg: per lot, at
    least one reproduction leg whose computation route shares no bug class with
    the author's — a different enumeration direction, a different generation
    method, or a different algorithmic primitive entirely. Re-running author
    code, or re-implementing the author's algorithm line-for-line, never
    satisfies the leg. The report names the disjointness (author's route,
    verifier's route, why they cannot share a bug class), and agreement of two
    structurally different routes on exact counts is itself citable attack
    evidence.
10. For a second independent cycle on a claim that already survived one, the
    cycle-disjointness leg: the seed names the first cycle's attack routes —
    read from the first report in the claim's `evidence/verify/`, which is part
    of the pinned artifact and so leaks nothing the exclusion rules forbid — and
    mandates structurally different ones: a different attack surface, a
    different reproduction primitive, a different refutation strategy.
    Re-running the first cycle's attacks, however independently, is one attack
    twice; two survived cycles count as two only when the second cycle's routes
    could not share a blind spot with the first's, and the report names the
    disjointness the way rule 9 does for the author's route.

**Exclude — hard rules, checked by whoever grades the report.** No author plan,
memory, motivating narrative, or any "why we believe this" text — the artifact
is the claim page, not the author's summary of it. No subscriptions before the
verdict files. No route or sibling information beyond the artifact itself.

## Report contract — void if any part is missing

(a) Each claim restated in the verifier's own words. (b) An item-by-item verdict
against the audit checklist — every bulleted mode in that section, the canonical
modes and the named patterns alike — with not-applicable filed as a verdict,
never silence; the two pointed-elsewhere disciplines are checked under their
home pages' rules, their findings filed where they bite, never as (b) line
items. (c) The weakest steps (up to three) re-derived in the verifier's own
words. (d) The strongest attack attempted and why it failed. (e) The dependency
check: every claim CONSUMED as a premise the proof's validity rides on stands at
tier ≥ 1, with no `standing: stale` mark, in the live claim ledger at
verdict-filing time — a tier-0 load-bearing citation fails the claim's audit
outright. A claim appearing only as the identification or refutation target, as
quoted definitional material (admissible only when the verifier confirms it is
well-defined without the tier-0 claim's unproven assertions), or as terminology
is not an (e) citation; when in doubt, file the dual reading — (e) under both
the dependency's current and pending tier — and the commissioning chain
classifies. Batched reports file (a)–(e) per claim.

Batch-internal dependencies: a citation of a claim in the same batched report
satisfies (e) if and only if the cited claim itself passes in that report, and
the report states the verification ordering — cited claims verified before
citing ones, no citation cycles. Citations outside the batch must stand at tier
≥ 1, with no `standing: stale` mark, in the ledger at verdict-filing time. A
claim promoted this way lists its batch-internal dependencies on its card
exactly like ledger ones. The same rule holds across separate verifiers graded
in one filing: when one verifier's claim cites another claim graded in the same
filing, the cited claim is graded and promoted first, in that filing — cited
before citing, no cycles — and the ordering is recorded on both cards.

**The report's header block.** Ahead of the per-claim sections the report opens
with the vehicle and the freeze, so the report is self-contained evidence: the
verify vehicle by name, the branch, the pinned commit, and the rooted path of
every claim page, proof page, and code tree read — the seed's frozen-artifact
block, echoed. A report whose reader cannot resolve what was read, or who read
it, is missing part of the contract.

**The independence section.** Beyond the subscription check and the inbox
arrivals, the section records the four isolation facts the verify PREPARE
profile checks each iteration, each read from command output: worktree
committed-clean with no merge commit on the branch; the merge-base against the
parent, unmoved or moved only by parent-side integration of this node's own
commits, with that reading recorded; the pinned commit still resolving; and the
artifact read by `git archive` from that pin, never a working tree. It also
records that the seed's search-hygiene fence held — every search run named an
allowed file or path. The verifier already runs these — the contract is that the
report carries them, since the grader reads the report.

## Grading — the claim-card tier flow

- The commissioning manager grades the report against the contract — pass or
  void, per claim — BEFORE any tier assertion, and is named alongside the
  verifier wherever the tier is asserted.
- A void report is not evidence. Fix the seed (usually a leaked narrative or an
  unfrozen artifact) and re-run; never promote on a void report.
- Refuted: the claim's status and tier fall, with the refutation recorded on the
  claim card; the author hears immediately by radio; and marking follows
  consumption, in three cases: a consumer of the refuted content is marked
  stale; a successor citing the refuted row only as the predecessor it repairs
  is not a dependent and stays unmarked; and a dependent proven to read only
  surviving fragments stays stale all the same — the survival proof travels as a
  fragment-survival note on the stale card per [[anatomy]], and only the verify
  channel, re-proving the dependent whole, lifts the mark. Stale is not refuted
  — the statement stands, but its verification is invalidated: a stale claim may
  not be cited again until re-verified.
- **A kill is a verdict, not a re-docketed claim.** A refuted-as-stated verdict
  is certificate-carried and graded by the commissioning manager against the
  contract like any report; it is not sent through a second docket the way a
  survival earns tier 1. A refutation filed as a theorem in its own right — a
  claim card whose statement is the disproof — travels the full claim pipeline
  like any claim. Kills DO earn independent scrutiny in three cases: stakes (the
  kill flips the standing of a load-bearing row); certificate-free kills (no
  rerunnable witness accompanies the verdict); and pattern anomalies (one
  source's kill rate stands out of line with the fleet's). The instrument is a
  sampled spot-audit run as a verify docket under this charter: the steward
  reruns each sampled witness against the frozen statement in its exact
  convention and files an empirical false-kill rate — the figure
  `helm/ledger.md` reads beside the missed-discovery miss rate. Any unsound kill
  reverts the row's standing, notifies the author by radio like a refutation,
  and widens the sample.
- Refutation failed and contract met: tier 1 per [[anatomy]], asserted by the
  commissioning manager, never the author.
- The tier assertion is not complete until the card's own prose agrees: the
  standing paragraph and the roadmap boxes state the new standing in the same
  filing. A superseding note beside stale prose is not a repair, and the
  checked-box law applies to the verification box like any other.
- The card's verification record attributes by durable references — the frozen
  pin's commit hash, the keeper legs and report under `evidence/verify/`, and
  the grading record quoted on the card — with node names permitted as labels
  beside those references, never as the load-bearing citation (node branches die
  at teardown; commits and corpus paths do not). The report and keeper legs
  already live at the claim's verification home from verdict filing (seed items
  6–7); grading adds the durable judgment: the grading record quotes the
  report's verdict-bearing content on the card, and the commissioning record
  lands beside the report under `evidence/verify/` — named grading duties, with
  no adoption race against teardown left in the ceremony.
- If a passed claim is later refuted, the refutation triggers a re-audit of that
  verifier's other passes.
- **A second independent cycle is a fresh adversarial pass, never a countersign
  of the first.** A second-cycle verifier is commissioned under this charter
  exactly as the first was — structurally independent, charged to refute, its
  seed mandating routes disjoint from the first cycle's (seed rule 10) — and its
  value lies in attacking what the first cycle did not: the corpus holds a
  first-cycle survivor refuted at its second cycle on an exact counterexample
  (the L529 lead `all_low_endpoint_transport`, whose second-cycle record kills
  the canonical-mantissa identification on the witness `d=(1,2)`, `g=(1)`,
  `N=1`, a tuple the first cycle's frozen checker accepts because it shared the
  author leg's stopping rule). That kill is what gives two survived cycles their
  weight: the audit ceiling and the concentration trigger in `helm/` both read
  two cycles, and both presuppose that the second was a real attack.

## Vehicle isolation

A pass earns tier only when run by a named isolated vehicle — a spawned verify
child under this charter, or an operator-run verification workflow — never a
step of the author's own loop (an in-loop ATTACK-II or ATTACK-III, or the
steward's own AUDIT), whatever the model split. The tier assertion names the
vehicle; an assertion whose named pass is a loop step is invalid on sight.

## Audit checklist — the canonical failure modes

Every failure mode here is demotion on sight, wherever found, with the finding
filed in the report:

- "almost all" quietly upgraded to "all";
- induction that presupposes termination;
- probabilistic or averaging heuristics presented as proofs;
- circular use of a statement equivalent to Collatz;
- exceptional sets dropped from density arguments;
- 2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers;
- finite verification (~2^71) cited as more than base-case coverage;
- convergence of a relaxed or averaged system standing in for the actual orbit.

Named patterns checked explicitly, each an instance of a canonical mode above:

- **Model-class transport instead of entailment** (an instance of circular use
  on the classification side): classify an axiom-system or certificate-class
  extension by the model class it admits — what structures satisfy it — never by
  the syntactic form of its axioms; two syntactically parallel extensions can
  differ wildly in strength. The entailment check is mandatory: before calling
  an extension new, check whether the base system already entails it.
- **Uniformity over an infinite family asserted from finitely many instances**
  (an instance of finite verification overreach): a constant or bound verified
  on finitely many family members quietly claimed uniform in the family
  parameter. Every uniformity claim states whether its constants depend on the
  family parameter.
- **Extremal claims are audited in the claim's own units**: a sharpness,
  inf/sup, or attained/not-attained sentence is checked by computing the
  extremum in exactly the claim's own coordinates (exact-rational ratios for a
  ratio claim), never by re-verifying neighboring absolute quantities — slack
  margins, counts, exit codes — however many independent implementations agree
  on those: redundant re-verification of the same coordinates adds no eyes, and
  three structurally independent implementations have unanimously missed an
  inverted inf/sup ratio claim exactly this way.
- **Consequence sentences are claim surfaces**: every "hence X" / "so no Y" on a
  claim page is auditable and refutable on its own, independent of the display
  it follows — attack them separately. A stronger reading of your own corollary
  is a NEW claim (its own id, its own verification), never an in-place upgrade.
  Prefer budget phrasing over forcing phrasing for quantitative consequences
  ("depletes at rate r, repaid by Z" over "forces Z"): budget forms state
  exactly what is proved; forcing forms smuggle a quantifier and die under
  attack.
- **Sequence quantifiers carry inventory bounds in the claim text**: any claim
  quantifying over an infinite family of positions, depths, or germs ("unbounded
  depths force X") must state which inventory it ranges over and carry that
  inventory's boundedness or realizability hypothesis in the claim text —
  dropping it turns a true per-inventory statement into a false global one.
  Authors fence the inventory before the quantifier; verifiers hunt the drift,
  which survives casual reading.
- **A composed statement inherits every owed clause of the cards it composes**
  (an instance of "almost all" quietly upgraded to "all", read across cards):
  when a component card marks a clause owed, source-only, external, or otherwise
  not asserted, a statement that consumes that clause as held is refuted as
  stated however sound its own arithmetic, and contract (e) does not catch it —
  the component may sit at any tier and still not assert what was consumed.
  Authors state the owed clause as an explicit hypothesis or wait for the
  warrant; verifiers read each consumed card's own standing prose against the
  consuming statement clause by clause and attack that joint first.
- **Reproducibility notes are claims**: rerun instructions, "N/N checks pass"
  lines, and harness-coverage statements are auditable claims — rerun the stated
  line verbatim from committed bytes and refute mismatches exactly like
  mathematical statements.
- **Verifier quotations are claims**: a card sentence characterizing a
  verifier's ruling is checked against the frozen report and keeper legs at the
  pinned commit; an absent or reversed ruling is refuted exactly like a
  mathematical statement ([[approach_vetting]]'s process law (ii′)).
- **Verdict words spelled in full**: refutation-failed (the claim survived
  attack) and refuted-as-stated (the pinned statement fell) compress to the same
  abbreviation and are opposites — write the verdict words in full, every time,
  in every surface that carries them.
- **Certified-bracket functions fail loudly**: a numeric routine returning
  brackets or enclosures under a step or iteration cap must raise on cap
  exhaustion, never return the cap artifact as if certified; phase-sensitive
  quantities of periodic data use period-safe windows. The catch pattern:
  hand-derive one instance analytically and refuse to believe the code until
  they agree.
- **A harness leg with no failing input is decoration**: a leg that passes on
  every input whether or not the claim holds checks nothing — for each leg, name
  the input that would make it fail; replace tautological legs with sampled
  checks that can fail on both sides of the claimed boundary.
- **A gate that reads caches instead of re-running is defective**: a final gate
  that parses previously written summaries — return-code green over cached bytes
  — certifies nothing, per [[anatomy]]'s evidence contract. Check explicitly
  that every gate the verdict rides re-executes its generators; re-run them
  yourself where the reading leaves doubt.

Two neighbouring disciplines live elsewhere — point, never restate: statistics
over orbit ensembles deduplicate merged orbits before any significance claim
([[approach_vetting]]'s dedupe-before-testing rule), and every statement clause
needs an evidence leg that would go red if it were false
([[nodes/node_authoring|node_authoring]]'s evidence-tests-its-own-clauses rule).

**Generalize every catch.** When a verifier catches a failure mode on any row,
it does not stop at the instance: it generalizes the mode and runs it as an
audit query against every row it owns. The genre generalizes; the instance is a
sample.
