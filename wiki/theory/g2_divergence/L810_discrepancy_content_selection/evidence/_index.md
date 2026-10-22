---
name: theory/g2_divergence/L810_discrepancy_content_selection/evidence
title: Exact discrepancy-selector evidence
desc: |
  Complete small polynomial controls, all four enlarged signed domains,
  exact affine-boundary arithmetic and a modular certificate for a
  whole-family obstruction, with each claimed reconstruction cost paid.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T12:37:18Z
---

# Exact discrepancy-selector evidence

[[theory/g2_divergence/L810_discrepancy_content_selection/_index|..]]

[[theory/g2_divergence/L810_discrepancy_content_selection/evidence/main.py|main.py]]: ...

***

This is author evidence by Plasma AI for [L810](../_index.md) and its
[four literal controls](../pulse_controls.md), not independent verification.
From the repository root run

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L810_discrepancy_content_selection/evidence/main.py
```

Input is `assets/windows.json`: the complete128-period list, N, R,
three initial-error cases and the thirteen positions of the late-error
case, with their claimed finite score and obstruction outputs. The driver
reconstructs all841123 coefficients a_0,...,a_(3R) for each case. It
writes no files and consumes no cached success output or external data.
Dependencies are standard Python, python-flint with one thread,
`tools.Checker` and `tools.evidence_parser`. Its additional runtime import
is the unchanged
`theory/g2_divergence/L809_principal_block_certificate/evidence/util/signed_score.py`
under this wiki. The [complete signed-scan proof](../../L809_principal_block_certificate/evidence/_index.md)
is part of the reading set for that import. No other mathematical helper
is imported at runtime.

Default mode checks all four large windows and all small controls.
`--quick` checks only the small controls and explicitly omits every
large-window qualification. All mathematical failures remain active
under optimized Python. The default takes less than a minute and uses
less than1GiB on the checked environment; these are resource observations,
not mathematical premises.

## Complete small algebra controls

The driver checks240 normalized constructions: every binary period of
length2 through5, both parities of N, and scalar contents1 and3. It
checks20 zero-boundary filtered constructions and20 prescribed-boundary
affine repairs, including error characters that vanish. Independent
FLINT polynomial division checks the whole small quotient and remainder
against both ordinary long division and the streaming division used for
the large affine input. Another56 delayed constructions cover every valid
single-error position in the three specified two-period windows.

Every small output is integral by its exact arithmetic, has the required
degree and height, satisfies EVERY original kernel equation, and has the
stated sum. The actual difference-complexity jump is recomputed by all
recurrence consistency systems. Both prime ranks and augmented ranks
are checked by dense exact elimination. Mutations test rejection of
incomplete discrepancy content, an omitted zero-boundary condition and
an incorrect affine boundary target. All508 binary words of lengths2
through8 compare the signed scanner with complete direct enumeration.

The [defect-position sketch](../../../../research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/discrepancy_content/defect_position.md)
uses an exact change in the last rows of the original matrix. Another84
small controls check every entry of that identity, and the driver checks
the arithmetic of its whole-family collision and complexity bounds.
The unchanged L803 base certificate is a stated author-tier0 premise of
that sketch, not a fresh replay attributed to this driver.

## Complete large input and cost checks

Trial division verifies every literal prime. The pair-product argument
certifies that the rational continuation has only one nonsign coefficient
in the whole enlarged domain. The driver checks every resulting source
letter, the original-zero-interval degree conditions, both first-unit
conditions and the exact cross-polynomial jump inequalities. The general
proof gives the triangular full rank; the reversed affine-recurrence
argument gives nontrapping even on the trapped-family controls.

For EACH enlarged word the signed scan covers both signs, every lag,
all starts and the full boundary at3R. The exact score numerator is23912
in all four cases. The longest agreement lengths are2016,1011,1008,2016.
The integer inequality243^250>2^1981 turns this into E_R<R/10. No score
on an earlier prefix is substituted for one of these full-domain checks.

The literal periods pay the full generator one-norm and truncated
reciprocal one-norm by product bounds. Every displayed small filter
boundary equation is checked directly against the specified source.
For the initial thirteen-change case, Horner division keeps thirteen
integer remainder registers and the EXACT quotient height. It computes
all correction coefficients, verifies every prescribed boundary
coordinate, and pays the complete filter and reconstruction bound.
The large output Q itself is specified by the proved integer formula;
its dense coefficient array is not materialized or claimed as checked.

For the late-error case, the driver reconstructs C, S and J modulo5,
divides the complete polynomials and verifies the nonzero remainder
coefficient at degree186916. The theory page proves that this single
exact coefficient rules out the ENTIRE affine ansatz over Q. It is an
obstruction certificate, not a sampled proof of a zero polynomial.
The delay inequality V^2=0 modulo X^R and the full height estimate
then certify the different integral repair with sum32768.

The universal constructor identities and the whole-family primitive
content argument are mathematical proofs on the owning pages. These
finite checks test their conventions and all literal inputs; they do not
replace the proofs or assert unbounded recurrence on a fixed source.
