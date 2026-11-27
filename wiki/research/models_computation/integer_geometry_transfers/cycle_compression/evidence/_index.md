---
name: research/models_computation/integer_geometry_transfers/cycle_compression/evidence
title: "Exact compression evidence"
desc: "Reconstruct complete calibration cycles and the 1819-step witness; check decoder tables, full conductors, bounded deletion tests, and native controls."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T10:17:11Z
---

# Exact compression evidence

[[research/models_computation/integer_geometry_transfers/cycle_compression/_index|..]]

[[research/models_computation/integer_geometry_transfers/cycle_compression/evidence/main.py|main.py]]: ...

***

This entry point supports the author-recorded results L5870–L5875 and
the finite assertions in the
[[research/models_computation/integer_geometry_transfers/cycle_compression/selection_failures|selection tests]].
It is not independent verification and supplies no general integer-cycle
selection theorem.

From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/integer_geometry_transfers/cycle_compression/evidence/main.py
~~~

The optional --quick performs the same finite check. Only Python
integer arithmetic, fractions.Fraction, and the repository's evidence
harness are used. Runtime is normally below two minutes. All required
words and their reconstruction recipes are retained in main.py and
util/exact.py; there are no generated inputs or cached success files.
Failure checks remain active under python -O.

| checked scope | mathematical owner and limit |
| --- | --- |
| All cyclic 2/3-block partitions and all 1/2-block replacements on eight complete calibrations; exact corrections, parities, positivity and least periods | The finite baseline and all four native controls; no arbitrary-period selector |
| All 48 modulo-21 defects, their exact terminal paths, minimal odd modulus, and every word through width 8 for the general defect bound | [[theory/models_computation/L5871_cyclic_boundary_terminal_decoder/_index|L5871's decoder table and bound]]; the arbitrary-width implication is proved in prose |
| Every one-segment cut and every matching negative-dictionary occurrence and power on the eight calibrations; primitive-block terminal tail bound | [[theory/models_computation/L5870_negative_fixed_block_deletion/_index|L5870's exact identities and finite decoder cases]] |
| 557 single-odd cells through length 90, 84036 odd-run triples through 150, 67363 negative-prefix/power cases through 90, and all 30 exceptional suffixes | Bounded rejection only; full sources in the exceptional cases have denominator 13, suffix targets denominator 5 |
| 153425 shorter pairs among 558 count cells through 90 and the exact comparison \(2^{442}<3^{279}\) | [[theory/models_computation/L5875_shared_cycle_conductor_bound/_index|L5875's universal proof is supplemented by finite checks]] |
| Rotation identities for every positive one-containing template through length 7 and every pair of rotations; balanced-cofactor counterexample | [[theory/models_computation/L5874_rotation_concatenation_compression/_index|L5874's conditional transfer]], not language coverage |
| Every cut of the two retained excision residual words | Failure of all available excision moduli on those rational words |
| All odd subsets on the calibrations, two longer rational words and 11010; 9339 primitive source necklaces and 191802 shared-denominator eligible subsets through length 18 | The short census omits coprime-conductor integral fibers by design; it is not a full cycle search |
| Complete 1819-letter rational orbit, exact numerator and conductor residues and gcds, all 67 atomic batch residues, and parity-cylinder interval certificate | [[theory/models_computation/L5872_balanced_deletion_prime_obstruction/_index|L5872's explicit rational obstruction]]; the universal subset implication is the product-bound proof |
| All 196 small block swaps and every embedded such swap on the native calibrations; 234 proper contraction count pairs; the literal 165-to-167 path and the two quinary first dips | [[theory/models_computation/L5873_integral_local_swap_rigidity/_index|L5873's small-swap barrier]] and exact covering-repair counterexamples |

Every native control retains its multiplier and offset: \(3x-1\) through
5 and 17, and \(5x+1\) through 13 and 17. Clearing denominators is never
used to turn a rational calibration into an integer source.
