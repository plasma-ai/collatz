---
name: research/models_computation/ct_finite_orbits/evidence/verify/fixed_16/materiality
title: Sixteen-generator review read-set materiality
desc: |
  Final procedural ruling finding the adjacent tooling text accidentally
  exposed during the sixteen-generator review immaterial after examination
  of the completed report and retained checker.
tags: []
sources: []
created: 2026-11-03T23:44:56Z
updated: 2026-11-03T23:54:04Z
---

# Sixteen-generator review read-set materiality

***

## Ruling

On 2026-11-03 the independent materiality grader finds the disclosed exposure
**immaterial** after applying the content test to the completed report and
retained checker. This exposure does not require a fresh review and no longer
blocks acceptance on materiality grounds. This ruling neither grades the
mathematical verdict nor asserts a verification tier.

## Subject and independence

The mathematical subject is
`wiki/research/models_computation/ct_finite_orbits/fixed_generators.md`, sections
"Target and conventions" through "Sixteen individual generators", frozen on
2026-11-03 at 23:38:57 UTC. Its opening standing and review prose was excluded.
The examined mathematical sections are preserved in
`wiki/research/models_computation/ct_finite_orbits/evidence/verify/fixed_16/assets/fixed_generators.md`.
The grader read the supplied frozen extraction solely to determine relevance,
without checking the proof. The commissioner reports that these mathematical
sections remain unchanged during review.

The materiality grader is distinct from the author and the reviewer, had no role
in constructing the subject or conducting its mathematical review, and worked
in a fresh, isolated context. The grader read `docs/verification.md` completely,
the disclosure and its exact returned text, the frozen subject, the relevant
parts of `docs/tools.md` to identify the exposed sections, and the completed
report and checker identified below. No author working notes, other research,
other reviews, or author code were read.

The reviewer's permitted reading comprised the frozen subject, verification and
evidence conventions, the evidence-helper contract in `docs/tools.md`, and the
entire primary paper *Small universal register machines*. According to the
reviewer's disclosure, no file referenced by the extra text was opened, and no
author code, prior review, or other research file was accessed. The reviewer
disclosed the exposure before a verdict and paused. The commissioner states
that no subject findings had reached the author. These procedural facts come
from the disclosed account and commissioning statement; this ruling is not an
independent transcript audit.

## Exact exposure and relevance

The exposure occurred on 2026-11-03; its exact event time was not reported. Two
range extractions of `docs/tools.md` returned the following material, examined
for this ruling on the same date. The ranges identify the returned scope; the
section names identify the source.

| Returned range | Source sections and scope |
| --- | --- |
| `docs/tools.md`, lines 23–55 | The opening package and environment setup paragraph; the permitted "Library surface" harness contract; and the beginning of "Ledger contract", through its description of readable claim names. |
| `docs/tools.md`, lines 417–456 | Under "Collatz-specific", the tail of "Library surface", including orbit and exact-log helper descriptions and the canonical evidence-driver example; the complete "Recipe: a certified continued-fraction ladder of log2 3"; "Ledger examples"; and the heading "Reference linter contract", with none of that contract's body. |

The extra package and ledger text supplies installation, test-running, arithmetic,
and generated-view conventions. It exposes no actual standing row, verdict, or
assessment of this subject. The ledger examples name L24 and L527 without
providing a mathematical result consumed by the subject.

The continued-fraction recipe is excluded approach material even though it
appears on a tooling page. It describes certified logarithm bounds and
convergents, supplies numerical example parameters, and names L531 and L337 as
worked instances. None of those numerical objects, claims, or techniques occurs
in the frozen reduction. The subject concerns register-machine simulation and
finite components of integer progression graphs. The recipe supplies no missing
premise, claimed answer, suggested attack on this construction, or favorable
assessment. General exact-arithmetic guidance does not add a subject-specific
direction beyond the permitted evidence conventions.

These distinctions justified continuation without replacing the reviewer. They
do not turn the accidental extra text into permitted source material. The final
content test separately addresses the completed work.

## Final content test and limits

The final examination completed on 2026-11-03 at 23:54:04 UTC covered the entire
`wiki/research/models_computation/ct_finite_orbits/evidence/verify/fixed_16/report.md`
and all 547 lines of its companion `check.py`, as read on that date. The grader
applied the content test in `docs/verification.md`, "Independence and the
assignment", without rerunning the checker or grading its mathematical
correctness.

No substantive content was found that could only have come from the excluded
material. The report discloses the exposure but does not use its logarithm or
continued-fraction method, numerical example parameters, unrelated claim
identifiers, or example ledger lookup. The checker contains symbolic
source-path analysis, integer and rational progression checks, and finite
component models; it contains no logarithm enclosure or continued-fraction
calculation. Its use of exact arithmetic and the permitted reporting helpers
does not identify dependence on the excluded recipe or setup prose.

The direction and strength of the attacks also pass the test. The strongest
attack concerns unwanted infinite components from arbitrary configurations;
the other attacks concern the source interface, branch compression, arithmetic
encoding, exceptional payloads, distinctness, and padding. These are surfaces
of the supplied subject, not directions supplied by the excluded text. The
report retains a counterexample-seeking charge, explicit failure controls, and
the commissioned external-premise qualification. Nothing in the exposure
supplies encouragement, a favorable verdict, or a reason to weaken that charge.
The required disclosure itself is not substantive dependence.

The report records the exposure and links this ruling; it states that only the
procedural continuation permission was received and that the ruling itself was
not read during the mathematical examination. This final clearance is based on
the disclosed exposure and the observable completed work, not an independent
audit of every private interaction. The filed verification index and owning
page's standing must retain the exposure and this final ruling. Further excluded
exposure requires a separate assessment. Mathematical correctness and the rest
of the report contract remain outside this ruling.
