# L612 kill-audit harness

This standard-library-only symbolic leg audits the frozen density-scale
consequence at pin `837cce4d04f7ea8f7e5a7578a0c5de1de2d27382`.

Exact rerun from the repository root:

```sh
python3 .fractal/main.collatz.verify_kill_spotaudit/harness/l612/kill_audit.py \
  --repo .
```

Named failing input:

```sh
python3 .fractal/main.collatz.verify_kill_spotaudit/harness/l612/kill_audit.py \
  --repo . --mutation repair-scale
```

`repair-scale` substitutes the required \(B_2\) logarithmic scale for the
frozen prose's \(B_1\) scale. It must print failures at
`card_advertises_B1_scale` and `displayed_modulus_scale_contradiction`, followed
by `RESULT FAIL`; a passing repaired input would mean the leg does not watch
the killed sentence.

A second named failing input repairs the decisive dependency ground:

```sh
python3 .fractal/main.collatz.verify_kill_spotaudit/harness/l612/kill_audit.py \
  --repo . --mutation promote-dependencies
```

It changes the tested L580/L611 inputs to tier 1 and changes the batch-internal
L611 result to passing. It must print `FAIL dependency_contract_failure` and
`RESULT FAIL`.

The steward's route couples the finding to an anchor/bridge/window verifier.
This leg evaluates the frozen symbolic definitions at \(\epsilon=1\) and
parses only the pinned ledger/report ordering. It never enumerates an orbit or
window and never evaluates the enormous exponentials. It therefore shares none
of the steward route's dynamical-generation or finite-enumeration bug classes.
