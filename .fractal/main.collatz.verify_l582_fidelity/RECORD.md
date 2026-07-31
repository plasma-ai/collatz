# L582 statement-fidelity record

The completed whole-statement audit is
`REPORT.md#overall-verdict`: **fidelity-confirmed**.

The verdict's structurally disjoint exact-arithmetic carrier is
`harness/audit_l582.py`; its output and strongest boundary attack are quoted in
`REPORT.md#d-strongest-attack`.

Rerun from the repository root:

```sh
python3 .fractal/main.collatz.verify_l582_fidelity/harness/audit_l582.py \
  --root . --pin 5b452fa9fb5e61463189df82519fdd0ab2ec0603
```

This record asserts only the non-author statement-correspondence half of L582's
tier-2 gate. It does not adjudicate the proof or move the ledger tier.
