---
name: tao_2019_almost_all_orbits/character_sum_scope
desc: |
  Scope of Tao's primitive-frequency character bound and fine-scale mixing,
  separated from the corpus's class variables and unresolved imports.
tags: []
sources:
  - https://arxiv.org/abs/1909.03562v7
created: 2026-09-11T00:00:00Z
updated: 2026-10-05T06:03:24Z
---

# tao_2019_almost_all_orbits/character_sum_scope

***

This map concerns the held arXiv:1909.03562v7 of Terence Tao's *Almost all
orbits of the Collatz map attain almost bounded values*, dated 16 July 2026.
The [source card](_index.md) records its bytes and the selected twelve
statement-and-definition pages, printed/file pages 1–6 and 9–14. The
publisher edition has not been compared. This is a map of source statements
and recorded consumer use, not a proof of a Collatz application.

## What the source supplies

| Canonical source result | Scope supplied | Boundary retained |
| --- | --- | --- |
| [Proposition 1.17](proposition_1_17.md), page 12 | Superpolynomial characteristic-function decay at frequencies not divisible by 3, uniform in depth and frequency for each fixed decay exponent. | The variable is the source's Syracuse random residue; the proposition has no digit-block hypothesis. |
| [Proposition 1.14](proposition_1_14.md), page 11 | Fine-scale oscillation bound, with the same source random variable and explicit coset averaging. | The scale range is 1 <= m <= n; this is not closeness to uniform on the whole group. |
| [Remark 1.18](remark_1_18.md), page 12 | The source's converse inequality and assertion that the two propositions are equivalent. | The n = 1 expression uses scale zero; Proposition 1.14 itself starts at scale one. The equivalence proof is unverified here. |
| [Lemma 1.12](lemma_1_12.md), page 10 | Exact recursion for the finite probability masses, including the depth-zero law. | The recursion is not by itself a decay estimate; no numerical law was recomputed. |

The [headline Theorem 1.3](theorem_1_3.md), page 3, concerns positive integer
orbits in logarithmic density. The source's proof pointers connect these
analytic statements to that headline, but those proofs are outside this
statement reading. The universal abstract class of a corpus interface does
not appear in the extracted source conclusion.

## Source notation and consumer notation

The source-object definitions on [Proposition 1.17's page](proposition_1_17.md#source-objects-and-conventions)
pin the chronological offset formula, iid positive geometric inputs and
reduction in the dyadic ring modulo powers of 3. They are the definitions
against which an import must identify its variable. Matching the word
“Syracuse” alone does not identify two probability laws.

The source writes its characteristic function with a negative exponential
sign. The positive-sign e_q notation used by the consumers is explicitly
translated on the canonical proposition page. That notation translation does
not establish the separate identification with F_m^1(G) or an extension to
F_m^beta(G).

For oscillation, Tao's d_TV is the full sum of absolute differences of
probability masses, with no factor one-half. The independent uniform
increment in the source interpretation lives in the subgroup
3^m Z / 3^n Z. A consumer must name its normalization and the comparison
law when using that interpretation.

## Recorded consumers and outstanding use

| Consumer | Existing role | What this source extraction supports |
| --- | --- | --- |
| [[../math/theory/g2_divergence/b2/L433_tao_grade_axioms/_index|L433, Ax4/Ax5]] | Abstract phase and joint-counting interface, with its own derived offset functionals. | Source definitions for comparison; no assertion that Tao states these abstract axioms or proves their full class consequences. |
| [[../math/theory/g2_divergence/b2/L434_tao_consumption_map/_index|L434, T4 inventory]] | Survey-grade object inventory with an abstract [IMPORT-CS] input and an open [GAP-FP] implication. | Canonical source statements to cite when instantiating the import; no closure of either class-level obligation by this library page. |
| [[../math/research/g2_divergence/b2/tao_consumption_map_l434/doors/character_sum_import/_index|character_sum_import]] | Requests exact frequency range, rate and uniformity, together with a beta-transfer rider. | Proposition 1.17 supplies the source quantifiers. Its hypotheses contain no digit-block condition; class adoption still needs an explicit object match and use of the retained consumer argument. |
| [[../math/research/g2_divergence/b2/tao_consumption_map_l434/leads/headline_decay_pin/_index|headline_decay_pin]] | Names Propositions 1.17/1.14, Remark 1.18 and Lemma 1.12 as literature context and proposes a unit-scaling transfer. | The canonical pages pin those source statements; the proposed class transfer is not independently checked here. |
| [[../math/theory/g2_divergence/b2/L437_tao_grade_boundary/_index|L437, (alpha-3) Step 3]] | Consumes the headline theorem through its own convention and model transfers. | Theorem 1.3's actual Col convention, domains and strict inequality; no audit of those consumer transfers. |
| [[../math/theory/wall/wallb/d4_d5/L302_tao_mechanism/_index|L302, source fence]] | Classifies a reconstruction, with stale verification and a separate source-fidelity fence. | Reference context only; neither the fence nor stale standing is retired. |

L434's [T4 discussion](../../math/theory/g2_divergence/b2/L434_tao_consumption_map/_proof.md)
records an exact beta-scaling identity for its own class functionals. That
argument keeps its existing warrant and scope. The library statement check
does not re-prove it, independently verify it, or use it to assert an
unconditional import for every unit beta. Inhomogeneous offset-word
functionals remain **unsupported by the extracted import**.

## Reading coverage

**Source statements: claims checked; proofs not verified**, at the exact
clause scope recorded on the canonical pages. Consumer descriptions above
come from the named statement and source-use passages; their proofs were not
audited. No consumer page, claim tier or independent report is changed by
this map. No new independent acceptance is asserted.

The absence of a digit-block hypothesis is checked in Proposition 1.17.
The selected pages do not establish that no such statement occurs anywhere
in the paper, or that no successor supplies another estimate. Those broader
literature claims remain outside coverage. Source proof pointers and the
consumer's first-passage/restart and inhomogeneous-offset obligations remain
separate from this source-statement check.
