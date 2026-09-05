---
name: verification
desc: |
  Independent mathematical verification: frozen subjects, fresh-context
  review, report and grading contracts, dependency standing, runnable
  evidence, and the canonical audit checklist. No harness is required.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-09-05T00:00:00Z
---

# verification

Tier 1 is earned by surviving an independent, fresh-context adversarial
verification charged to refute the claim. This page defines the mathematical
contract for that review, regardless of whether people, isolated agent sessions,
or another workflow perform it. The tier law and claim layout live in
[[anatomy|the corpus law]].

An author's checks, a collaborator's exchange, or another step in the author's
own working context can find errors and demote a claim. They do not establish
independent verification or permit self-promotion. Splitting the task between
models or tools without isolating the reviewer does not change that fact.

## When to verify

Freeze a concrete claim page, proof, construction, or computation after the
author's own checks have run. An exploratory sketch or a subject still being
revised is not ready for a tier assertion. When a claim's canonical statement is
a section of a shared page, freeze the whole page and identify the section.

Verification becomes required when a claim is adopted as a load-bearing input,
under [[anatomy#tiers|the tier law]]. Kernel handoff, tier assertion, and
adoption outside the author's provisional line of work wait for the verdict.
Related claims may form one dependency-ordered batch. Closing a project or
ending a working session does not discharge an audit obligation: retain the
unresolved verification debt on every surviving claim until it is addressed.

## Independence and the assignment

The reviewer is never the author, a collaborator who helped construct the claim,
or someone whose purportedly independent review context already built on it. The
grader is distinct from both the author and the reviewer: reviewing a claim does
not authorize grading one's own report. Identify both roles. A review is a
distinct, isolated assignment, not a named step in the author's own loop.

An author may request review and assemble its inputs, but cannot be the sole
judge of either independence or the report. A non-author grader independently
checks the assignment against the exclusions below, grades the report, and makes
any tier assertion. Name that grader and the reviewer on the claim card. If more
than one grader is needed to resolve a conflict, preserve their distinct
judgments and identify who authorized the resulting standing.

The assignment contains:

1. A refutation charge: find a real error, a counterexample, an unproved
   load-bearing step, or a failure from the audit checklist. Agreement is not
   the goal. A surviving claim needs a report that exhibits serious attacks.
2. Each exact claim statement, its map convention, and the full list of ledger
   rows consumed by the frozen statement and proof. Derive this list from the
   frozen bytes, including consequence and schedule sentences; an author's
   summary is insufficient. An omitted consumed row is an assignment defect that
   the reviewer must disclose and the grader must resolve.
3. The exact subject: immutable source revision and repository-relative paths
   for the claim, proof, code, and required inputs. Read a frozen extraction,
   not an author's changing working tree. A preserved snapshot may replace a
   historical revision that is no longer available, provided its exact contents
   and relation to the original reviewed subject remain explicit.
4. The complete audit checklist and report contract on this page, without a
   shortened substitute.
5. The claim's durable verification home, normally `evidence/verify/`, and
   instructions to preserve the independent code and required mathematical
   inputs with the report. Temporary work stays in ignored scratch.
6. How to check dependency standing at verdict filing. If a dependency's grade
   is pending, either hold the verdict or report both current and prospective
   readings so the grader can apply the one warranted at integration.
7. For a batch, the required structurally disjoint reproduction leg. For a
   second cycle, the prior cycle's attack routes and the required distinct
   attacks, as specified below.

**Exclusions.** Do not supply the author's plans, memory, motivating narrative,
private explanations of why the claim should be true, sibling verdicts, or
unrelated approach information. The public frozen artifact is the subject, not
an author's advocacy for it. Read only allowed material while blind; a broad
search that exposes excluded information contaminates the review just as a
direct message does. Prior-cycle attacks deliberately included for a second
independent cycle are the explicit exception, not permission to read unrelated
reviews.

Do not feed substantive reconciliation, encouragement, or verification content
into a blind review before its verdict. A stop directive or a ruling resolving
an isolation boundary may be conveyed without introducing mathematical content.
An isolation breach must be disclosed immediately and resolved before a verdict
is accepted. If excluded content reached the reviewer's context, use a fresh
reviewer; merely closing the channel afterward does not restore independence.

## Exact subjects and durable evidence

The report identifies who reviewed what: the exact statement or section, map
convention, proof and code paths, required inputs, and frozen source revision or
preserved snapshot. Every reference needed to reconstruct the assessed subject
must resolve from an ordinary clone. Private branches and temporary files are
not the evidence citation.

A report remains about the subject it actually assessed. A later correction can
be supported by a new assessment; editing an old report to imply that it
reviewed the correction is not allowed. Mechanical path maintenance may make a
retained report or leg runnable after reorganization, provided the mathematical
checks and subject remain unchanged and the transformation is visible in version
control. Preserve exact historical inputs before a history reset removes their
source revisions. A commit hash whose object is unavailable is insufficient.

The durable record contains the mathematical reasoning, verdict, dependency
check, reviewer and grader attribution, relevant independence facts, and
runnable independent checks. It excludes launch commands, current allocations,
spending arithmetic, inbox transcripts, message identifiers, process snapshots,
and chronological run logs. An old commissioning record may be reduced to its
necessary subject and independence facts without pretending it reviewed a new
subject or removing the justification for an accepted tier. Preserve witnesses,
finite data, and useful coverage required for recomputation as mathematical
assets, even if a search originally generated them.

## Report contract — void if any part is missing

A report opens with a **subject** block containing the reviewer identity, the
frozen subject and its paths, the exact claim scope and convention, and the
independent code's location and rerun instructions. Its **independence** section
records how the reviewer was separated from authorship, which material was
allowed and actually read, whether the frozen subject stayed unchanged, and
whether any excluded communication or search exposure occurred. It records
relevant facts and their basis, not a runtime transcript. A reader must be able
to resolve what was assessed and why the review qualifies as independent.

Use identifiable sections for every contract part below; in a batch, file
(a)–(e) for each claim. Equivalent descriptive headings are acceptable when the
parts are unambiguous.

- **(a) Restatement.** Restate the claim in the reviewer's own words, preserving
  all quantifiers, scope conditions, and the map convention.
- **(b) Checklist verdicts.** Give an item-by-item verdict against every
  bulleted canonical failure mode and named pattern below. Mark an inapplicable
  mode explicitly; silence is not a verdict. The two disciplines referenced
  after the list are checked under their home pages and reported where they
  apply, rather than counted as additional checklist items.
- **(c) Weakest steps.** Re-derive the weakest steps, up to three, in the
  reviewer's own words.
- **(d) Strongest attack.** Explain the strongest attack attempted and why it
  failed, or exhibit the defect and its exact witness if it succeeded.
- **(e) Dependencies.** Every claim consumed as a premise on which the proof's
  validity rests must stand at tier at least 1, with no `standing: stale` mark,
  in the live claim ledger at verdict filing. A tier-0 load-bearing citation
  fails the audit. Record the dependency reading used; do not silently use the
  frozen ledger when the relevant standing has changed.

A claim mentioned only as the identification or refutation target, as
terminology, or as quoted definitional material is not automatically an (e)
citation. Definitional material is admissible only after the reviewer confirms
it is well-defined without relying on the tier-0 claim's unproved assertions.
When a dependency is pending, report (e) under both the current and pending
standing if the verdict cannot wait; the grader identifies the applicable
reading rather than granting the prospective tier.

A batch-internal citation satisfies (e) exactly when the cited claim passes in
the same report and the report records an acyclic verification order, cited
claims before citing claims. External dependencies must already satisfy (e). The
same rule applies to separate reports accepted together: grade and promote the
cited claim first, then the consuming claim, and record that ordering on both
cards. Batch-internal dependencies are declared on claim cards like any other
dependencies. Circular promotion does not establish a foundation.

A conclusion needs more than agreement with an author's output. Preserve the
independent attack and reproduction code under the evidence contract, with exact
arithmetic where the statement requires it, all required inputs, and concrete
rerun instructions. A scratch-only implementation cannot satisfy the
recomputation requirement.

## Independent routes and repeated review

For every batch lot, include at least one reproduction leg whose computation
route differs structurally from the author's: another enumeration direction,
generation method, or algorithmic primitive. Rerunning author code or copying
its algorithm line for line does not satisfy this requirement. Name both routes
and explain why the relevant suspected bug class cannot affect both in the same
way. Agreement between distinct exact calculations is useful evidence, but
neither agreement nor the word independent supplies a proof by itself.

A second independent cycle is a fresh adversarial review, not a countersign of
the first. Its assignment identifies the first cycle's attacks from the frozen
report and requires structurally different ones: another attack surface,
reproduction primitive, or refutation strategy. The second report explains the
disjointness. Two repetitions of the same attacks count as one route tested
twice, not two complementary cycles. The mathematical reason is concrete: an
independent implementation can reproduce the same mistaken stopping rule and
miss the same counterexample. A reliability argument that relies on multiple
cycles must establish their distinct coverage.

## Grading and claim standing

A grader distinct from the author and reviewer checks the entire report contract
and independence record, then records **pass** or **void** for each claim before
any promotion. Missing attacks, an unresolved subject defect, or contaminated
context cannot be cured by agreement with the author. A void report does not
warrant a tier: repair the assignment and obtain a valid review.

If refutation fails and the contract is met, the grader may assert tier 1 under
[[anatomy#tiers|the tier law]]. The claim's verification record cites the frozen
subject, report, independent legs, and grader's accepted judgment. Quote the
verdict-bearing content needed to explain the standing; a temporary worker or
branch name is not the citation. Reconcile standing prose and roadmap items in
the same change. The author never makes their own promotion.

If the frozen statement is refuted, record the precise defect or counterexample
and correct the claim's status and tier to what the record warrants. Inform
contributors affected by the error. Reassess consumers by what they actually
read, using statement and proof sites as well as `depends_on`:

- A consumer of the refuted content becomes stale.
- A successor mentioning the old claim solely as the predecessor it repairs is
  not thereby a dependent and remains unmarked.
- A dependent shown to consume only surviving fragments remains stale until
  independently re-verified as a whole. Preserve the fragment-survival proof on
  its card; it does not itself discharge verification debt.

Stale does not mean refuted: the statement remains, but its prior verification
no longer warrants use. It cannot be adopted again as a verified premise until
re-verified.

A refuted-as-stated verdict with a rerunnable certificate is graded against this
contract; it does not automatically need an infinite chain of reviews of the
refutation. If the disproof is filed as its own claim, that claim follows the
ordinary verification pipeline. Obtain additional independent scrutiny when a
refutation changes a load-bearing result, lacks a rerunnable witness, or a
reviewer's or method's unusually high refutation rate suggests systematic error.
A spot-audit reruns the witness against the exact frozen statement and
convention. Preserve its mathematical findings; operational sampling records
stay private. An unsound refutation restores only the standing independently
warranted by the record, not an unsupported tier, and prompts broader review of
related verdicts. A passed claim later refuted likewise triggers review of that
verifier's other passes.

Write **refutation-failed** and **refuted-as-stated** in full wherever verdicts
are carried. They are opposites despite sharing initials. Never abbreviate them
into an ambiguous verdict.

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
([[anatomy#evidence|the evidence contract]]).

**Generalize every catch.** When a verifier catches a failure mode on any row,
it does not stop at the instance: it generalizes the mode and runs it as an
audit query across the affected corpus. The genre generalizes; the instance is a
sample.
