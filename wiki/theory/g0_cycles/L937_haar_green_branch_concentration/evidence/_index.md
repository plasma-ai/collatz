---
name: theory/g0_cycles/L937_haar_green_branch_concentration/evidence
desc: |
  Exact complete geometric address sums and conditional cylinder
  means at small depths, rational bounds for the s=3/2 Green
  concentration estimate, and the pole residues at finite levels.
tags: []
sources: []
created: 2026-10-21T12:58:24Z
updated: 2026-10-21T12:58:24Z
---

# theory/g0_cycles/L937_haar_green_branch_concentration/evidence

[[theory/g0_cycles/L937_haar_green_branch_concentration/_index|..]]

[[theory/g0_cycles/L937_haar_green_branch_concentration/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L937_haar_green_branch_concentration/evidence/main.py
```

Default and quick modes agree. The geometric sums use the exact
period of powers of two modulo each ternary conductor, paying all
exponents. Cylinder averages cover every residue through depth four
at geometric ratios one quarter and one third. Their common
depth-dependent scale cancels, so they test the conditional-address
identity without approximating an irrational exponent.

Additional rational checks test the full-tail algebra at convergent
geometric scales and the actual concentration bound for base exponent
three halves. Unit residues through ternary level seven test the
pole construction. The proof supplies all unbounded conclusions;
no check selects a positive integer with a large full Green branch.
No files are written, and execution takes seconds.
