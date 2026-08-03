# Zone-II verification record

The central product is
`.fractal/main.collatz.port.verify_zone_ii/memory/report.md`.

It contains the complete verdict-bearing report: header block, independence
facts, parts (a)–(e) for all seven docket components, all 16 checklist verdicts
per component, dependency checks, and seven fully spelled verdicts.

The runnable verifier is
`.fractal/main.collatz.port.verify_zone_ii/harness/`. From the repository root:

```sh
python3 .fractal/main.collatz.port.verify_zone_ii/harness/bounded_run.py \
  --seconds 1800 \
  | tee .fractal/main.collatz.port.verify_zone_ii/harness/logs/independent_run.log
```

Preserved whole-run status:
`.fractal/main.collatz.port.verify_zone_ii/harness/logs/independent_run.status`.
The run prints 15 corroborations, one reproduced refutation, and exits zero.

The mathematical docket survived, but the frozen author evidence claim did not:
`s2_refutation.py` and `rung5_exact_deep.py` are not exit-determining. The
dynamic failing-input reproducer is
`.fractal/main.collatz.port.verify_zone_ii/harness/author_gate_attack.py`.
