---
name: theory/models_computation/relational_induction/L8264_top_bit_head_reduction/evidence
desc: "Literal shared-prefix checks, independent stopping comparisons, Mersenne mergers, exact failed calibrations and native controls."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T02:41:11Z
---

# theory/models_computation/relational_induction/L8264_top_bit_head_reduction/evidence

[[theory/models_computation/relational_induction/L8264_top_bit_head_reduction/_index|..]]

[[theory/models_computation/relational_induction/L8264_top_bit_head_reduction/evidence/main.py|main.py]]: ...

***

```sh
uv run --no-sync python wiki/theory/models_computation/relational_induction/L8264_top_bit_head_reduction/evidence/main.py
```

The entry point delegates to the retained top-bit evidence's prefix
section, with tools.Checker and evidence_parser. For all 8191 odd
3<=n<2^14 it checks the three actual paths letter by letter, the
arithmetic-progression difference and head-descent transfer, then compares
literal and accelerated first descent. It checks all head-one clauses
through b=256, eight exact Mersenne merger fixtures with
L=2*3^(j-1), j=1,...,8, and the n=135 and n=1043199 calibration failures.
Both control maps retain their noncanonical cycles.

The default and --quick coverage are identical for this entry point.
It writes no files, uses exact standard-library integers, and keeps all
checks active under Python -O. Runtime is below a minute and memory below
1 GiB. Universal statements are proved algebraically on the proof page;
this finite domain is a cross-check, not their proof.
