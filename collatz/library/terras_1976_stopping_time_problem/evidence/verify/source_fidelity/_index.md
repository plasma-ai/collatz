---
name: library/terras_1976_stopping_time_problem/evidence/verify/source_fidelity
desc: |
  Independent fidelity review of the Terras coding and stopping-time extracts; source proofs and consumer standing are outside its verdict.
tags: []
sources: []
created: 2026-09-11T01:51:24Z
updated: 2026-09-11T01:51:40Z
---

# library/terras_1976_stopping_time_problem/evidence/verify/source_fidelity

[[library/terras_1976_stopping_time_problem/evidence/verify/_index|..]]

[[library/terras_1976_stopping_time_problem/evidence/verify/source_fidelity/source_map|source_map]]: Printed-page mapping and reproducible Poppler image instructions for the Terras source-fidelity review.

***

The [original review](assets/REPORT.md.txt) and
[original image map](assets/SOURCE_MAP.md.txt) are the reviewer's documents,
findings theirs; their PDF, manifest and frozen-subject digests, the commission
number in the reviewer line and in the example scratch path, and the harness
names in the exposure paragraph were taken out under convention 9; the reviewer
is named by role and model, and their verdict, subject revision and paths are
unchanged. The two documents were renamed from `REPORT.md.original.txt` and
`SOURCE_MAP.md.original.txt` to the sibling records' `.md.txt` form. This home
was renamed from a directory name carrying that commission number to
`source_fidelity`; the manifest's `durable_home` and the retained review's
durable-home line follow the rename. The exact reviewed inputs are preserved as
plain files under `assets/input/`. This filed copy
changes only wiki metadata, heading levels and retained-input paths, and
writes its subject section in its own sentences: it states that the base
revision is in this repository's history, lists the subject files rather than
tabulating them, and describes the retained copies and the
operating-instruction entries. Archived Markdown input filenames have `.txt`
appended without changing their bytes. The verdict covers the frozen subjects;
source-page links and reading-status metadata added at filing are recorded
separately from those subject bytes.

## Terras source-statement fidelity review

### Subject and verdict

**Reviewer:** a separately commissioned, isolated fresh-context reviewer
(Codex, gpt-6-astra).
This is a focused source-statement fidelity review, not a proof audit, a claim
tier review, or a grading decision.

**Verdict:** no source-statement fidelity defect was found in the two frozen
extracts or in the reviewed source-card reading-status and application
presentation. No correction is required within this scope. The inherited
**Corpus context** assertions receive no independent truth verdict. This
conclusion applies only to the exact subject bytes below.

The primary source is Riho Terras, *A stopping time problem on the positive
integers*, *Acta Arithmetica* 30 (1976), 241-252. Its canonical retained home is
[the primary PDF](../../../terras_1976_stopping_time_problem.pdf).

The preserved subject is defined by `assets/INPUT_MANIFEST.json`.
Its recorded base revision is
`b761fd5d05184013f7851678bd04dda498db498c`, which is in this repository's
history; the snapshots themselves, rather than an assumption that the extracts
already existed at that revision, identify this review's subject. All paths in
the following list are below
`collatz/library/terras_1976_stopping_time_problem/`.

- `_index.md`
- `theorem_1_2.md`
- `theorems_1_11_and_1_17.md`

The exact snapshots are retained under `assets/input/subject/`, with `.txt`
appended to original Markdown filenames and byte for byte as reviewed,
including the source card's own SHA-256 provenance line for the held PDF; each
subject and consumer row's `snapshot_path` names its retained copy before that
appended `.txt`, and the `source` row's staging path holds no retained copy.
This review's durable home is:
`collatz/library/terras_1976_stopping_time_problem/evidence/verify/source_fidelity/`.
The manifest also identifies the frozen supporting consumer indices by path.
The manifest lists the mathematical inputs only; the operating-instruction
entries the reviewer read (root guidance, README, corpus anatomy and
verification rules, and campaign guidance) are named in prose as isolation
facts and omitted from the manifest because they are not mathematical inputs
(the six operating entries in the reviewer's count of twenty).
For source reconstruction, use the primary PDF at its canonical home; a second
copy at the manifest's original staging path is unnecessary. Consumer
comparisons refer to the retained `assets/input/consumers/` snapshots, not
later live versions.

### Exact scope and assumptions

The review checks the following against the supplied primary source:

- Every mathematical statement, convention, consequence sentence, proof-location
  description, and bounded negative source claim in `theorem_1_2.md` and
  `theorems_1_11_and_1_17.md`.
- The source identity and pagination, the listed reading coverage, the coding and
  stopping-time summary, and the run-start search result on the source card
  (`_index.md`, lines 20-60). The short mathematical description in its
  frontmatter was also compared; no priority or "founding paper" history claim
  was assessed.
- The source-support presentation in those extracts and the source-card closing
  qualification (lines 92-95), using the supplied consumer indices to check
  which uses are described as attribution, comparison, or prospective work.

The full source card was frozen and read. Its inherited **Corpus context**
paragraph (lines 64-90) was read for application context, but its assertions
about corpus proofs, standing, novelty, attribution history, relationships
between claims, and open obligations were **not independently verified as
true**. In particular, this report does not certify the mathematical results of
L205, L32, L71, L93, L37, L22, or the research leads merely because the card
mentions them. Comparisons below concern the declared support relationships in
the supplied indices, not the success of their proofs.

The source's theorems are treated as the primary statements to which the
extracts must be faithful. Their proof correctness is not an assumed result of
this review. Proof text was inspected only as needed to identify the printed
proof locations, the named ingredients, and the bounded source searches. No
source proof, consumer proof, evidence program, or Lean artifact was executed
or independently verified. No live ledger was read and no dependency tier was
adjudicated. The focused verdict therefore establishes neither consumer
standing nor a new mathematical tier.

### Independence and actual exposure

The reviewer had no role in authoring the extraction and received a separate
commission with a closed read set and no proposed mathematical verdict. The
allowed mathematical inputs were exactly the three subject files, the supplied
primary PDF, and the ten consumer indices listed in the manifest. All were
read. Operating material read was the frozen root guidance and README, the
corpus anatomy and verification rules, the campaign verification guidance and
relevant commissioning guidance, the installed PDF skill, and tool
documentation. General links were not followed.

The manifest hash was verified before reading its contents. All twenty listed
input files were checked against their byte counts and SHA-256 values before
substantive reading, and checked again before delivery. They matched and were
not edited. Only the commissioned scratch and delivery surfaces were written.

The supplied PDF was rendered independently with Poppler. All Terras article
pages, printed 241-252, were visually inspected from those new images; enlarged
crops were also made for Definition 1.10, Theorem 1.11, and equation (6).
Author images and author page notes were not used. The sheet/page mapping and
reproduction instructions are retained in `source_map.md`.

No author handoff, message channel, other worktree, sibling review, or excluded
private context was read. No mathematical steering was received before this
verdict. There was no delegation, source acquisition, network access,
repository-wide search or gate, commit, or push. This is an account of the
reviewer's actual exposure, not a claim to have independently inspected the
isolation wiring or provider configuration.

### Source comparison

#### Identity, domains, and normalization

The opening article image identifies Terras, the title, and *Acta Arithmetica*
XXX (1976). The scan contains seven landscape sheets: printed 241 on sheet 1
right; 242-251 on sheets 2-6; and 252 on sheet 7 left. The other halves of the
first and last sheets contain neighboring articles. The ICM marking is visible,
and PDF metadata names ICM as creator. Independent text extraction produced
only seven page separators, consistent with the card's description of a scan
without an extractable text layer. External acquisition history, including the
matwbn origin, was not independently authenticated.

Printed p. 241 defines N = {0,1,2,...}, the oddness indicator X, and
T(n) = (3^{X(n)}n + X(n))/2. Both extracts preserve this domain and shortcut
normalization. Every T step contains one division by 2; the extracted wording
does not replace it by an odd-only accelerated iteration.

Definition 0.1 on p. 241 uses the least **positive** k with T^k(n) < n, sets the
value to infinity if there is no such k, and explicitly records
chi(0) = chi(1) = infinity. The stopping-time extract reproduces these details
and correctly distinguishes descent below the starting value from arrival at 1.
The source itself presents finiteness for every n >= 2 as a conjecture, not as
its density theorem.

#### Theorem 1.2 and Corollaries 1.3-1.4

On p. 242, section 1 defines X_i(n) = X(T^i(n)), with i beginning at zero.
The encoding immediately before Theorem 1.2 has entries X_0 through X_{k-1}.
The extraction therefore correctly places the input's parity in the first
letter and uses exactly k letters.

Theorem 1.2 on p. 242 states, for positive integers n and m, equality of their
length-k encoding vectors if and only if n and m are congruent modulo 2^k.
The extract preserves both directions and the positive-integer domain. It does
not silently assert the theorem for negative integers, general multipliers, or
arbitrary 2-adic inputs.

Corollary 1.3 on p. 243 gives period 2^k and all binary length-k values. Its
printed proof counts distinct values on [1,2^k]. Thus the extract's consequence
that each binary word occurs once on that interval, with 2^k representing the
zero residue, is faithful to the source. This is not an extra claim of a
different representative convention.

Corollary 1.4 and equation (3), p. 243, give 2^{-k} for the natural-density
limit of any fixed prescription of bits at k distinct indices in N. The
extract correctly retains distinctness, nonnegative indices, the bits, and the
fixed finite quantification. Although the source also calls the X_i independent
random variables, the extraction explicitly confines its displayed content to
the finite-prescription density clause. It does not claim that an infinite
symbolic event automatically has the corresponding natural density on the
positive integers.

The Theorem 1.2 proof begins on p. 242 and continues on p. 243. Its affine
remainder machinery is Theorem 1.1, equations (1)-(2), on p. 242. Both coding
corollary proofs follow on p. 243. These location descriptions are accurate;
this finding is not verification of the proofs.

#### Coefficient stopping and the survival tail

Theorem 1.1 on p. 242 defines S_k as X_0 + ... + X_{k-1} and
lambda_k(n) = 2^{-k}3^{S_k(n)}. Definition 1.5 on p. 243 defines tau by the
first positive k with lambda_k(n) < 1, or infinity. Definition 1.10 on p. 244
defines the finite mass using the proportion of [1,2^k] for which tau(n) = k.
The extraction preserves all three formulas and the finite sampling interval.
Its prose about cumulative probabilities matches the definition by sums.

Theorem 1.11 and equation (5), p. 244, assert for each positive integer k that

\[
F(k)=\lim_{m\to\infty}\frac{\#\{n\in N:n\le m,\ \chi(n)\ge k\}}m
     =\mathbb P[\tau\ge k].
\]

The extract keeps the **survival** inequality >=, rather than a cumulative <=
inequality or a shifted > inequality. Including zero in the density count is
consistent with the source's N; it does not alter the limiting proportion.

Equation (6), p. 245, prints the tail as

\[
2^{-k}\#\{n\in[1,2^k]\cap\mathbb Z:
\lambda_i(n)>1\text{ for }1\le i\le k-1\}.
\]

The strict signs, denominator, interval, and last index k-1 were checked again
in an enlarged independently rendered crop. They match the extraction. The
extract's empty-condition observation at k = 1 is the correct reading of this
printed index range. It has not accidentally imposed a condition at i = 0 or
at i = k. Equation (6) is additional located content on the result page; the
source card's shorter list of checked clauses should not be read as claiming
that the surrounding proof was audited.

Theorem 1.17, p. 246, states that F(k) converges monotonically to zero. The
extracted sentence is faithful; it does not strengthen monotonicity to strict
monotonicity or introduce a numerical decay rate or uniform stopping bound.

#### Consequences and proof-location descriptions

The density-one consequence on the stopping-time result page is justified by
the stated source conclusions without exchanging two limits. If B is the set
with chi(n) = infinity, then B is contained in {chi >= k} for every fixed k.
Consequently its upper natural density is at most F(k) for every k. Since
F(k) tends to zero, B has density zero and its positive-integer complement has
density one. This also explains why the exceptions at 0 and 1 are harmless for
the density statement but would defeat an unqualified pointwise finiteness
claim. The extraction retains that distinction and the order of limits.

Theorem 1.11's printed proof spans pp. 244-245 and invokes the eventual
agreement on a fixed coset stated as Theorem 1.9 on p. 244, together with
periodicity. The extract's description retains the fixed-coset and eventual
qualification. It does not replace this by tau(n) = chi(n) for all n. The
later source makes the broader equality for n >= 2 **Conjecture 2.9**, p. 251;
that is a further direct check on the extraction's restraint.

Theorem 1.17's proof spans pp. 246-247. Definitions 1.12-1.13 and Theorem 1.14
appear on p. 245; the theorem's proof and Corollaries 1.15-1.16 are on p. 246.
Equations (12)-(14) occur across pp. 246-247 and use a binomial comparison and
the central limit theorem. The extract's proof pointers match these locations.
No correctness verdict is given on those proof ingredients, their formulas, or
the article's numerical tables.

#### Bounded negative source claims and the run-start application

All printed article pages 241-252 were independently searched visually for the
specific identification of the all-ones parity word with -1 modulo 2^k, and
for an explicit run-start statement v_2(z+1) = k. Neither was located.
This supports the subjects' bounded **not located in these pages** report; it
is not a claim about all Terras writings or all possible source formulations.

The potentially confusable passages were checked. The proof of Theorem 2.1,
p. 248, selects a word with an initial group of ones and subsequent zeros to
establish a stopping-time value, but does not explicitly identify the all-ones
class as -1 modulo 2^k. The greedy sequence and extremizing encoding on
pp. 249-250 serve different stopping-time arguments. The loop discussion on
p. 252 does not supply the requested run-start specialization either.

The general coding bijection identifies a unique class for each finite word;
that statement alone does not print the name of the class for the all-ones
word. Moreover, an all-ones prefix of length k specifies at least k odd letters;
an exact run length also needs its endpoint condition. The extraction does not
collapse these distinctions. Its explicit statements that no specialization is
proved there and that the L135 rider remains undischarged are appropriate.

The inspected source defines and studies the (3,+1) shortcut map on N. It does
not state L64's two-sign state-count claim. Nor do the extracted source
statements warrant L205's other multipliers, minus-sign map, or infinite-time
never-descend questions. Those negative support boundaries agree with the
source scope, without asserting that no separate mathematics could establish
the consumer results.

### Consumer-support comparison

All ten manifest-listed consumer indices were read. Their proof and evidence
links were not followed. The following findings concern presentation only.

| Supplied consumer context | Comparison with the reviewed application presentation |
| --- | --- |
| L135 run-start source lead | The lead distinguishes a located printed specialization from a separate in-corpus specialization. The extracts supply the coding statement and the bounded search result, and explicitly leave the rider and in-corpus work separate. The lead's assertions about L30, L199, and L135 were not verified. |
| L205 Terras instrument | Its conventions say the word calculus is re-derived locally; its scope calls Terras attribution only, with nothing consumed from the paper. The extracts and source-card closing qualification accurately describe that declared role. No L205 certificate, constant, or standing claim is certified here. |
| L205 infinite-never-descend door | Its question concerns q in {5,9} and is explicitly open. The stopping-time extract does not portray the q = 3 Terras statement as settling that question or transferring an infinite-horizon density bound to those maps. |
| L64 zero-state carry defect | Its conventions identify the source as a map-convention reference and attribution only. The extract pins the plus-map convention and explicitly excludes the two-sign state theorem from the paper's asserted results. |
| Formalization-pipeline lead | The frozen lead describes its external facts as navigation and self-report, with nothing imported. The extraction maintains that boundary. Current external formalization status was not checked. |
| L32 class-A statistics | Its index labels the classical results comparison only and describes its own axiomatic argument as self-contained. The reviewed source presentation does not import the class-A rate or dip exponent as Terras's extracted theorem. The inherited comparison's mathematical strength was not audited. |
| L71 counting-grade no-go | Its index concerns axiomatized systems and cites L32 and L49, while expressly fencing off the genuine map. This review does not validate the inherited source-card no-go description or attribute the no-go theorem to Terras. |
| L93 entry-sequence realizer and L37 transition structure | Their stated scopes include valuation words, general parameters, and additional integer or 2-adic conclusions. The extracted Theorem 1.2 remains in its positive-integer shortcut scope. The inherited assertion that these results restate source machinery is outside independent truth verification and is not certified by this review. |
| L22 sigma-chi agreement | The source-card inherited link is context, not an imported agreement theorem. There is a notation change: Terras's below-start chi corresponds to L22's sigma, and Terras's coefficient tau corresponds to L22's chi. The source extracts correctly retain Terras's own symbols. No bounded or unbounded L22 agreement result is verified here. |

The source-card closing sentence that these reads do not change consumer
standing is consistent with the extraction's stated depth. This review itself
likewise changes no consumer's standing.

### Attempted challenges and findings

The strongest scope challenge was to look for a silent transition from finite
parity coding and fixed-k density limits to a pointwise or infinite-horizon
conclusion. The finite-prescription qualification, the survival-tail convention,
the density-one argument above, and the explicit consumer fences withstand
that challenge. No pointwise convergence or general-family theorem is imported.

Other targeted challenges were:

- **Wrong normalization or domain:** compare the map and input set on p. 241,
  the positive n,m theorem on p. 242, and the zero-based parity indexing.
  No mismatch found.
- **Off-by-one survival counting:** compare Definition 1.10, equation (5),
  equation (6), its strict signs, and the k = 1 empty-prefix case.
  No mismatch found.
- **Surjectivity or representative overstatement:** compare the extract's
  once-per-word consequence with the explicit [1,2^k] count in Corollary 1.3's
  proof. No mismatch found.
- **Probability stronger than finite natural density:** check that equation
  (3) is stated for fixed, distinct indices and is not used as an infinite-word
  measure-transfer theorem. No stronger assertion found.
- **Equality of the two stopping notions smuggled into the tail theorem:**
  compare Theorem 1.9's qualifications and the later Conjecture 2.9.
  The extract preserves the distinction.
- **A missed printed run-start specialization:** inspect all article pages,
  including the word construction on p. 248 and later extremal-word discussion.
  No explicit requested specialization located.
- **Proof status inflated by proof pointers:** compare the status wording and
  the exact page locations. The texts consistently say author-checked statements
  with unaudited proofs; the page pointers do not assert a proof verdict.
- **Unsupported application credit:** compare every supplied consumer index
  with the new application and closing qualification text. Attribution,
  comparison, and prospective uses remain fenced; inherited corpus truth
  claims remain outside the verdict.

These are source-fidelity attacks, not the complete whole-claim checklist for
tier 1. No mathematical experiment or proof-execution result is used as warrant.

### Required corrections and retained limits

**Required corrections: none within the commissioned scope.**

The retained verdict is that the listed statements and presentation are
faithful to the supplied primary text under the explicit limits above. It does
not authenticate the author's past reading actions, verify the source proofs,
certify an external formal artifact, discharge the L135 rider, establish any
consumer's mathematics, or independently validate the inherited **Corpus
context** assertions. A changed claim-bearing extract would be a new subject
and would not inherit this report's coverage merely by keeping its filename.
