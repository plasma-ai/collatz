---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/evidence
title: "Exact source-rounding evidence"
desc: "Reconstructible words, finite reductions, full native controls and complete proper-arc seed-cost comparisons."
tags: []
sources: []
created: 2026-10-29T04:57:34Z
updated: 2026-10-29T05:03:26Z
---

# Exact source-rounding evidence

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/_index|..]]

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/evidence/main.py

The default executes all eleven groups. It uses integer and Fraction
arithmetic, standard-library helpers and the repository Checker. No private
path, cached success output, network resource or external executable is
required. Runtime is expected to be under a minute on a development machine.
All mathematical failures raise explicitly and remain active under python -O.

The finite short-arc reduction checks starts1,...,149, exponents18,...,4095,
and the exact infinite-tail bases. It does not verify the effective separation
estimate assumed in L9611. The arc panel discovers native sources from odd
starts at most2000 and offsets at most151, rejecting trajectories after4000
steps or above10^15 and retaining displayed periods at most60. It is an
exploratory bounded panel, not a classification of all native cycles. The
rational arc panel covers the explicitly enumerated odd-ending binary words
of length at most13, including their cyclic arcs.

The half-block and midpoint programs enumerate their declared finite choices.
The correlation program covers all odd gap shapes of signature(27,17) and
checks the exact modular witness. Three/four-way mean tests have precisely
those arities. The linear program checks all32 assignments at the selected
midpoint cell, including legal ordering, full modulus and every height row.
The splice program constructs its target from the source, then prices all95
matching odd-start proper-arc certificates of its primitive display.

The weighted parameter constructor generates the complete cell partition but
stops at its first accepted output. Its successful examples are constructions,
not exhaustive output catalogs. On a no-output control every cell is checked.
The fixture group binds the retained concrete claims to their exact source,
selected word, maxima, divisors, seed and costs. Complete target phase lists
are recomputed from the retained words; saved printouts are not inputs.

These are author checks. They neither confer independent standing nor prove
the ordinary unit-source selector.
