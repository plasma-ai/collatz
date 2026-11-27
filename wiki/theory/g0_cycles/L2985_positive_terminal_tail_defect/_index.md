---
name: theory/g0_cycles/L2985_positive_terminal_tail_defect
desc: "An actual expanding-block path in a positive invariant interval gives a paid nonzero closed-source defect."
tags: []
sources: []
id: L2985
statement: >-
  Let P(x)=ax+b and Q(y)=gy+d be actual finite unit shortcut contexts with a,g>0, and let n be an integer with P(n)=u and Q(v)=n. Take N eight-row blocks each having six odd rows and numerator B in the full 28-block alphabet, followed by E>=0 zero rows. Set rho=729^N/2^(8N+E), lambda=ag rho, and C_0=v/rho-u. Suppose 0<lambda<1, C_0 belongs to I=[665/473,2660/473], and the actual chosen digits give C_(j+1)=(729 C_j-B_j)/256 in I for j=0,...,N-1. The fixed source m of the complete concatenation obeys n-m=g 2^(-E) C_N/(1-lambda)>0. If g 2^(-E)(2660/473)/(1-lambda)<1, then m is not an integer. The inverse branch intervals cover I, so every C_0 in I has such finite paths.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T19:35:08Z
---

# theory/g0_cycles/L2985_positive_terminal_tail_defect

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2985_positive_terminal_tail_defect/_proof|_proof]]: An actual expanding-block path in a positive invariant interval gives a paid nonzero closed-source defect.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the
stated implication with its hypotheses. No independent review or resolution
of the full positive-cycle target is asserted.

**Conventions.** Unit shortcut rows are x/2 at even labels and (3x+1)/2 at
odd labels. Positive odd exponents e record the complete divisions between
consecutive odd labels. Every cyclic context includes its actual closing seam.
Ordinary means every label is an integer; a rational source need not be ordinary.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/contextual_heights/evidence/main.py
```

The [[research/g0_cycles/cyclic_lag_minors/contextual_heights/evidence/_index|evidence owner]] specifies exact inputs, arithmetic, coverage and limitations.
The written argument supplies the universal deduction.

## Roadmap

The stated result has no open mathematical obligation at author standing.
[[research/g0_cycles/cyclic_lag_minors/contextual_heights/_index|The source-selection sketch]] explains why its full-target application remains open.
