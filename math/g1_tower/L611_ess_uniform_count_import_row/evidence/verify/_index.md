---
name: g1_tower/L611_ess_uniform_count_import_row/evidence/verify
desc: |
  The keeper harness of the pooled independent docket pass whose
  adversarial audit adjudicated the pre-repair card refuted-as-stated
  -- the digest-authenticated Evertse 2004 carrier prints {1..r}, not
  {1..n}, in eq (1.3), so the card's "same nondegeneracy convention"
  note was false -- while the ESS Theorem 1.1 import, the
  Evertse-Gyory precursor, the B_W specialization, and the count-only
  scope survived; the repaired card consumed those findings.
tags: []
sources: []
created: 2026-07-30T19:22:50Z
updated: 2026-07-30T19:22:50Z
---

# g1_tower/L611_ess_uniform_count_import_row/evidence/verify

[[g1_tower/L611_ess_uniform_count_import_row/evidence/_index|..]]

[[g1_tower/L611_ess_uniform_count_import_row/evidence/verify/main.py|main.py]]: The structurally disjoint checker: reconstructs the ESS exponent by
prime-factor synthesis and a balanced product tree, proves the W=1
tuple-group rank three by fraction-free elimination, and generates the
standing saturation hops by closed-form anchor jumps rather than
shortcut-orbit walking, with three named mutation failing inputs.

***

Exact rerun from this directory:

```sh
python3 main.py --saturation-max-n 2000 --max-factor-w 4
```

GREEN prints `checks: 9/9` and `RESULT PASS` with exit code 0, listing
all twelve saturation rows 2^N-1, 2^N-3, 2^N-5 for
N in {64, 257, 1024, 2000}. The named failing inputs — `--mutation
rank-two` (advertise rank two at W=1), `--mutation n-ge-3` (impose the
forbidden n >= 3 restriction), `--mutation carry-sign` (reverse the
normalized Mersenne carry) — each print `RESULT FAIL` and exit nonzero.
All decisions use exact `int` or `fractions.Fraction`.
