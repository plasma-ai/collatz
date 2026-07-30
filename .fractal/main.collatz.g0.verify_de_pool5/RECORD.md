# Verification docket state

Frozen artifact:
`89b835b86671272d3df6294079cd1d5f69274f8f` on `main.collatz.g0`.

Last completed execute pass: `55.2`.

## Filed

1. `s1_size_lemma` — **refuted-as-stated**. The mathematical S1, S2, and
   Corollary-D inequalities survived independent exact-rational reproduction.
   The page's claim that its primary checker pins the exact horizon discrepancy
   interval is false: the frozen checker uses floating `log2(3)` and gates only
   the weaker interval `(-1,1)`. Exact predicate witness: `d=9/10`.
   Verdict and derivations:
   `.fractal/main.collatz.g0.verify_de_pool5/report/report.md`, lot 1.
   Runnable exhibit:
   `.fractal/main.collatz.g0.verify_de_pool5/harness/lot1/run_all.py`.

2. `selector_theorem` post-surgery plus `selector_reduction` —
   **refuted-as-stated** on both pages. The conditional selector mathematics,
   H4-exception surgery, exact \(+3\) repair, eleven-family horizon, and finite
   8--117 decision survived the independent exact legs. Two reproducibility
   claims fell: the author checker accepts mutually incompatible zero/seven
   letter-valid-hit clauses, and the reduction driver executes only 65 of 91
   literally claimed recursion pairs (65 of 78 even on the charitable size
   domain), with \((r,j)=(0,2)\) an omitted witness; that driver also retains
   the obsolete \(+2\) predictor. Current part (e) additionally remains
   blocked by declared tier-0 candidate inputs. Verdict and derivations:
   `.fractal/main.collatz.g0.verify_de_pool5/report/report.md`, lot 2.
   Runnable exhibit:
   `.fractal/main.collatz.g0.verify_de_pool5/harness/lot2/run_all.py`.

## Open

The next binding lot is:

3. the `j8_frame_rule` + `horizon_frame_rule` pair.

Lots 4–6 remain unaudited in docket order. No tier or door-bar motion has been
made.
