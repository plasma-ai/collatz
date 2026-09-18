---
name: theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/refutation_review_4b32b39b7/mut
desc: |
  The seven planted controls of the L55 review: copies of the frozen
  evidence/main.py at 4b32b39b7, each with one line changed (the charter
  branch class, the ray sum's + 1, cycle-detected orbits classified as
  members, the landing sign, the (a) leg's comparand, the cousin map's
  sign, the step cap), written by planted_controls.sh in the parent folder
  and each exiting 1 in quick mode.
tags: []
sources: []
created: 2026-09-18T21:00:00Z
updated: 2026-09-18T21:00:00Z
---

# theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/refutation_review_4b32b39b7/mut

[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/refutation_review_4b32b39b7/_index|..]]

[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/refutation_review_4b32b39b7/mut/m1.py|m1.py]]: ...

[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/refutation_review_4b32b39b7/mut/m2.py|m2.py]]: ...

[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/refutation_review_4b32b39b7/mut/m3.py|m3.py]]: ...

[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/refutation_review_4b32b39b7/mut/m4.py|m4.py]]: ...

[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/refutation_review_4b32b39b7/mut/m5.py|m5.py]]: ...

[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/refutation_review_4b32b39b7/mut/m6.py|m6.py]]: ...

[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/refutation_review_4b32b39b7/mut/m7.py|m7.py]]: ...

***

The seven planted controls of the report's "Attacks run" section (M1 to
M7), filed as the mutated copies the reviewer ran: each `m<k>.py` is the
frozen `evidence/main.py` at `4b32b39b7` with one line changed by the
`sed` of `planted_controls.sh` in the parent folder, and `diff` against the
committed `evidence/main.py` three folders up (unchanged since
`4b32b39b7`) shows exactly that line. Each copy imports `tools` from the
repository root, as the evidence does. From this folder:

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<repository root> python3 m<k>.py --quick
```

`sh ../planted_controls.sh` rewrites all seven from the committed evidence
and runs them; while `evidence/main.py` is unchanged the rewritten copies
are byte-identical to the filed ones.

| Control | Edit (line of the frozen `main.py`) | Quick mode |
|---|---|---|
| `m1` | the charter map's branch class `("C", c_plus, 1, 4)` changed to `("C", c_plus, 1, 2)` (line 107) | FAIL `[C] (b)`, 1 of 14 checks, exit 1 |
| `m2` | the ray sum `floor_log2(x // m) + 1` changed to `floor_log2(x // m)` (line 131) | FAIL `(c)` on both maps, 2 of 14 checks, exit 1 |
| `m3` | cycle-detected orbits `anc[n] = False` changed to `anc[n] = True` (line 77) | FAIL `[Cm] mixed membership` with 0 nonmembers <= 4000, 1 of 14 checks, exit 1 |
| `m4` | the landing `3 * odd_part(n) + sign` changed to `3 * odd_part(n) - sign` (line 143) | FAIL `(d)` on both maps, 2 of 14 checks, exit 1 |
| `m5` | the (a) leg compares `anc[n]` with `anc[odd_part(n) + 2]` over `range(1, LIMIT - 2)` (line 122) | FAIL `[Cm] (a)`, 1 of 14 checks, exit 1; the charter leg cannot fail in range (the report's Finding 2) |
| `m6` | the cousin map's odd branch `3 * n - 1` changed to `3 * n + 1` (line 51) | FAIL `[Cm] (b)`, the cycle leg and the mixedness leg, 3 of 14 checks, exit 1 |
| `m7` | `MAX_STEPS = 100000` changed to `MAX_STEPS = 20` (line 103) | `RuntimeError: orbit of 27 unresolved after 20 steps`, exit 1, no classification |

The driver's check that each `sed` applied counts occurrences; for `m3` it
expects two matches of `anc[n] = True` where the mutated file has three,
so the driver prints `M3 sed did not apply` although the mutation is in
place (the grader diffed `m3.py` against the frozen `main.py`: exactly
line 77 changed). The grader diffed the M3 copy and confirmed the failing
legs the report lists for every control; at this filing all seven were
rewritten and run by the driver from the repository root with `python3`
3.13 and `tools` at `HEAD`, exited 1 with exactly this pattern, and were
byte-identical to the filed copies.
