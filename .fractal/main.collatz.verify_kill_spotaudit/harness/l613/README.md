# L613 kill-audit harness

This standard-library-only symbolic leg audits the frozen even-\(M\) price
clause at pin `837cce4d04f7ea8f7e5a7578a0c5de1de2d27382`.

Exact rerun from the repository root:

```sh
python3 .fractal/main.collatz.verify_kill_spotaudit/harness/l613/kill_audit.py \
  --repo .
```

Named failing input:

```sh
python3 .fractal/main.collatz.verify_kill_spotaudit/harness/l613/kill_audit.py \
  --repo . --mutation repair-even-threshold
```

`repair-even-threshold` replaces the frozen \(((M+1)/2)^2\) coefficient by
the exact \(h^2\) coefficient for the test input \(M=2h=1000\). It must print
failures at `advertised_even_threshold_overstates` and
`counterexample_interval_width_gt_one`, followed by `RESULT FAIL`; a passing
repaired input would mean the leg does not watch the killed clause.

A second named failing input repairs the decisive dependency ground:

```sh
python3 .fractal/main.collatz.verify_kill_spotaudit/harness/l613/kill_audit.py \
  --repo . --mutation promote-dependencies
```

It changes the tested L580/L611/L612 inputs to tier 1 and changes both earlier
batch verdicts to passing. It must print `FAIL dependency_contract_failure`
and `RESULT FAIL`.

The steward's route constructs finite Eulerian words, samples anchor dynamics,
and checks windows. This leg instead solves the price inequality by parity and
parses only the pinned ledger/report ordering. It never evaluates \(B_1\),
enumerates an orbit or word, or constructs an Eulerian circuit. It therefore
shares none of the steward route's dynamical-generation or finite-construction
bug classes.
