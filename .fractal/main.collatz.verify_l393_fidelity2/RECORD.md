# L393(a)+(b) transcription audit record

Verdict-bearing report: `REPORT.md`, especially **Attack point 5 —
staging-record accuracy** and **Overall verdict**.

Overall verdict: **`transcription-defect`**.  Pin B `README.md` carries stale
SHA-256 digests for Pin A `Definitions.lean` and `FakeDiv.lean`; the other five
named attack points are `transcription-faithful`.  This is a transcription-only
verdict, not a tier, row, `lean:` pin, or grant action.

Structurally disjoint carrier:
`scripts/l393_fidelity_reproduction.py`.  Exact rerun command:

```sh
.fractal/main.collatz.verify_l393_fidelity2/tmp/venv/bin/python \
  .fractal/main.collatz.verify_l393_fidelity2/scripts/l393_fidelity_reproduction.py \
  --fragment-root .fractal/main.collatz.verify_l393_fidelity2/tmp/pin_5b452fa9/lean/Collatz/G2Divergence/L393_ExactFactorization \
  --readme .fractal/main.collatz.verify_l393_fidelity2/tmp/pin_d0582717/.fractal/main.collatz.kernel/staged/l393/README.md \
  --correspondence .fractal/main.collatz.verify_l393_fidelity2/tmp/pin_d0582717/.fractal/main.collatz.kernel/staged/l393/l393_ab_correspondence.md \
  --manifest .fractal/main.collatz.verify_l393_fidelity2/tmp/pin_5b452fa9/lean/Manifest.json \
  --expect-stale-digests Definitions.lean,FakeDiv.lean \
  --self-test-mutations
```

Independent axiom carrier:
`scripts/L393AxiomProbe.lean` through `scripts/l393_axiom_probe.py`; its rerun
command and all 17 printed axiom rows are in `REPORT.md` section (d).
