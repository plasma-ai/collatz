---
name: theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_715492558/planted
desc: |
  The planted controls of the L521 refutation-charge review at 715492558:
  nine one-edit copies of the frozen evidence/main.py filed as unified
  diffs, each beside its quick-mode output, plus the quick-mode log of the
  unmodified copy (planted_base); seven trip the leg they target (exit 1),
  and the two left-side exponent swaps stay green (exit 0) because the
  swapped inequalities hold on every funded pair, as the report and the
  grade prove.
tags: []
sources: []
created: 2026-09-19T01:30:00Z
updated: 2026-09-19T02:29:57Z
---

# theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_715492558/planted

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_715492558/_index|..]]

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_715492558/planted/planted_base.out|planted_base.out]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_715492558/planted/planted_identity.out|planted_identity.out]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_715492558/planted/planted_identity.patch|planted_identity.patch]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_715492558/planted/planted_lp3b.out|planted_lp3b.out]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_715492558/planted/planted_lp3b.patch|planted_lp3b.patch]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_715492558/planted/planted_lp4.out|planted_lp4.out]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_715492558/planted/planted_lp4.patch|planted_lp4.patch]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_715492558/planted/planted_lp6.out|planted_lp6.out]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_715492558/planted/planted_lp6.patch|planted_lp6.patch]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_715492558/planted/planted_lp7.out|planted_lp7.out]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_715492558/planted/planted_lp7.patch|planted_lp7.patch]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_715492558/planted/planted_swap.out|planted_swap.out]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_715492558/planted/planted_swap.patch|planted_swap.patch]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_715492558/planted/planted_swap_both.out|planted_swap_both.out]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_715492558/planted/planted_swap_both.patch|planted_swap_both.patch]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_715492558/planted/planted_swap_rhs.out|planted_swap_rhs.out]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_715492558/planted/planted_swap_rhs.patch|planted_swap_rhs.patch]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_715492558/planted/planted_unfunded.out|planted_unfunded.out]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_715492558/planted/planted_unfunded.patch|planted_unfunded.patch]]: ...

***

**What these are.** Each `planted_<name>.patch` is the unified diff of one
planted control of the report's attack 10 against the frozen
`evidence/main.py` at `715492558` (byte-identical to the committed file at
this filing), with the headers `--- evidence/main.py` and
`+++ planted/planted_<name>.py`; `planted_<name>.out` beside it is the
control's quick-mode output. The reviewer made the controls as one-edit
copies of the author's program and ran each in `--quick` mode; the report
names the edits and the grade reruns all ten, recording the outcomes
tabled below. The tenth copy, `planted_base`, is the unmodified frozen
program (the grade checked it byte-identical), so it has no diff and is
represented by its quick-mode log alone, which shows the frozen evidence's
own green run in the grade's ten-run table. The nine diffs were made at
preparation by `diff -u` of the reviewer's copies against the frozen file,
and each reconstruction was checked byte-identical to the reviewer's copy.

**Reconstruction.** From the repository root, with `E` the evidence
folder, `W` the record folder and a scratch folder outside the tree for
the outputs (the frozen program reads nothing from its own location):

```sh
E=collatz/theory/g1_tower/L521_lock_pinch_package/evidence
W=$E/verify/refutation_review_715492558
git show 715492558:$E/main.py > <scratch>/main.py
patch -o <scratch>/planted_<name>.py <scratch>/main.py $W/planted/planted_<name>.patch
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 <scratch>/planted_<name>.py --quick; echo "planted_<name> exit $?"
```

`main.py` and every copy import `tools` from the repository root, which
`PYTHONPATH` supplies; the repository's `.venv` has what `tools` needs
(`typer` included, an undeclared transitive dependency the report notes).

| Control | Edit (lines of the frozen `main.py`) | Quick mode |
|---|---|---|
| `planted_base` | none (the frozen program) | `ALL CHECKS PASS (9 checks)`, exit 0 |
| `planted_identity` | 122 and 349: the IDENTITY's odd factor `3 * x + 1` becomes `3 * x` in `window_stats` and in the LP6 replay | FAIL (2 of 9: LP2, LP6), exit 1 |
| `planted_lp3b` | 239: the LP3 floor tested at `B + 2` in place of the window minimum `B` | FAIL (1 of 9: LP3), exit 1 |
| `planted_lp4` | 277: the necessity witness asserted as an eps = 1/2 dip (`is_dip(O, 250, 1, 2)`) in place of eps = 1/10 | FAIL (1 of 9: LP4), exit 1 |
| `planted_lp6` | 352: the factor 2 dropped from the LP6 ceiling | FAIL (1 of 9: LP6), exit 1 |
| `planted_lp7` | 371, 372, 375, 377, 378: the 5x+1 control run with 3-constants | FAIL (1 of 9: LP7), exit 1 |
| `planted_swap` | 316 and 326: the LP5 pinch's left side swapped to `k_ ** 15 * (k_ + 1) ** 24` in the paired and the anchored check | passes, exit 0 (the swapped inequality holds on every funded pair) |
| `planted_swap_both` | 316-317 and 326-327: both sides swapped, `k_ ** 15 * (k_ + 1) ** 24 >= s ** 15 * 2^(24 v(s))` | passes, exit 0 (holds on every funded pair) |
| `planted_swap_rhs` | 317 and 327: the right side swapped to `s ** 15 * 2^(24 v(s))` | FAIL (1 of 9: LP5), exit 1 |
| `planted_unfunded` | 314: the funding filter `phi_pd_ge(k_, s_)` replaced by `True` in the paired check | FAIL (1 of 9: LP5; "16013 funded of 16013 pd pairs"), exit 1 |

Every catch is by the leg that reads the planted computation. The two
uncaught swaps are the report's Finding 2 and the grade's proof: on a
funded pair the left-side and both-sides swapped inequalities always hold
(for k >= s by the LOCK at s; for k < s from funding and
v_k <= log2(k + 1)), so LP5 is right to pass them, while the right-side
swap fails exactly at s = k = 2^t - 1, where it reads s^9 >= 2^{9t}. At
this filing all nine patches applied cleanly to `git show
715492558:<path>` of `main.py`, and the nine reconstructed copies and the
frozen program ran by the lines above from the repository root under the
repository `.venv` (Python 3.12.13) with the exit codes tabled, 14 to 20
seconds each here, and outputs byte-identical to the filed `.out` files
(which were captured at preparation under Python 3.13.12 and recaptured
from these runs).
