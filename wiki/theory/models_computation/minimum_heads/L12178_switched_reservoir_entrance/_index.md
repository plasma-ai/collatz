---
name: theory/models_computation/minimum_heads/L12178_switched_reservoir_entrance
desc: "A switched reservoir gives paid entrances with arbitrary future continuation."
tags: []
sources: []
id: L12178
statement: |
  For shortcut Collatz let A=110, B=101. Let W begin B, N=3|W|,
  O=2|W|, and let a binary word H have length N-1, j odd letters and
  T_H(-1)=T_W(-5) as formal affine maps evaluated at those values.
  For M>=3 with ell=2M+O-j>=0 and a=M-O+j+1>=1, every positive
  ordinary source beginning A^M W admits the positive integer
  b=(n+5)/2^a-1 with complete head 1^ell H into T_(A^M W)(n).
  The head has the same odd count and a fewer steps than the source.
  If that source diverges with finite positive completion, L(b)=2^(-a)L(n).
  In particular W=BAABBBABBAAAABBAABABAABB and the 71-bit head in
  the proof with 46 odd letters give b=2^(1-M)(n+5)-1 for every M>=3.
  No global least divergent completion pair has one of these prefixes;
  no coverage of all Z9 words is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T21:14:16Z
updated: 2026-10-29T21:14:16Z
---

# theory/models_computation/minimum_heads/L12178_switched_reservoir_entrance

[[theory/models_computation/minimum_heads/_index|..]]

[[theory/models_computation/minimum_heads/L12178_switched_reservoir_entrance/_proof|_proof]]: Complete switched-reservoir proof with native admission and original prices.

***

A switched reservoir gives paid entrances with arbitrary future continuation.

[[theory/models_computation/minimum_heads/L12178_switched_reservoir_entrance/_proof|The complete author argument]] gives the hypotheses,
native guards, original prices and limitations.

## Standing and verification

Author-recorded, tier 0. No independent review or formal verification is
claimed. [[research/minimum_source_descent/conditioned_heads/evidence/_index|The exact evidence]] checks the retained
finite inputs and ordinary histories; the all-order deductions remain in
the proof. From the repository root:

```sh
uv run --no-sync python -O wiki/research/minimum_source_descent/conditioned_heads/evidence/main.py
```

## Roadmap

The stated result is closed at author standing.
[[research/minimum_source_descent/conditioned_heads/_index|The conditioned-head sketch]] retains the coverage and
ordinary-source obligations that this result does not discharge.
