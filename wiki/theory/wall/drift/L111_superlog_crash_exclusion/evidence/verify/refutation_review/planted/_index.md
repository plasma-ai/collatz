---
name: theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review/planted
desc: |
  The five planted controls of the L111 review: copies of the frozen
  evidence/main.py as of 2026-09-18, each with one line changed (the e^3
  lower bound 20 raised to 21, the ride of 27 extended past 1 to a repeated
  odd value, the n_0^6 factor dropped from the certified form, the k_p = 0
  branch tightened to n_0 >= 2^{e+1}, the p factor dropped from the
  certified form); the first four exit 1 in quick mode, each failing exactly
  its leg, and the fifth passes all 12 checks, the report's Finding 5.
tags: []
sources: []
created: 2026-09-18T21:00:00Z
updated: 2026-10-31T21:50:00Z
---

# theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review/planted

[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review/_index|..]]

[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review/planted/c1_lb21.py|c1_lb21.py]]: ...

[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review/planted/c2_repeat.py|c2_repeat.py]]: ...

[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review/planted/c3_no_n0.py|c3_no_n0.py]]: ...

[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review/planted/c4_k0_branch.py|c4_k0_branch.py]]: ...

[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review/planted/c5_no_p.py|c5_no_p.py]]: ...

***

The five planted controls of the report's attack 10, filed as the mutated
copies the reviewer ran: each `c<n>_<leg>.py` is the frozen `evidence/main.py`
of 2026-09-18 with one line changed, and
`diff wiki/theory/wall/drift/L111_superlog_crash_exclusion/evidence/assets/frozen_subject/collatz/theory/wall/drift/L111_superlog_crash_exclusion/evidence/main.py c<n>_<leg>.py`
shows exactly that line (that retained copy is the text of that date). The
copies carry the frozen program's own docstring, which describes the unmutated
checks. Each copy imports `tools` from the repository root, as the evidence
does. From the repository root:

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 collatz/theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review/planted/c1_lb21.py --quick
```

and likewise for the other four. The mutation in each, by the line of the
frozen program, and its quick-mode outcome:

| Control | Line | Edit | Quick mode |
|---|---|---|---|
| `c1_lb21` | 48 | `LB_E3 = 20` reads `LB_E3 = 21` | `FAILURES (1 of 12 checks)`: the certificate LB = 20 < e^3 fails; exit 1 |
| `c2_repeat` | 89 | the ride of 27 reads `(27, 115)` in place of `(27, 111)`, past its arrival at 1 | `FAILURES (1 of 12 checks)`: the sampled prefix of 27 repeats the odd value 1, so the distinctness check fails; exit 1 |
| `c3_no_n0` | 70 | the certified form drops `n0 ** 6` | `FAILURES (2 of 12 checks)`: the (i) certified floor fails on 27 and 703; exit 1 |
| `c4_k0_branch` | 71 | the k_p = 0 branch reads `n0 >= 2 ** (e + 1)` in place of `n0 >= 2 ** e` | `FAILURES (1 of 12 checks)`: the (i) certified floor fails on 64; exit 1 |
| `c5_no_p` | 70 | the certified form drops the factor `p` | `ALL CHECKS PASS (12 checks)`; exit 0 |

Controls 1 to 4 each fail exactly the leg their line serves, showing that
leg has a failing input. Control 5 passes: on the finite rides the harness
checks, the packing product is far below its cap, so the data legs cannot
tell the claimed display from the stronger p-free display
D_p >= -(log n_0 + 1/2)/log 6. That is the report's Finding 5 and the
grade's confirmation of it: the data legs do not exercise the log p term,
while the two teeth probes do flip with p. At this filing all five copies
ran from the repository root with the repository's `.venv` (Python 3.12)
and `PYTHONPATH=.`, and exited exactly as this table records.
