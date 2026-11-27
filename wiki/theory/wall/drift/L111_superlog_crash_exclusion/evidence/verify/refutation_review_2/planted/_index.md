---
name: theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review_2/planted
desc: |
  The seven planted controls of the L111 review of 2026-09-18 as unified
  diffs against the frozen evidence main.py, each beside the reviewer's
  full-mode output: the e^3 lower bound 20 raised to 21, the n_0^6 factor
  dropped, the bare floor 3^k n_0 >= 2^e, the ride of 27 run 400 steps past
  a repeated value, the shortcut map in ride(), p moved to the wrong side,
  and the insertion assertion tightened to k_p <= p - 1; all seven caught
  (exit 1), each by the leg its line serves.
tags: []
sources: []
created: 2026-09-19T01:35:00Z
updated: 2026-10-31T21:50:00Z
---

# theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review_2/planted

[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review_2/_index|..]]

[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review_2/planted/p1_lb21.out|p1_lb21.out]]: ...

[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review_2/planted/p1_lb21.patch|p1_lb21.patch]]: ...

[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review_2/planted/p2_no_n0.out|p2_no_n0.out]]: ...

[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review_2/planted/p2_no_n0.patch|p2_no_n0.patch]]: ...

[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review_2/planted/p3_bare.out|p3_bare.out]]: ...

[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review_2/planted/p3_bare.patch|p3_bare.patch]]: ...

[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review_2/planted/p4_repeat.out|p4_repeat.out]]: ...

[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review_2/planted/p4_repeat.patch|p4_repeat.patch]]: ...

[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review_2/planted/p5_shortcut.out|p5_shortcut.out]]: ...

[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review_2/planted/p5_shortcut.patch|p5_shortcut.patch]]: ...

[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review_2/planted/p6_p_wrong_side.out|p6_p_wrong_side.out]]: ...

[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review_2/planted/p6_p_wrong_side.patch|p6_p_wrong_side.patch]]: ...

[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review_2/planted/p7_insertion.out|p7_insertion.out]]: ...

[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review_2/planted/p7_insertion.patch|p7_insertion.patch]]: ...

***

The seven planted controls of the report's Attack 14, filed as unified
diffs against the frozen author evidence as of 2026-09-18 rather than as
the mutated copies the reviewer ran. Each `<name>.patch` changes one line
of `evidence/main.py` (labels `a/main.py`, `b/main.py`); `<name>.out` is
the reviewer's recorded full-mode output of the mutated copy. The
reviewer's driver `planted_controls.sh` in the record folder regenerates
the same seven copies by `sed` and reports one summary line per control
(`planted_controls.out`). To reconstruct a control by hand, in an empty
folder inside a clone (the retained copy under `evidence/assets/frozen_subject/`
is the frozen program):

```sh
cp <repository root>/wiki/theory/wall/drift/L111_superlog_crash_exclusion/evidence/assets/frozen_subject/collatz/theory/wall/drift/L111_superlog_crash_exclusion/evidence/main.py main.py
patch -p1 < <record folder>/planted/<name>.patch
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<repository root> python3 main.py
```

`main.py` imports `tools` from the repository root, which `PYTHONPATH`
supplies; the repository's `.venv` has what `tools` needs. The controls
were run in full mode; the copies carry the frozen program's own docstring,
which describes the unmutated checks. The mutation in each, by the line of
the frozen program, and its full-mode outcome:

| Control | Line | Edit | Full mode |
|---|---|---|---|
| `p1_lb21` | 48 | `LB_E3 = 20` reads `LB_E3 = 21` (21 > e^3) | `FAILURES (1 of 18 checks)`: the certificate LB = 20 < e^3 fails; exit 1 |
| `p2_no_n0` | 70 | the certified form drops `n0 ** 6` | `FAILURES (3 of 18 checks)`: the (i) certified floor fails on 27, 703 and 871; exit 1 |
| `p3_bare` | 70 | the certified form reads `3 ** k * n0 >= 2 ** e`, the bare floor without e^3 and p | `FAILURES (3 of 18 checks)`: the (i) certified floor fails on 27, 703 and 871; exit 1 |
| `p4_repeat` | 89 | the ride of 27 reads `(27, 400)` in place of `(27, 111)`, past its arrival at 1 | `FAILURES (2 of 18 checks)`: the sampled prefix of 27 repeats an odd value, and the (i) certified floor fails on 27; exit 1 |
| `p5_shortcut` | 62 | `ride()` applies the shortcut map `(3 * n + 1) // 2` in place of `3 * n + 1` | `FAILURES (3 of 18 checks)`: the distinctness check fails on 27, 703 and 871; exit 1 |
| `p6_p_wrong_side` | 70 | the factor `p` moves to the right side, `... >= 2 ** (6 * e) * p` | `FAILURES (3 of 18 checks)`: the (i) certified floor fails on 27, 703 and 871; exit 1 |
| `p7_insertion` | 103 | the insertion check reads `c[1] <= c[0] - 1` in place of `c[1] <= c[0]` | `FAILURES (5 of 18 checks)`: the insertion step fails on all five rides; exit 1 |

Every control is caught by the leg its line serves: the certificate leg
(`p1`), the floor leg (`p2`, `p3`, `p6`; `p4` also), the distinctness leg
(`p4`, `p5`) and the insertion leg (`p7`). `p3` shows that the rides really
spend the E_p budget: the bare floor 3^k n_0 >= 2^e without the e^3 and p
factors fails on 27, 703 and 871. `p7` is the only way to make leg 3 fail,
the report's Finding 1: `ride()` counts k as a subset of the p steps, so the
insertion assertion has no failing input from the generator and can fail
only when its own comparison is edited. At this filing every patch applied
cleanly to the frozen `evidence/main.py` of 2026-09-18 and each
reconstructed copy ran by the lines above from the repository's `.venv`
(Python 3.12.13) with the exit code tabled and output byte-identical to its
filed `.out`; `planted_controls.sh` reported the same seven outcomes. The
reviewer's log carries no exit codes; the codes tabled are the reruns'.
