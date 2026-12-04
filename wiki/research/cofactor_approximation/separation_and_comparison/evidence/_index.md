---
name: research/cofactor_approximation/separation_and_comparison/evidence
title: "Finite separation and comparison checks"
desc: "Exact approximants, endpoint comparisons, later-tail witnesses, controls, binary-block windows and finite nonvanishing certificates."
tags: []
sources: []
created: 2026-10-28T14:01:31Z
updated: 2026-12-04T04:00:12Z
---

# Finite separation and comparison checks

[[research/cofactor_approximation/separation_and_comparison/_index|..]]

[[research/cofactor_approximation/separation_and_comparison/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python wiki/research/cofactor_approximation/separation_and_comparison/evidence/main.py
```

The default run checks all domains below, normally in under one minute.
It uses Python integers, rational fractions, the installed GMP integer
implementation and the shared Checker. There is no reduced mode,
external input, runtime randomness or cached success output. Exact finite
relation inputs are retained in the local assets folder. Exceptions and resource
cutoffs fail, also under Python optimization.

- Independently lift the exact cofactor limit modulo \(2^{1024}\) and
  its center to 600 bits; check the root equation after each lift.
- Construct all sixteen two-stage approximants with inner and outer
  orders in \(\{2,4,8,16\}\). Check Padé coefficient cancellation,
  reduced signed heights, all failed intervals and the four displayed
  diagonal values against the independently lifted center.
- Replay the \(H=4,A=53\) terminal counterexample letter by letter.
  Compare the batched evaluator with literal evaluation at every
  starting value 1 through 512 and binary threshold 0 through 24.
- Check all actual cofactor comparisons for \(h=2,4,6\) and odd
  \(1\le u\le129\). The two-million binary-clock limit is a failure
  bound, never permission to discard an unfinished case.
- Reconstruct and replay all five later-tail witness pairs from their
  mathematical parameters and letter clocks. Check each ordinary
  donor against the unchanged original.
- Test the two signed-three ladder formulas for \(1\le w\le512\),
  the explicit algebraic five-map counterexample, its distinction
  from ordinary native inputs, and the four stated native cycles.
- Resolve every central shadow endpoint \(0\le v\le150014\), detecting
  explicit cycles or first arrival at 14. A path exceeding 10000 new
  states or 4096 bits fails. Check the ancestor count, maximum ternary
  count and exact minimum inverse slope; no unresolved path is discarded.
- Derive the two GE_bin affine maps with exact fractions and check
  their full parity guard classes over all 128 residue representatives.
- Replay all 2046 binary words of lengths 1 through 10 in the normalized
  floor and ceiling coordinates, and their literal positive shortcut paths.
  Check the unbalanced word 0011, repeated-window divisibility, three
  specified switched-run lists and the exact alternating run recursion.
- Check the two rational-power windows, all four transition strips, the
  integer-scalar obstruction at multipliers 1,2,3 and the component-width
  bound for larger multipliers. Check the overlapping real error branches,
  100-step enclosures for the ceiling-map 5/2 countermodel, and the native
  signed-three and five-map blocks and cycles.
- Check all 35 retained constant-column relation witnesses, with
  m in {4,6,8,10,12,16,20} and five specified word types. Recompute
  H=sum|gamma_i|, G=sum gamma_i(243/128)^i and the integer N;
  verify 128^m divides N and 106|G|>H(243/128)^(-m), and check
  the resulting bound on the same source. The zero-line control must
  fail this sufficient test; a different relation on that prefix must pass.
- Check grouped scalar digit spans for k=1,...,12 and the explicit
  sparse-height calibration D=136,h=127,t=37. The latter checks the
  binomial count, exact height allowance and finite recurrence dimension,
  not an optimum over all degree or coefficient choices. Replay 100 steps
  of the full-binary p=3,q=2 positive control from 10.

The batched \(o,u,p\) formulas are respectively
\(3^k(x+1)/2^k-1\), \(3^kx/4^k\), and
\(((3x+2)/4^k-2)/3\), with the maximal allowed guarded run shortened
to the requested complete-letter threshold. Early arrival at zero
already gives endpoint zero; no unfinished trajectory is assigned a
terminal clock.

Only these finite claims are checked. The Liouville countermodel and
algebraic sufficient criterion rest on the exposed arguments on the
[[research/cofactor_approximation/separation_and_comparison/_index|owning
page]]. No convergence, uniform eta estimate, universal actual
comparison, or GE_bin exclusion is asserted.
The relation data establish only the listed finite certificates. They
give no uniform coefficient bound or nonvanishing selection on increasing
prefixes of one fixed positive integer.

`assets/README.md` and `util/README.md` describe the files in those
folders.
