---
name: theory/g2_divergence/L13549_common_total_modular_bridge/evidence/verify/refutation_review
desc: |
  Refutation-charge whole-claim review of L13549 as frozen on
  2026-12-03: the reviewer's report (verdict refutation-failed; six
  findings, none against the statement) with its three programs, and
  the separate grader's grade (pass; tier 1 asserted as of 2026-12-03
  for the implication from Vandehey's Theorem 5.1 to the statement;
  nine corrections word for word, none in the statement field and none
  required) with its two programs; both by fresh-context sessions named
  by role and model; the record L13549's tier 1 cites.
tags: []
sources: []
created: 2026-12-03T03:33:14Z
updated: 2026-12-03T04:29:09Z
---

# theory/g2_divergence/L13549_common_total_modular_bridge/evidence/verify/refutation_review

[[theory/g2_divergence/L13549_common_total_modular_bridge/evidence/verify/_index|..]]

[[theory/g2_divergence/L13549_common_total_modular_bridge/evidence/verify/refutation_review/conductor_cover_interval.py|conductor_cover_interval.py]]: ...

[[theory/g2_divergence/L13549_common_total_modular_bridge/evidence/verify/refutation_review/grade|grade]]: Grade of the refutation-charge review of L13549, by a separately
started fresh-context grader (Claude Opus 5.5): assignment and contract
checks, a re-derivation of the three weakest steps, reruns of the
frozen evidence and of the reviewer's three programs, the conductor
certificate recomputed in exact rational arithmetic, a check of the
construction at small parameters by a third route, rulings on six
findings, and nine corrections word for word, none of them in the
statement field and none required. It names three defects of the
assignment, one of them an exposure, and rules each immaterial or
carries it as a condition. Grade pass; accepted verdict
refutation-failed; tier 1 asserted as of 2026-12-03 for the implication
from Vandehey's Theorem 5.1 to the statement, on the six conditions it
lists.

[[theory/g2_divergence/L13549_common_total_modular_bridge/evidence/verify/refutation_review/grader_conductor_exact.py|grader_conductor_exact.py]]: ...

[[theory/g2_divergence/L13549_common_total_modular_bridge/evidence/verify/refutation_review/grader_small_bridge_dp.py|grader_small_bridge_dp.py]]: ...

[[theory/g2_divergence/L13549_common_total_modular_bridge/evidence/verify/refutation_review/premise_probe_small_moduli.py|premise_probe_small_moduli.py]]: ...

[[theory/g2_divergence/L13549_common_total_modular_bridge/evidence/verify/refutation_review/report|report]]: Refutation-charge whole-claim review of L13549 (the common-total
modular bridge), examined 2026-12-03 by a fresh-context reviewer
(Claude Opus 5.5), not the author. Attacks: the Fourier cancellation,
the use of the imported bound hypothesis by hypothesis against the
library's page, the conductor certificate recomputed in interval
arithmetic with the true coefficients, the passage from a congruence to
a legal integer path, and the construction run end to end at small
parameters by two routes. Findings: an unstated condition b >= 1 that
the stated parameters meet, a theorem worded without its condition on
the proof page, a reading of "reaches", and overstated evidence notes.
Verdict: refutation-failed.

[[theory/g2_divergence/L13549_common_total_modular_bridge/evidence/verify/refutation_review/small_parameter_bridge.py|small_parameter_bridge.py]]: ...

***

**Files.**

- `report.md`: the reviewer's report (fresh-context session, Claude Opus
  5.5), verdict **refutation-failed**, with findings F1 to F6.
- `conductor_cover_interval.py`, `small_parameter_bridge.py` and
  `premise_probe_small_moduli.py`: the reviewer's three programs, as in
  the report's fenced blocks.
- `grade.md`: the grade (separately started fresh-context session,
  Claude Opus 5.5), grade **pass**, accepted verdict
  **refutation-failed**, tier 1 asserted as of 2026-12-03 on its six
  conditions.
- `grader_conductor_exact.py` and `grader_small_bridge_dp.py`: the
  grader's own checks, by routes that neither the route's evidence nor
  the reviewer used.

**Subject.** L13549 as frozen on 2026-12-03 at 02:44:42Z:

- the `statement:` field and the Statement section of
  `wiki/theory/g2_divergence/L13549_common_total_modular_bridge/_index.md`;
- the proof,
  `wiki/research/g2_divergence/positive_density_constant/entropy_route/s09_common_total_routing.md`,
  without its sentences on its own standing;
- from
  `wiki/research/g2_divergence/positive_density_constant/entropy_route/_index.md`:
  its Section 1 up to the comparison with other constants, its section
  "How the argument runs" and its list of where each numbered item
  lives;
- `wiki/research/g2_divergence/positive_density_constant/entropy_route/evidence/`,
  whole.

One premise was given with it: the library's page
`library/vandehey_2016_differencing_methods_korobov_type_exponential_sums/theorem_5_1.md`,
whole. The reviewer read an extraction of exactly these. It is kept,
with the reviewer's assignment, the grader's assignment and the two
contract texts they were given, in the claim's folder
`evidence/assets/refutation_review/`. The premise text is kept there
under `subject/premises/` with `.txt` added to its name, so that its
links, which are written for the library, are not read as links of
this folder; its text is unchanged.

**What the record establishes.** The implication from Vandehey's
Theorem 5.1, as the library's page states it, to both clauses of the
statement survived the review: no counterexample, no invalid inference
on which the proof rests and no unstated premise that fails at the
stated parameters was found, by the reviewer or by the grader's own
re-derivation. The published theorem is applied hypothesis by
hypothesis as the library's page states it. The findings:

- F1: the step "every character of conductor 2 to `2N + b` has a zero
  factor" needs `b >= 1`, which the proof page does not say. The stated
  `b = 327500` meets it. At `b = 0` the step fails for odd conductors,
  and both sessions exhibit that.
- F2: Theorem 9.1 on the proof page is worded without its condition on
  the published theorem. The claim's statement carries the condition.
- F3: "reaches x in exactly `K + d` steps" is proved as
  `C^(K+d)(x_d) = x`. As a first arrival it also holds when x lies on
  no cycle and for x in {1, 2, 4}; for x on a hypothetical other cycle
  it is not proved. The route's conventions give the first reading.
- F4: the evidence notes say that the two computations of the conductor
  intervals "share no code". They share one helper module and evaluate
  the same closed-form bounds: two implementations of one route. Some
  elementary bounds that the text states are not coded.
- F5: the library's page does not name the base of the logarithm in
  the factor `(1 + log m)`. The proof's bound holds for every base from
  2 on; the grader checks base 2 as well as the natural logarithm.
- F6, a note on scope: the reviewer's check at small parameters tests
  the algebra and the logic that do not depend on the parameters, and
  says nothing about the decay at the stated ones.

The grader adds two observations. G1: two lines of the routing
certificate restate the formulas that define the interval ends, so
they cannot fail. G2: the route's index page states its Theorems 1.1
and 1.2 without the condition, though its account of the argument
names it; that is for the reviews of those two theorems.

Both sessions recomputed the conductor certificate by routes of their
own: the reviewer in interval arithmetic with the true coefficients of
the recursion and the true logarithmic factor, the grader in exact
rational arithmetic with series enclosures. On each of the thirteen
intervals the factor is below `2.6 * 10^-9`, against the
`e^-19 > 5.6 * 10^-9` that the proof needs, and the intervals cover
every conductor from 327503 to 4055466.

The grade gives nine corrections, word for word. None is in the
statement field and the grade depends on none. All nine are made, and
the claim page lists them under "Where the text differs from the
reviewed text": those for F1, F2 and the two parts of F4 that concern
the proof page, the one for F3 on the claim page's Statement section,
the three parts of F4 in the route's evidence files, and the one for
G1, which is in the routing certificate.

**What the tier is conditional on.** The grade states six conditions.

- T1: the `statement:` field stays as it was frozen.
- T2: the library's page matches the paper in everything the proof
  uses. Neither session saw the print. The library holds the theorem
  at read status claims checked.
- T3: this page and the claim page state the exposure described under
  "Independence" below, with its ruling.
- T4: the claim page has no paragraph of conventions or scope, beyond
  the extracted Statement section, that would change the statement,
  and it declares no dependency on a claim of the corpus. Both hold:
  the page's conventions are in its Statement section, and its
  `depends_on` is empty.
- T5: the other requirements of the tier law are met.
- T6: a correction that is made is made exactly as the grade gives it,
  and is disclosed on the claim page.

**What the tier does not cover.** Vandehey's theorem itself, whose
proof is not verified in the corpus, and the fidelity of the library's
page to the paper. A consumer of the claim must carry the hypothesis.
The first-arrival reading of F3 for a hypothetical cycle. Text of the
proof page beyond the statement: its tower inequality, the total
valuation of its Corollary 9.2, and Theorem 9.1 as worded without its
condition. The route's other results and the other clauses of its
evidence. And an observation of the grader that is no part of the
claim: for `q <= 327500` the law of the block words is exactly uniform
on units, so the two clauses would hold there without the published
theorem; that would be another statement, and it is not filed.

**Independence.** The reviewer and the grader each ran in a fresh
context and were given only their own assignment. The author of the
claim page, who is not the author of the proof, requested the review
and built the extraction and both assignments. While the reviewer was
working, its folder held its assignment, the contract text and the
subject only; the grader's files were added after the report was
returned. Two other reviews, of L13547 and L13548, ran at the same
time in other folders, each in its own context; the three reviewers
shared one checkout at the frozen text for running programs and were
each told to read only their own folder. Each session's environment
also supplied a general instruction file for agents, which carries no
mathematics and nothing about this claim; neither the report nor the
grade mentions it.

**One exposure, ruled immaterial.** The library's page was given to
the reviewer whole. Beside the theorem's statement and read status it
carries lines on the pages that use the theorem, and these say that
the route's quotation of the recursions agrees with the statement and
that the number of labels is at most a third of the period of 2. The
assignment told the reviewer that these lines are not evidence for
anything. The grade rules that they were excluded material that
reached the reviewer, and that the exposure is immaterial: the report
derives each match from the theorem's statement, term by term, the one
echo is a consequence of the order of 2 that the report proves, and
the direction of no attack came from those lines.

**Two further assignment defects the grade names,** each ruled
immaterial or carried as a condition.

- The grader could not see whether the claim page has a paragraph of
  conventions or scope outside the extraction. This is condition T4.
- The evidence program imports its check helper from the repository's
  tools, and the helper was not in the extraction. The certificates of
  the claim's clause do not use it, and both sessions checked that
  clause with code of their own.

**Filing edits.** The report and the grade are filed as written, with
these mechanical edits: each has a page header added before its text,
that is front matter, its own title line and a separator; and an empty
line is inserted before a list where the page format needs one, in 15
places of the report and 17 places of the grade. No word and no number
changes. Neither text contained a machine-local path. The programs are
copied from the fenced blocks of the report and of the grade.

The kept extraction is unchanged apart from the name of the premise
text. One page is added to its folder, `subject/_index.md`, which was
not part of the text the reviewer read.

**Rerun.** From the repository root, each program of this folder runs
as `uv run --no-sync python -I <its path>` and exits 0 when its checks
hold. None takes an argument. They need the repository environment;
`conductor_cover_interval.py` uses mpmath and
`premise_probe_small_moduli.py` uses numpy.
