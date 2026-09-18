---
name: theory/spine_potential/L24_windowed_descent_schema/evidence/verify/refutation_review_01e88d5a0/planted
desc: |
  The six planted controls of the L24 review (report attack 11), each a
  one- or two-line edit of the frozen evidence/main.py at 01e88d5a0 filed
  as a unified diff: a vacuous conclusion test, the asymmetry filter
  removed, the sign of (b) flipped at the endpoint site only and at both
  sites, the conclusion step cap shortened, and the descent requirement
  removed; five fail the legs the report names and exit 1, and the
  both-sites ascent flip passes all 11 checks, the witness for Finding 1.
tags: []
sources: []
created: 2026-09-18T11:30:00Z
updated: 2026-09-18T11:30:00Z
---

# theory/spine_potential/L24_windowed_descent_schema/evidence/verify/refutation_review_01e88d5a0/planted

[[theory/spine_potential/L24_windowed_descent_schema/evidence/verify/refutation_review_01e88d5a0/_index|..]]

[[theory/spine_potential/L24_windowed_descent_schema/evidence/verify/refutation_review_01e88d5a0/planted/P1_vacuous_conclusion.patch|P1_vacuous_conclusion.patch]]: ...

[[theory/spine_potential/L24_windowed_descent_schema/evidence/verify/refutation_review_01e88d5a0/planted/P2_no_asymmetry.patch|P2_no_asymmetry.patch]]: ...

[[theory/spine_potential/L24_windowed_descent_schema/evidence/verify/refutation_review_01e88d5a0/planted/P3_ascent.patch|P3_ascent.patch]]: ...

[[theory/spine_potential/L24_windowed_descent_schema/evidence/verify/refutation_review_01e88d5a0/planted/P3b_ascent_both_sites.patch|P3b_ascent_both_sites.patch]]: ...

[[theory/spine_potential/L24_windowed_descent_schema/evidence/verify/refutation_review_01e88d5a0/planted/P4_short_cap.patch|P4_short_cap.patch]]: ...

[[theory/spine_potential/L24_windowed_descent_schema/evidence/verify/refutation_review_01e88d5a0/planted/P5_no_descent.patch|P5_no_descent.patch]]: ...

***

The six planted controls are the reviewer's (report attack 11; grade
section 3.2): one- or two-line edits of the author evidence
`evidence/main.py` as frozen at `01e88d5a0`, each run with the repository
root on `PYTHONPATH`, in `--quick` mode except P3b, which the report ran in
full mode. Each `.patch` is the unified diff of the reviewer's copy against
the frozen file, so that the control is reconstructed rather than stored as
a second copy of the harness; the reviewer retained no transcripts, and the
failing legs and counts are recorded in the report and the grade. The frozen
`evidence/main.py` is unchanged at this filing (`git diff 01e88d5a0 --
<path>` empty), so a patch applies to the current file as well. To
reconstruct and run one control, from a scratch directory with the
repository root as `$ROOT`:

```sh
git -C "$ROOT" show 01e88d5a0:collatz/theory/spine_potential/L24_windowed_descent_schema/evidence/main.py > main.py
patch main.py < "$ROOT"/collatz/theory/spine_potential/L24_windowed_descent_schema/evidence/verify/refutation_review_01e88d5a0/planted/P5_no_descent.patch
PYTHONPATH="$ROOT" python3 main.py --quick
```

The interpreter must have `typer` and `plasma-wiki` installed, since
`tools/__init__.py` imports the CLI (report Finding 4); the repository's
`.venv/bin/python` does. The edit and the outcome of each control, with
`main.py` line numbers at `01e88d5a0`:

- `P1_vacuous_conclusion`: `conclusion_holds` returns True always (a
  `return True` inserted as the first line of the body, before its
  docstring, line 121), so the search examines nothing; the schema legs
  pass vacuously and the two mutation legs A and B fail (2 of 7 checks),
  exit 1.
- `P2_no_asymmetry`: the asymmetry filter of `strict_partial_orders`
  removed (line 49), admitting a < b < a; the N = 3 finite-model leg fails
  with 288 systems found and the anywhere-in-window leg with 648 (2 of 7),
  exit 1.
- `P3_ascent`: the sign of (b) flipped at the endpoint site only (line
  114); the anywhere-in-window leg fails with 1296 found (1 of 7), exit 1,
  because the intermediate check still tests descent, a mixed criterion
  that is not well-founded; superseded by P3b.
- `P3b_ascent_both_sites`: the sign of (b) flipped at both sites (lines 106
  and 114, `(Phi[x], Phi[n])` to `(Phi[n], Phi[x])`), the ascent statement;
  all 11 checks pass in full mode, exit 0. This is the exact witness for
  Finding 1: on a finite carrier every strict partial order is well-founded
  in both directions, so no finite-model search separates descent from
  ascent, while the ascent statement is false on S = N u {t},
  F(n) = n + 1, Phi(n) = n, m = 1.
- `P4_short_cap`: the conclusion step cap shortened from N to N - 2 (line
  124), a stopping-rule bug; four legs fail with 342 / 6804 / 8964 / 6804
  found (4 of 7), exit 1.
- `P5_no_descent`: the descent requirement at the endpoint removed (line
  114, the test replaced by `True`); four legs fail with 342 / 27702 /
  36450 / 27702 found (4 of 7), exit 1.

At this filing each control was reconstructed by the line above from the
frozen file, compared byte for byte with the reviewer's copy, and run once
with the repository's Python 3.12 in the mode named; each printed the
outcome above.
