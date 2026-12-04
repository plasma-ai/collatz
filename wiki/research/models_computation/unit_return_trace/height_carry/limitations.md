---
name: research/models_computation/unit_return_trace/height_carry/limitations
title: "Precise failures and remaining inputs"
desc: "Counterexamples to anchored ranges, mixed products, trace substitution, and separate arithmetic tests."
created: "2026-10-28T05:30:00Z"
updated: 2026-10-28T05:34:54Z
---

# Precise failures and remaining inputs

***

These failures invalidate the specified implications, not every height,
trace or arithmetic method.

| Attempted step | Exact standing | Input needed to reopen it |
| --- | --- | --- |
| Substitute one anchored range for full cyclic range | False on (2,1,2), profile (29/5,23/5,37/5): anchored s-1, cyclic 2(2-s), log_2(37/23)>s-1 | Full cyclic maximum or a direct local-factor range bound |
| Iterate prefix endpoint sum times free-start maximum | False: N(9,1)=10>U(1,1)M(8,1)=8 | Unique-minimum splitting and whole-word starts, supplied by L8156 |
| Count an arbitrarily long factor by one cyclic range | False already on terminal (2) | Check l<=r or use the actual-height identity |
| Call phase count r the unit trace | False: threshold ten has r=9, trace 797; the seven-phase minus-sign control has trace 139 | An independently defined operator and trace |
| Derive general k of order r/log(r) from the stated edit bound | Unproved: range loss 2k dominates agreement of order r/k | Disjointness or a stronger range/word cover |
| Every high rational balance profile has a violating pair | False by the first L8159 word, with factor-three margins on every pair | Correlated original-unit arithmetic |
| Add prime 929 to repair the pair suite | False by the second L8159 word, gcd(C,D)=929<D | A uniform empty-fiber estimate with additional structure |
| Close negative exits under addition and radices while keeping zero | False: -frac(x) goes to floor(x), then zero; integral x uses -1 | A different relative object or signed correspondence |
| Finite upper-cube completion keeps the phase trace | False: it is acyclic and addition is nilpotent | A separately justified signed height contribution |
| Incoming unsigned flux replaces the trace | False at 19/5: flux five, phase trace zero | Phase-correlated signed weights and a new bound |
| Centered-to-raw vertex identity extends to chains | False on terminal -1->0, detected by the raw component functional | A specified different return correspondence |
| Inverse translation preserves the original input | False: composite is identity, giving traces five and seven on rational controls | A return that does not undo input |

The composition tangent is kappa=log_2(s/(s-1))=1.438032659...,
not bounded above by 1.438. Use the exact expression or a certified upper
bound. A confined block maximum gives an upper rate, not a lower rate or
an equality for limiting entropy. The approximate width-1.95 crossover is
not a barrier theorem. L8146's proved width-two lower rate has only its
stated scalar-combination scope.

[[theory/models_computation/unit_return_trace/L8146_strip_word_certificate/_index|The width-two certificate supplies that specific lower-rate limitation]].
[[theory/models_computation/unit_return_trace/L8155_cyclic_height_ceiling/_index|The full-range ceiling avoids the anchored-cut ambiguity]].
[[theory/models_computation/unit_return_trace/L8156_minimum_split_count/_index|The exact count gives the valid product replacement]].
[[theory/models_computation/unit_return_trace/L8159_wide_pair_sieve_witnesses/_index|The wide witnesses preserve full local balance and proper denominator]].
[[theory/models_computation/unit_return_trace/L8160_unit_carry_height_complex/_index|The finite carry completion has an exact but zero ordinary trace]].
[[theory/models_computation/unit_return_trace/L8161_negative_exit_obstructions/_index|The boundary and return obstructions retain their stated hypotheses]].

The hardest open implication excludes the original-input zero class for
every word outside the proved restricted classes. Collecting all numerator
differences recovers the same gcd(D,C); taking the character sum gives
exactly the indicator of that original lattice condition. Neither supplies
the exclusion. No strictly weaker keystone has independent confirmation.
