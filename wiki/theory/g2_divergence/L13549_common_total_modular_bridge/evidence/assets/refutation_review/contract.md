The text below is copied whole from `docs/verification.md`.

## Report contract — void if any part is missing

This complete contract applies to a report used to warrant tier 1. Focused
reviews retain their stated scope and carry no tier. Tier 2 requires a Lean
proof that passes the tier law's axiom audit and an independent whole-statement
fidelity audit; a compiler-assumed proof records `assumes: compiler` under
[[compiler_trust]].

A report opens with a **subject** block containing the reviewer's role and
independence facts, the frozen subject as its repository-relative paths and the
date it was frozen, the exact claim scope and convention, and the independent
reasoning and, when computational, code location and rerun instructions. Its
**independence** section records how the reviewer was separated from authorship,
which material was allowed and actually read, whether the frozen subject stayed
unchanged (what was read is the frozen text of those paths), and whether any
excluded communication or search exposure occurred. It records relevant facts
and their basis, not a runtime transcript. A reader must be able to resolve what
was assessed and why the review qualifies as independent.

Use identifiable sections for every contract part below; in a batch, file
(a)–(e) for each claim. Equivalent descriptive headings are acceptable when the
parts are unambiguous.

- **(a) Restatement.** Restate the claim in the reviewer's own words, preserving
  all quantifiers, scope conditions, and the convention.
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
it is well-defined without relying on the tier-0 claim's unproved assertions. An
explicit hypothesis of a conditional statement is assumed, not certified: the
audit can warrant the implication while leaving its antecedent unresolved. The
reviewer checks that the statement and standing expose this qualification and
that no conditional conclusion is presented as unconditional. When a dependency
is pending, report (e) under both the current and pending standing if the
verdict cannot wait; the grader identifies the applicable reading rather than
granting the prospective tier.

A batch-internal citation satisfies (e) exactly when the cited claim passes in
the same report and the report records an acyclic verification order, cited
claims before citing claims. External dependencies must already satisfy (e). The
same rule applies to separate reports accepted together: grade and promote the
cited claim first, then the consuming claim, and record that ordering on both
cards. Batch-internal dependencies are declared on claim cards like any other
dependencies. Circular promotion does not establish a foundation.

A conclusion needs more than agreement with an author's output. Preserve the
independent mathematical attacks and reasoning. When verification relies on
computation, retain its independent code under the evidence contract, with exact
arithmetic where required, necessary inputs, and concrete rerun instructions. A
scratch-only implementation cannot satisfy that recomputation requirement; a
purely mathematical verification need not manufacture executable evidence.

## Independent routes and repeated review

For a batch whose verification relies on computation, include a reproduction leg
whose route differs structurally from the author's: another enumeration
direction, generation method, or algorithmic primitive. Rerunning author code or
copying its algorithm line for line does not satisfy this requirement. Name both
routes and explain why the relevant suspected bug class cannot affect both in
the same way. Agreement between distinct exact calculations is useful evidence,
but neither agreement nor the word independent supplies a proof by itself.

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
warrant a tier; a tier assertion requires a repaired assignment and valid
review.

If refutation fails and the contract is met, the grader may assert tier 1 under
[[anatomy#tiers|the tier law]]. The claim's verification record cites the frozen
subject, report, independent legs, and grader's accepted judgment. Quote the
verdict-bearing content needed to explain the standing; a temporary worker or
branch name is not the citation. Reconcile standing prose and roadmap items in
the same change. The author never makes their own promotion. An accepted review
is read at its filing. If a load-bearing premise later falls to tier 0 for want
of a retained record rather than by refutation, the acceptance stays in force
and the card discloses the premise's live standing; a grade written conditional
on that premise's tier is governed by its condition.

A grade whose condition names a change to the frozen bytes is read against what
changed. A correction confined to reviewed bytes outside the `statement:` field,
made exactly as the grade specifies and disclosed on the card as the place where
the current text differs from the reviewed text, leaves the acceptance in force.
Any change to the `statement:` field makes the repaired statement a new frozen
subject: the record warrants no tier for it, the card stays author-recorded,
discloses the repair and the grade's condition, and takes a tier only from a
fresh blind review of the repaired statement.

Distinguish a disproof of the frozen statement from a failure in its supplied
proof. A missing hypothesis or unsupported inference defeats that argument; it
does not establish the negation of its conclusion. Without another complete
proof, the target remains unresolved. Marking a statement refuted requires a
counterexample or disproof. Record the exact defect and correct status and tier
to what the record warrants. Inform contributors affected by the error. Reassess
consumers by what they actually read, using statement and proof sites as well as
`depends_on`:

- A consumer whose verification relied on the refuted or unsupported premise
  becomes stale, including when the premise returns to open because its proof
  failed rather than its statement being disproved.
- A successor mentioning the old claim solely as the predecessor it repairs is
  not thereby a dependent and remains unmarked.
- A dependent shown to consume only surviving fragments remains stale until
  independently re-verified as a whole. Preserve the fragment-survival proof on
  its card; it does not itself discharge verification debt.

If only the proposed proof fails, report **proof defective; statement
unresolved**. That is neither a disproof nor a successful verification. Use
**refuted-as-stated** for an actual disproof of the frozen statement, and
**refutation-failed** when the claimed proof survives the commissioned attacks
under the full contract.

Stale does not mean refuted: the statement remains, but its prior verification
no longer warrants use. It cannot be adopted again as a verified premise until
re-verified.

A refuted-as-stated verdict with a rerunnable certificate is graded against this
contract; it does not automatically need an infinite chain of reviews of the
refutation. If the disproof is filed as its own claim, its tier follows the same
requirements as any other claim. A consequential refutation, a missing
rerunnable witness, or an unusually high refutation rate may expose systematic
uncertainty. Decide additional independent review by the criterion above. A
spot-audit reruns the witness against the exact frozen statement and convention;
preserve its mathematical findings while keeping operational sampling records
private. An unsound refutation restores only the standing independently
warranted by the record. Inspect related verdicts for the same failure mode,
including a verifier's other passes when a passed claim is later refuted; this
inspection does not automatically commission another independent review.

Write **refutation-failed** and **refuted-as-stated** in full wherever verdicts
are carried. They are opposites despite sharing initials. Never abbreviate them
into an ambiguous verdict.

## Audit checklist — the canonical failure modes

Every failure mode here is demotion on sight, wherever found, with the finding
filed in the report:

- "almost all" quietly upgraded to "all";
- induction that presupposes termination;
- probabilistic or averaging heuristics presented as proofs;
- circular use of a statement equivalent to the claim;
- exceptional sets dropped from density arguments;
- finite verification cited as more than base-case coverage;
- convergence of a relaxed or averaged system standing in for the actual
  objects.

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
  on those: redundant re-verification of the same coordinates adds no eyes.
- **Consequence sentences are claim surfaces**: every "hence X" / "so no Y" on a
  claim page is auditable and refutable on its own, independent of the display
  it follows — attack them separately. A stronger reading of your own corollary
  is a NEW claim (its own id, its own verification), never an in-place upgrade.
  Prefer budget phrasing over forcing phrasing for quantitative consequences
  ("depletes at rate r, repaid by Z" over "forces Z"): budget forms state
  exactly what is proved; forcing forms smuggle a quantifier and die under
  attack.
- **Carry hypotheses actually used by a quantified argument**: when an argument
  relies on an inventory's boundedness or realizability, state that hypothesis
  and the family it concerns. Dropping it can turn a true per-inventory result
  into an unsupported global assertion. An infinite family does not itself
  require a boundedness hypothesis; valid nonconstructive arguments remain
  available.
- **A composition inherits its unproved premises**: if a component leaves a
  consumed clause owed or unsupported, the claimed proof lacks that link,
  however sound its arithmetic. The source may stand at any tier without
  asserting the clause consumed. State the missing clause as an explicit
  hypothesis or prove it. Without another complete argument, the conclusion
  remains unresolved; refuting its statement requires a disproof, not merely a
  defect in the proposed proof. Read source statements and standing against the
  actual composition.
- **Reproducibility notes are claims**: rerun instructions, "N/N checks pass"
  lines, and harness-coverage statements are auditable claims — rerun the stated
  line verbatim from committed bytes and refute mismatches exactly like
  mathematical statements.
- **Verifier quotations are claims**: a card sentence characterizing a
  verifier's ruling is checked against the filed report and independent legs; an
  absent or reversed ruling is refuted exactly like a mathematical statement;
  see [[approach_vetting]] for source fidelity. The grader or integrator, who
  are not blind, make this check; the reviewer's subject excludes the card's
  standing text.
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

Two neighboring disciplines live elsewhere: account for correlated samples
before statistical inference under [[approach_vetting]], and match each proof or
computational check to its actual coverage under
[[anatomy#evidence|the evidence contract]].

State a discovered failure mode in reusable mathematical terms and preserve its
exact witness or argument. The authorized integrator corrects the reviewed
result and reassesses directly affected consumers. Inspect analogous uses when
there is a concrete reason to suspect the same error and the search is worth its
cost. A reviewer stays inside the commissioned read set; wider independent
review follows the commissioning criterion above.

## This repository's addition to the checklist

**Audit checklist.** The canonical failure modes include one more here, demotion
on sight like the rest and taking its own verdict under report part (b):

- 2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers.

The finite verification the checklist names is the verified range of starts
(~2^71); the actual objects are the integer orbits.
