# L568 verification record

Verdict: **refuted-as-stated**.

The verdict-bearing analysis is
[`REPORT.md` § “Strongest attack”](REPORT.md#strongest-attack), with the exact
whole-statement finding summarized at the report header and checklist item
“Consequence sentences as claim surfaces.”

The structurally disjoint runnable leg is `harness/main.py`; its design and
rerun prerequisites are in `harness/README.md`. Exact command:

```sh
PY=.fractal/main.collatz.verify_l568_coset/tmp/venv_l568_59_1/bin/python
ART=.fractal/main.collatz.verify_l568_coset/tmp/verify/frozen
"$PY" .fractal/main.collatz.verify_l568_coset/harness/main.py \
  --artifact "$ART" \
  --max-odd-modulus 255 \
  --window-offset 0 --window-length 200000 \
  --full-period-max-steps 1200000 \
  --output .fractal/main.collatz.verify_l568_coset/tmp/verify/disjoint_results.json
```

It prints `L568_DISJOINT_REPRODUCTION PASS` only after the exhaustive
dictionary sweep, all 18 cells, filter exhibits, and mutation sensitivity pass.

