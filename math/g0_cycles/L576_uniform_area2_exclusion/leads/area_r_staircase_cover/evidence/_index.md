---
name: g0_cycles/L576_uniform_area2_exclusion/leads/area_r_staircase_cover/evidence
desc: |
  Exact-integer checks for the area-r staircase cover lead. main.py runs the
  balanced-word fact, Cond_r at r = 2..5, the exhaustive r = 3 cover at j = 7,
  the r = 3 certificate/witness/collapse/unit-chain checks at j = 7 and 9, and
  the exhaustive r = 3 hit search at j = 4,5,6. r3_direct_j7.py is the
  definition-first exhaustive rho-divisibility scan of all 37,458,880
  three-defect configurations at j = 7 (no cover, no certificate).
  r4_wall_test.py is the falsification attempt at r = 4,5.
tags: []
sources: []
created: 2026-07-29T21:50:00Z
updated: 2026-07-29T22:33:42Z
---

# g0_cycles/L576_uniform_area2_exclusion/leads/area_r_staircase_cover/evidence

[[g0_cycles/L576_uniform_area2_exclusion/leads/area_r_staircase_cover/_index|..]]

[[g0_cycles/L576_uniform_area2_exclusion/leads/area_r_staircase_cover/evidence/main.py|main.py]]: ...

[[g0_cycles/L576_uniform_area2_exclusion/leads/area_r_staircase_cover/evidence/r3_direct_j7.py|r3_direct_j7.py]]: ...

[[g0_cycles/L576_uniform_area2_exclusion/leads/area_r_staircase_cover/evidence/r4_wall_test.py|r4_wall_test.py]]: ...

***

Standard library only, exact integer arithmetic throughout, deterministic
(every sampled leg carries its seed). No floating point enters any verdict: the
`decimal` module is used only to extract the continued fraction of log₂3, whose
convergents are then certified by exact integer power comparisons.

## Entry points

| script | wall clock | what it prints (re-run to see; outputs are not committed) |
|---|---|---|
| `main.py` | 8.4 s | the five check blocks; the key rows are `interior triples = 4682360; uncovered (over both d_1) = 0` and, at j = 4,5,6, `hits=0 letter_valid_hits=0` |
| `r3_direct_j7.py` | 9.5 s | `configs=37458880 HITS=0` |
| `r4_wall_test.py` | 41 s | 1,763,888 configurations at r = 4,5, `HITS=0` |

## Reading the verdicts

`main.py`'s §3 is the load-bearing exhaustive check: every interior seam triple
at j = 7, against both branches of the V₁ ≤ p′−2 split, fires at least one of
the r+1 staircase frames. §4 then verifies, per configuration, that the fired
frame's three-plus-one monomials satisfy `4X ≤ |D|`, that the normalized value
is nonzero and below `|D|`, that the collapse identity
`3·D′·ρ(w′) ≡ C_AC (mod D)` holds, and that
`C′·2^λ·3^μ ≡ 3·D′·ρ(w′) (mod D)` — the unit chain tying the certificate back to
the Böhm–Sontacchi numerator. §5 is the control at the levels where Cond₃ is
false.

A run that prints a nonzero `uncovered` count, a nonzero `HITS`, or any
`failures` line refutes the lead.
