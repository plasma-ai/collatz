---
name: rhin_1987_pade_effective_measures
title: "Rhin (1987): Approximants de Padé et mesures effectives d'irrationalité"
desc: |
  Rhin (1987): effective irrationality measures for logarithms of rationals
  from integrals generalizing the Pade approximants of log(1 - z), and the
  two-log Proposition (p. 160) |u0 + u1 log 2 + u2 log 3| >= H^-13.3 that
  Simons-de Weger's Lemma 12 consumes.
tags: []
sources: []
license: reserved
created: 2026-07-23T19:53:05Z
updated: 2026-11-25T08:37:39Z
---

# Rhin (1987): Approximants de Padé et mesures effectives d'irrationalité

[[_index|..]]

[[rhin_1987_pade_effective_measures/proposition|proposition]]: Rhin's unnumbered Proposition on p. 160: the natural-logarithm linear form
in 1, log 2, and log 3 is at least H^-13.3 for H >= 2. The checked statement
is consumed as published; its 7.616 asymptotic companion has an effectively
calculable but unspecified threshold.

***

## Source

The copy's URL was not recorded. The copy read was
`rhin_1987_pade_effective_measures.pdf`
(490,221 bytes). No notice is printed; the publisher's chapter page shows "©
1987 Springer Science+Business Media New York" and names no license
(https://doi.org/10.1007/978-1-4757-4267-1_11, read 2026-10-02).

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

Georges Rhin, *Approximants de Padé et mesures effectives
d'irrationalité*, in Séminaire de Théorie des Nombres, Paris 1985-86
(C. Goldstein, ed.), Progr. Math. 71, Birkhäuser, Boston, 1987,
155-164. The copy read is a scan of the printed chapter, 10 PDF pages
carrying the printed pages 155-164 with an OCR text layer (the chapter
is not open access, doi 10.1007/978-1-4757-4267-1_11; no open copy
exists; no license notice is printed, and this card claims no
redistribution right). The primary
printed source of the Proposition (p. 160): for integers u0, u1, u2
with H = max(|u1|, |u2|) >= 2, inequality (7)
|u0 + u1 log 2 + u2 log 3| >= H^(-13.3) with no threshold, the
effectively calculable H0 attaching only to the asymptotic companion
(8) at exponent 7.616 -- confirmed by direct read of the pages,
settling exactly the seam
[[../wiki/theory/g1_tower/L328_rhin87_effective_measure/_index|L328's provenance
chain otherwise consumes only through restatements]].
[[../wiki/theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/_index|g0's
L411 declares its UK-2 import unverified against this French original
(22x slack) -- the read can be made from this card]];
[[../wiki/theory/g0_cycles/L116_sdw_ceiling_anatomy/_index|L116's two-log
exponent constant 13.3 is Rhin's measure, carried at printed strength]].
The carded secondary chain remains beside it:
[[wu_2000_linear_independence_thesis/_index|Wu's thesis]] (p. 82, Prop. III-1.1),
[[waldschmidt_2016_linear_independence_logs/_index|Waldschmidt's notes]] (ch. 12),
and [[simons_de_weger_2010_mcycles_bounds/_index|Simons–de Weger]] (Lemma 12).
[[mazur_2026_natural_density_log_time/proposition_3_2|Mazur's Proposition 3.2]]
consumes the same Proposition in the special case (u0, u1, u2) = (0, -p, q)
as an existential phase gap ||q log2 3|| >= c q^(-13.3), c in (0, 1]
(claims checked), and its Lean development reconstructs a weaker
large-height form rather than assuming the printed statement.

[[../wiki/theory/g0_cycles/L11669_conditional_single_loop_exclusion/_index|The conditional single-loop exclusion]]
uses (u0,u1,u2)=(0,R,-t), with R>=t>=2, giving
R log 2-t log 3>=R^(-13.3) when the linear form is positive.
It keeps this published input explicit and makes no claim to verify
the Padé construction or to exclude arbitrary ordered loop lists.

Read status: claims checked — the Proposition (p. 160) read directly against the
pages read by L328 (the provenance grade on its _index and its source ledger),
hypotheses clause by clause: integers u0, u1, u2 with H = max(|u1|, |u2|) >= 2,
inequality (7) |u0 + u1 log 2 + u2 log 3| >= H^(-13.3) with no threshold, the
effectively calculable H0 attaching only to the asymptotic companion (8) at
7.616 — exactly the seam L328's fresh-context pass attacked; L116 carries the
13.3 exponent as printed through SdW's Lemma 12; L411's UK-2 import of the
measure remains, by that page's own account, unverified against this original
(22x slack declared). Proof not verified — L328 consumes the Proposition as
published on a single Padé-approximant chain (the single-source rider L413's
two_log_second_measure lead prices), and no corpus page checks Rhin's
construction; the chapter itself prints no proof of (7), saying only (p. 160)
that it rests on the best simultaneous approximations of log 2 and log 3 for q
<= 7.32 * 10^12, and the Appendix (p. 162) names the integrals behind (8).

[[../wiki/theory/g0_cycles/L12549_all_context_integer_carries/_index|L12549 consumes the published Proposition]] for the height bound in all-context subset coding, with (u0,u1,u2)=(0,A,-K), K<A<2K. It explicitly retains the claims-checked, proof-not-verified qualification; the finite short-period calculation has no Rhin dependency.

Alick's unrefereed Lean development on cycles assumes, as its hypothesis
`RhinBound`, Simons–de Weger's Lemma 12 inequality on every nontrivial cycle,
which that paper derives from this Proposition and its Lemma 8;
[[../wiki/problems/collatz/no_nontrivial_cycles/claims/2026_09_28_alick|its
claim page]] records it and reads the two statements without re-deriving the
step. Marshall's extension and the Palomar-registered development for
Hercher's bound replace this input by weaker linear-form bounds that, by their
authors' account, are proved in Lean; neither was built here, and
[[hercher_2023_no_mcycles_91/_index|Hercher's card]] and
[[../wiki/problems/collatz/no_nontrivial_cycles/claims/2026_10_24_marshall|the
Marshall claim page]] describe them.
