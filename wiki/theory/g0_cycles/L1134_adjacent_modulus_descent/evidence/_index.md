---
name: theory/g0_cycles/L1134_adjacent_modulus_descent/evidence
desc: >-
  Reconstruct the two swapped words, complete six-modulus minima,
  lifted residue transfer, global envelopes, integer controls, and
  source-qualified all-weight reductions from canonical input.
tags: []
sources: []
created: 2026-10-24T18:03:07Z
updated: 2026-10-24T18:04:20Z
---

# theory/g0_cycles/L1134_adjacent_modulus_descent/evidence

[[theory/g0_cycles/L1134_adjacent_modulus_descent/_index|..]]

[[theory/g0_cycles/L1134_adjacent_modulus_descent/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L1134_adjacent_modulus_descent/evidence/main.py
```

The default full run takes approximately one to three minutes on one
core and less than 1 GiB. It checks:

- Every local-window residue, the global upper height envelope, complete
  pair minima and the lost-lift example on the canonical L1057 word.
- Both explicit swaps, $(195,264)$ and $(155,147)$, at their fixed and
  repairing moduli; all finite weighted-pair remainders and the exact
  modular and real-logarithm reductions of their infinite tails.
- The six exact minima of L1134 by two table constructions, every
  strict local comparison, the full smooth part of the old tuple,
  and the two-step path attaining the global minimum barrier.
- The complete adjacent-descent test on the canonical word and the
  first swap: respectively 103 and 101 possible finite cells above
  or equal to one, all with an improving neighbor. The mathematical
  bound $M\le4x_{\max}$ makes these two tests complete.
- The L1058 $UUV$ fixture with $U=(2301,1346)$ and $V=(3631,2124)$,
  two small-block rational calibration examples, and eight integral
  sign/multiplier controls. These finite examples are not uniform
  small-block proofs.

Arithmetic is integer or `Fraction`. The only displayed floating-point
values are descriptive; comparisons and logarithm enclosures are exact.
The canonical input is
`wiki/theory/g0_cycles/L1057_uniform_weighted_pair_certificate/evidence/assets/word.json`.
Its exact logarithm and complete finite-weight routines are imported from
the adjacent L1057 `evidence/main.py`; their inputs are recomputed for
each swap. No scratch log, cached success, file hash or private path is
an input. `tools.Checker` and `evidence_parser` provide the shared exit
protocol, including under `python -O`.

`--quick` retains the finite transfer/minimum computations and exact
tail reductions but omits both complete finite-weight remainders and
the two full adjacent-descent tests. It explicitly reports those
omissions and does not establish the all-weight hypothesis of L1134.

The evidence is an author calculation. It does not verify the published
Bugeaud–Laurent or Matveev source proofs. The
[[theory/g0_cycles/L1134_adjacent_modulus_descent/_refutation|refutation states their precise role]]
and distinguishes the unconditional finite trap from the qualified
all-weight counterexample. No run establishes the open uniform
pair-or-four-sum covering assertion or L526.
