---
name: theory/g2_divergence/L887_farey_source_linear_window_escape/evidence
desc: |
  Exact finite checks of signed polynomial divisibility, negative shifts,
  mechanical rotations, original right/left anchors and positive actual
  prefixes. No finite check asserts the limiting gcd theorem.
tags: []
sources: []
created: 2026-10-21T05:17:07Z
updated: 2026-10-21T05:17:07Z
---

# theory/g2_divergence/L887_farey_source_linear_window_escape/evidence

[[theory/g2_divergence/L887_farey_source_linear_window_escape/_index|..]]

[[theory/g2_divergence/L887_farey_source_linear_window_escape/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L887_farey_source_linear_window_escape/evidence/main.py
```

The driver uses stdlib exact integers and fractions and the shared
Checker. It writes no files and normally finishes in several seconds.
Default and `--quick` have the same domain: the first at most 24
Stern--Brocot mediants for log_2 3 with K<=1000, retaining D>1;
this gives 16 cells through K=971. It checks repetitions 1 through
6, all binary rotations for A<=32 and cuts 0, 1, A//3, A//2,
A-1 otherwise. It reconstructs the three signed representatives
y_0+mD, m=-1,0,1, and follows every branch whenever the resulting
start is positive. Both signs are also checked on each literal
three-point window and on 800 address/shift grid points, including
negative exponents. A named (19,12) control rejects omission of the
sign, a changed address and a changed three-shift.

These are correlated deterministic algebraic controls. They establish
neither the published gcd theorem nor the exceptional-set descent,
asymptotic floor, or existence of a divergent orbit. Those statements
are respectively an imported result, the author's proof, and an open
dynamical obligation. Checks remain active under `python -O`.
