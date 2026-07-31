# Verify-rigidity record

The central product is `REPORT.md` in this directory.  It files the complete
eight-component verdict under the mandated report-contract headings:

- C1, C2, C3, C5, C6, and C8: `refutation-failed`;
- C4 and C7: `refuted-as-stated`.

The runnable independent evidence is `harness/`; rerun it from the worktree
root with:

```sh
python3 .fractal/main.collatz.port.verify_rigidity/harness/run_all.py
```

The aggregate requires eight ordinary legs to pass and each leg's named
negative-control input to exit nonzero.  `harness/leg_fiber_interval.py` is
the structurally disjoint interval/lattice reconstruction.
`harness/leg_chaining.py` preserves the C4 logical defect, and
`harness/leg_evidence_coverage.py` re-archives the frozen pin and preserves
the C7 evidence-coverage refutation.

