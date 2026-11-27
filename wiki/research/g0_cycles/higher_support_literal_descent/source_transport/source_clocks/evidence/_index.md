---
name: research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/evidence
desc: "Exact source-clock certificates, native controls, full-determinant counterexamples, and bounded repairs."
created: 2026-10-28T18:42:29Z
updated: 2026-10-28T18:42:29Z
---

# research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/evidence

[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/_index|..]]

[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/evidence/main.py
```

The repository Python environment supplies `tools.Checker` and
`evidence_parser`; the mathematical helpers use only the standard library.
Arithmetic is integer or `Fraction`, with explicit exceptions rather than
bare assertions. Full replay takes seconds. `--outdir` changes the disposable
output location; the default `output/` is ignored. Output is never a premise.
There is no reduced check mode and no external or private input.

`assets/closed_return.json` is the exact four-source-phase and fifteen-row
certificate for L10593. `assets/quotient_sources.json` contains sixteen
explicit primitive words at counts (10,18), (12,22), (14,24), selected for
divisibility by the two-repeat factor. Their rows and divisibility are checked
afresh. No assertion that these sixteen exhaust their count slices is used.

The entry point runs every module below and propagates every failure.

| Module | Checked domain and conclusion |
| --- | --- |
| `quotient_recovery` | Every phase of the sixteen supplied words, against all positive shorter words at half counts; exactly three lack carry-residue recovery. It also checks the repetition-factor gcd formula for k=1..12, k<=a<=2k, positive smaller determinant and repetition 2..13. |
| `signed_seeds` | Every support of size min(4,K), nonzero coefficients in {-3,-2,-1,1,2,3} of sum one, odd-part normalization, positive seed below original maximum; first actual repeat within 2K edges and the original maximum bound. Retained word, three quotient failures, and seven ordinary controls. |
| `band_seeds` | The same bounded seed repair on at most four actual-value band stages of the retained word and seven controls, with final conductor and rank compared with the original source. |
| `arithmetic` | All 492 same-count target words on seven ordinary controls; 310 proper arcs on them and the retained source; the fresh target prime of L2561; repeated-factor ramification; binary phase lattices and four-phase constants. |
| `convex_transport` | Exact closed synchronous strand systems for at most four band stages of the retained, conductor-269 and seven ordinary sources. |
| `convex_targets` | The explicit 50 retained p-cancelling targets, constructed as 35 repeated (5,8) words and 15 rotations of one primitive word; every lower target at each small ordinary control's counts. This is not a new exhaustive (15,24) search. |
| `scalar_rounding` | All floor-function breakpoints u in [1,2] and offsets -4..4 for the seven controls. For the retained source and its first band, exact interval intersection proves p-cancellation impossible for all real u in [1,2] and every integer offset. |
| `integer_clocks` | Every integer root in the source-minimum windows of widths 2 and 4, with integer intermediates, at the retained, conductor-269 and seven control sources; complete return after exactly K source steps is required. |
| `source_relation` | Deterministic four-support reconstruction of the selected retained seed; its coefficient identity is checked. This is reconstruction, not a selector or coefficient-minimality assertion. |
| `dyadic_clocks` | The same root windows allowing dyadic intermediates; all rows and common-denominator normalization. Native calibration enumerates all primitive ordinary classes at (b,K,A)=(59,6,10),(281,4,11),(233,8,13), testing every nonleast class. |
| `band_clocks` | At most four distinct band stages, widths 2 and 4, final native modulus selected from the original conductor, and original rank throughout. |
| `return_branches` | Both sign-skipping counterexamples and the guarded successful branches; exact affine return and full-determinant fixed-root formula. |

The seven ordinary controls are 3x-1 through 5 and 17, 5x+1 through
13, 17 and 1, and offset-59 word121213 and offset-281 word5123.
Negative 3x+1 controls are checked by exact sign conjugacy of the two
3x-1 cycles. All tests retain each control's literal forcing and full seam.

These checks support the
[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/_index|closed-clock construction and its precise open supplier]].
They do not establish a universal window, an ordinary positive 3x+1 target,
or L526. Their standing is author-recorded; no independent review is claimed.
