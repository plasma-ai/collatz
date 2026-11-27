---
name: theory/g0_cycles/L2457_preceded_double_return_descent/evidence
desc: "Exact finite obligations and sign or multiplier controls for L2457."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T01:24:51Z
---

# theory/g0_cycles/L2457_preceded_double_return_descent/evidence

[[theory/g0_cycles/L2457_preceded_double_return_descent/_index|..]]

[[theory/g0_cycles/L2457_preceded_double_return_descent/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2457_preceded_double_return_descent/evidence/main.py
```

Default and `--quick` have identical scope. The entry point replays
all twenty literal rows, every legal four-symbol context and fifth-symbol continuation, and all forty-eight boundary inequalities.
It also retains the native positive 3x-1 cycles through 5 and 17 and
positive 5x+1 cycles through 13 and 17. Allow a few seconds and less than
256 MiB. No cached success output is accepted.

The exact shared arithmetic is in
[[research/g0_cycles/integral_return_folding/evidence/util/return_certificates.py|return_certificates.py]].
