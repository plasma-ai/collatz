---
name: theory/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/README
title: L588 independent verification harness
desc: Rerun instructions for the four independent L588 verifier legs -- frame_scope.py (exhibits the exact consequence-surface counterexample at x = 1), theta_star.py, corner_window.py, and envelope_iv.py (reproducing the surviving certificate surfaces); verifier-written, stdlib-only, exact integer/Fraction comparisons, no candidate code executed, each leg with a planted mathematical control.
tags: []
sources: []
created: 2026-07-30T09:47:37Z
updated: 2026-09-05T00:54:50Z
---

# L588 independent verification harness

***

These four verifier-written legs use only Python's standard library. Every
load-bearing comparison is an exact integer or `fractions.Fraction` comparison.
They do not import or execute the candidate's evidence code.

Run the ordinary legs from the repository root:

```sh
python3 collatz/theory/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/frame_scope.py
python3 collatz/theory/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/theta_star.py
python3 collatz/theory/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/corner_window.py
python3 collatz/theory/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/envelope_iv.py
```

The first leg exhibits the exact consequence-surface counterexample at `x = 1`;
the other three independently reproduce the surviving certificate surfaces. An
ordinary command prints `VERDICT=PASS` and exits zero exactly when its
advertised attack succeeds.

Each leg also has a planted mathematical control:

```sh
python3 collatz/theory/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/frame_scope.py --control nonstrict-descent
python3 collatz/theory/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/theta_star.py --control include-horizon
python3 collatz/theory/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/corner_window.py --control decrement-A
python3 collatz/theory/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/envelope_iv.py --control lower-floor
```

The controls respectively replace strict integer descent by non-strict descent
(which repairs the `x = 1` counterexample), include the expressly excluded
horizon in the claimed envelope, decrement the corner exponent `A` by one, and
lower the clause-(iv) odd floor to `9e21`. Every control must print
`VERDICT=FAIL` and exit 1.

The aggregate runner demonstrates both ordinary and controlled behavior:

```sh
bash collatz/theory/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/run_all.sh
```

The arithmetic route is structurally disjoint from the author's certificate:

- `theta_star.py` and `corner_window.py` enclose logarithms through the
  odd-power `atanh` series at `1/3` and `1/5`; the candidate uses the
  `sum 1/(k b^k)` series at bases 2 and 3. The verifier reconstructs the
  continued fraction, semiconvergent ladder, exponential enclosure, and corner
  floor from those different enclosures.
- `envelope_iv.py` enumerates the literal admissible `(j,c)` rectangle and
  separately constructs the extremal weight vector; it shares no orbit or
  continued-fraction machinery with the candidate.
- `frame_scope.py` iterates the defining odd map and recomputes the crossing
  numerator directly. Its `x = 1` witness attacks the card's consequence
  sentence, which the candidate's threshold-success loop excludes.
