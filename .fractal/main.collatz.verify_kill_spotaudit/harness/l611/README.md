# L611 kill-audit harness

This standard-library-only leg audits the source-fidelity kill at frozen pin
`837cce4d04f7ea8f7e5a7578a0c5de1de2d27382`.

From the repository root:

```sh
python3 .fractal/main.collatz.verify_kill_spotaudit/harness/l611/kill_audit.py \
  --repo .
```

For a network-free repeat after the source has been downloaded:

```sh
python3 .fractal/main.collatz.verify_kill_spotaudit/harness/l611/kill_audit.py \
  --repo . \
  --source-gzip .fractal/main.collatz.verify_kill_spotaudit/tmp/execute/sources/l611/evertse_2004_source
```

Named failing input:

```sh
python3 .fractal/main.collatz.verify_kill_spotaudit/harness/l611/kill_audit.py \
  --repo . \
  --source-gzip .fractal/main.collatz.verify_kill_spotaudit/tmp/execute/sources/l611/evertse_2004_source \
  --mutation repair-index
```

`repair-index` replaces the carrier's first printed `r` by `n`. It must print
`FAIL carrier_prints_rank_index` and `RESULT FAIL`; if it passes, this leg no
longer detects the proposition whose falsity grounds the kill.

The steward used rendered-PDF extraction. This leg instead authenticates the
arXiv v1 TeX-source gzip, reads the literal TeX, and exhaustively evaluates an
exact separating tuple. The two routes do not share a PDF text-extraction or
layout bug class.
