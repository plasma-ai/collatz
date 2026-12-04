---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/evidence
title: "Exact evidence for source quotient selection"
desc: "Reconstruct full-ring certificates, declared complete finite families, source-generated native cycles, canonical costs and all-period height obstructions."
tags: []
sources: []
created: 2026-10-29T11:15:00Z
updated: 2026-10-29T11:17:50Z
---

# Exact evidence for source quotient selection

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/_index|..]]

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/evidence/main.py

The same entry point supports optimized Python; every failure uses an explicit
check rather than a removable assertion. It uses integer and rational
arithmetic, with one FLINT thread. Dependencies are the repository's installed
python-flint, sympy and Checker. It writes no output files and reads no private
paths, cached success records or network resources. The default check is
complete for its declared inputs, with no reduced mode.

The inputs are literal words and integer witnesses in main.py and util/.
The eight groups cover:

1. Every one of 16956 words in the seven formal cofactor test signatures,
   followed by all 81752 necklaces of type (24,14) for the isolated carrier.
2. The full torsion evaluation, universal factor, cyclotomic carrier,
   original all-r insertion controls and complete offset-235 admissible range.
3. Complete sign-twist panels at (13,8) and (15,8), and the exact false
   transfer at the original evaluation prime.
4. The isolated-source descent, its complete same-signature norm comparison,
   full proper arc, every native phase and ordinary canonical prefix cost.
5. The complete declared native carrier controls, noncyclotomic and
   cyclotomic native descents, and exact untwisted S-unit and formal
   descendant examples with every rational phase maximum.
6. All 99 necklaces against each of three source-dependent Hensel systems,
   compared with the full integral HNF criterion, plus actual phase quotient
   coefficients, terminal singularity and the generated target's certificate.
7. Every seed from the declared source projections, the first accepted target
   in source phase order, all native parities and heights, full signed splice
   arithmetic, symbolic canonical seed costs and the ordinary unit-prefix
   height counterexample.
8. Every vertex of seven declared finite-height native graphs, including the
   complete all-period obstruction at offset 233 below height 6418 and all
   four original negative/coefficient-5 controls.

Complete cycle words and source inputs are retained in the arguments and code.
The very large seed exponents are computed by exact 3-adic logarithm lifting;
the powers themselves are never materialized. All maximizing prefix forms
are recomputed from their words. No digest or stored success output is used
as mathematical evidence.

This is author evidence for L9622-L9631 and the explicitly finite statements
in the research owner. The general proofs remain in their claim arguments.
These checks do not prove universal success from an ordinary nonterminal
unit source and confer no independent verification tier.
