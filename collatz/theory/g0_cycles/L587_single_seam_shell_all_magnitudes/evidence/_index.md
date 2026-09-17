---
name: theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence
desc: |
  Machine evidence for L587, multi-probe shape: an aggregating
  main.py over cover/ (the all-magnitudes two-shift cover at
  j = 5, 7, 8, plus the L372 imports and the two-step identity
  from L372 alone) and mag2_census/ (the exhaustive magnitude-2
  census at j = 3..8 with direct raw controls, the j = 3 formal
  counterexample, and the twin/loophole fixtures). Exact integer
  arithmetic, standard library only; exit 0 = both probes green.
tags: []
sources: []
created: 2026-07-29T19:50:13Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence

[[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/_index|..]]

[[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/cover/_index|cover/]]: The claim-wide exact driver for L587 -- main.py exhausts every absolute cyclic seam (wrap included) and both signs at each tested level, checks L372's imports and the two-step ladder identity, decides Lemma 2's collapse against directly rebuilt words, fires Lemma 5's two-shift certificate at every magnitude to the reported boundary, and confirms the mu >= 2 vacuity fact; exact integer arithmetic, exit 0 iff all checks pass.

[[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/mag2_census/_index|mag2_census/]]: The exhaustive magnitude-2 single-seam census at j = 3..8 with
per-configuration verdicts and the kill-test fixtures (twin
control, loophole cells, covariance); regenerates output/ when
run. Exact integer arithmetic, deterministic.

[[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/main.py|main.py]]: ...

[[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/verify/_index|verify/]]: Independent harness and verification report (refuted-as-stated on three statement-surface
witnesses; the exclusion conclusion survived counterexample search
over 466,572 configurations and all 922 wrap rows); three disjoint
legs, each with a planted flipping control.

***

`main.py` is an aggregating entry point (multi-probe shape): it runs
`cover/main.py` and `mag2_census/main.py` and fails if either fails. Both
probes are self-contained standard library drivers in exact integer
arithmetic.

- **`cover/`** exhausts every absolute cyclic seam (wrap included) and both
  signs at levels `j = 5, 7, 8` for a ladder of magnitudes, and checks the
  L372 imports at `j = 3..10`. Its last line on success is `ALL_CLOSED=True`.
- **`mag2_census/`** is the exhaustive magnitude-2 census at `j = 3..8` —
  canonical and redundant presentations, direct raw-scan controls at
  `j = 3..6` (every redundant row), the `j = 3` formal counterexample, and
  the twin-17-cycle / loophole-cell fixtures. This is the exact-scan leg the
  claim's `j in {3, 4, 6}`, `mu = 2` clause rests on. Its last line on
  success is `ALL_CLOSED=True`.

Re-run from this directory:

```sh
python3 main.py
```

Exit 0 means every printed assertion of both probes passed. What the cover
probe asserts, and what each assertion is worth:

| # | assertion | weight |
|---|---|---|
| 1 | convergents alternate in sign; `s_j` is a rotation of `mech(p_j,q_j)` with letters in `{1,2}` | the objects are the claim's objects |
| 2 | L372 (4), `gcd(D_j,D_{j-1})=1`, (S), (V*), `\|theta_j\|<1/12` | the imports hold as consumed, at each level used |
| 3 | the concatenation identity; at `a_j=1` the two-step identity equals `3^{q''}W_{j-1}` and its closed form, with `gcd(D_j,D_{j-2})=1` | **no L576 input is needed** |
| 4 | the Lemma-2 collapse decides `D_j \| rho` identically to directly rebuilt words, at every configuration and magnitude | the reduction is not a guess |
| 5 | the two-shift certificate fires at every configuration; every fired certificate re-checked for `0<\|C_t\|<M` and `C_t mod D != 0`; a certificate that closed a real hit is a hard failure | the cover is complete at the tested levels |
| 6 | every `mu >= 2` word is letter-invalid | the vacuity fact, machine-recorded |
| 7 | `Cond+(j)` holds at the tested levels | the uniform hypothesis is not assumed silently |

It does **not** certify the infinite `Cond+` tail — that is L372's clause,
consumed at tier 0 (author-recorded) — and it does not extend to
`j in {3,4,6}`, where `Cond+` fails and the `mu=2` closure is by exhaustive
scan (with the recorded `j=3` formal exception).
