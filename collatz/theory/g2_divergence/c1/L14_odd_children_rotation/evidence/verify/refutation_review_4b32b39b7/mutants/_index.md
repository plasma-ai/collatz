---
name: theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review_4b32b39b7/mutants
desc: |
  L14's twelve planted controls: copies of the frozen evidence main.py at
  4b32b39b7, each with one line changed, with the reviewer's quick-mode
  transcript -- child formula shifted, exponent parity swapped, cycle
  multiplier 10 and 2, J(D) one level off each way, O-test residue 2,
  valuation identity off by one, rotation constant 3, equidistribution
  window doubled, conjugation sign flipped, even v accepted by brute
  force; ten caught (exit 1), two uncaught (exit 0) for reasons the report
  proves.
tags: []
sources: []
created: 2026-09-18T21:05:00Z
updated: 2026-09-18T22:10:39Z
---

# theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review_4b32b39b7/mutants

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review_4b32b39b7/_index|..]]

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review_4b32b39b7/mutants/m10_equi_window.out|m10_equi_window.out]]: ...

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review_4b32b39b7/mutants/m10_equi_window.py|m10_equi_window.py]]: ...

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review_4b32b39b7/mutants/m11_conj_sign.out|m11_conj_sign.out]]: ...

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review_4b32b39b7/mutants/m11_conj_sign.py|m11_conj_sign.py]]: ...

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review_4b32b39b7/mutants/m12_brute_even.out|m12_brute_even.out]]: ...

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review_4b32b39b7/mutants/m12_brute_even.py|m12_brute_even.py]]: ...

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review_4b32b39b7/mutants/m1_child_shift.out|m1_child_shift.out]]: ...

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review_4b32b39b7/mutants/m1_child_shift.py|m1_child_shift.py]]: ...

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review_4b32b39b7/mutants/m2_eps_swap.out|m2_eps_swap.out]]: ...

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review_4b32b39b7/mutants/m2_eps_swap.py|m2_eps_swap.py]]: ...

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review_4b32b39b7/mutants/m3_rotation_10.out|m3_rotation_10.out]]: ...

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review_4b32b39b7/mutants/m3_rotation_10.py|m3_rotation_10.py]]: ...

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review_4b32b39b7/mutants/m4_rotation_2.out|m4_rotation_2.out]]: ...

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review_4b32b39b7/mutants/m4_rotation_2.py|m4_rotation_2.py]]: ...

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review_4b32b39b7/mutants/m5_J_minus_1.out|m5_J_minus_1.out]]: ...

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review_4b32b39b7/mutants/m5_J_minus_1.py|m5_J_minus_1.py]]: ...

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review_4b32b39b7/mutants/m6_J_plus_1.out|m6_J_plus_1.out]]: ...

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review_4b32b39b7/mutants/m6_J_plus_1.py|m6_J_plus_1.py]]: ...

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review_4b32b39b7/mutants/m7_otest_2.out|m7_otest_2.out]]: ...

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review_4b32b39b7/mutants/m7_otest_2.py|m7_otest_2.py]]: ...

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review_4b32b39b7/mutants/m8_val_off.out|m8_val_off.out]]: ...

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review_4b32b39b7/mutants/m8_val_off.py|m8_val_off.py]]: ...

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review_4b32b39b7/mutants/m9_rot_check_3.out|m9_rot_check_3.out]]: ...

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review_4b32b39b7/mutants/m9_rot_check_3.py|m9_rot_check_3.py]]: ...

***

The twelve planted controls of the report's attack 8, filed as the mutated
copies the reviewer ran: each `<name>.py` is the frozen author evidence
`main.py` at `4b32b39b7` with one line changed, and `<name>.out` is the
reviewer's quick-mode transcript of it. From the repository root, with `E`
the evidence folder and `W` the record folder:

```sh
E=collatz/theory/g2_divergence/c1/L14_odd_children_rotation/evidence
W=$E/verify/refutation_review_4b32b39b7
diff $E/main.py $W/mutants/<name>.py
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 $W/mutants/<name>.py --quick
```

`main.py` and every copy import `tools` from the repository root, which
`PYTHONPATH` supplies; the repository's `.venv` has what `tools` needs.

| Control | Edit (line of `main.py`) | Quick mode |
|---|---|---|
| `m1_child_shift` | 54: `children` returns `(2^(e+2t+2) u - b)/3`, dropping v_0 | FAIL (3 of 15: the child formula, the u = 1 self-loop, the cousin child formula), exit 1 |
| `m2_eps_swap` | 47: `eps` returns 2 where it returned 1 and 1 where 2 | FAIL (5 of 15: both child formulas, both rotations, the self-loop), exit 1 |
| `m3_rotation_10` | 96: the cycle leg iterates `10x + b` in place of `4x + b` | uncaught, exit 0: x -> 10x + 1 is also a single 3^h-cycle (10 == 1 mod 3 with unit constant), so the checker is right to pass it |
| `m4_rotation_2` | 96: the cycle leg iterates `2x + b` | FAIL (2 of 15: both cycle legs), exit 1 |
| `m5_J_minus_1` | 151: `j_exponent` returns `(D-1)//2`, one level too coarse | FAIL (the sufficiency leg), then `TypeError` on the fractional witness modulus at D = 1, exit 1, no FAILURES line (Finding 4) |
| `m6_J_plus_1` | 151: `j_exponent` returns `2 + (D-1)//2`, one level too fine | FAIL (1 of 15: the witness leg), exit 1 |
| `m7_otest_2` | 142: `tree_shape` admits an O-edge at `x % 6 == 2` | FAIL (1 of 15: the sufficiency leg), exit 1 |
| `m8_val_off` | 104: the identity tested as `vp(4^N - 1, 3) == vp(N, 3)` | FAIL (1 of 15: the valuation identity), exit 1 |
| `m9_rot_check_3` | 80: the rotation check expects `3 v_t + b` | FAIL (2 of 15: both rotation legs), exit 1 |
| `m10_equi_window` | 125: the equidistribution window is `2 * 3^h` | FAIL (1 of 15: the equidistribution leg), exit 1 |
| `m11_conj_sign` | 192: the conjugation's left side is `4(-z) + 1` | FAIL (1 of 15: the conjugation leg), exit 1 |
| `m12_brute_even` | 64: `brute_children` accepts even v | uncaught, exit 0: no admissible k yields an even v, the proof's oddness claim confirmed from the other side |

Every catch is by a leg that reads the computation. The ten caught
controls make twelve of the fifteen check lines fail: both child formulas
(`m1`, `m2`), both rotations (`m2`, `m9`), both cycle legs (`m4`), the
valuation identity (`m8`), equidistribution (`m10`), sufficiency (`m5`,
`m7`), the witness leg (`m6`), the self-loop (`m1`) and the conjugation
(`m11`); no control targets the two barrenness lines or the order-of-4
line. At this filing all twelve ran by the line above from
the repository root under Python 3.13: exit codes as tabled and transcripts
byte-identical to the filed ones, except that `m5_J_minus_1.out`'s three
traceback lines name the script by the path it ran from, written in the
filed transcript as `<record folder>/mutants/m5_J_minus_1.py`. Each copy
was diffed against `git show 4b32b39b7:<path>` of `main.py` and differs in
the one line tabled.
