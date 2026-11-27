---
name: theory/g2_divergence/L4937_state_dependent_original_run_clearing
title: "State-dependent clearing of one originally paid source"
desc: "An exact run recurrence retains the integer comparison term and primitive ternary conductor; cofinal growing guards imply divergence and bounded original normalized deposits."
tags: []
sources: []
id: L4937
statement: |
  Retain the positive original m from first-run stripping in L4936.
  At a maximal I/J run cut write Y=(3^e/2)X+b, p=-4 or -6 for
  I or J, and B=b+(3^e/2)p-1. Its reduced denominator is
  3^q, q=max(-e,0). If the rational native B orbit has word w and
  value C after 3r steps, the opposite run has e'=e+O(w)-2r,
  p'=-10-p and B'=C+((p'-p)/2)3^e', with the same primitive law.
  Let K,A be B's first integer time and value and N=3^max(e,0).
  If K<=3r, the actual source follows its q-odd clearing word and
  Y_c=A+1+N(X-p)/2^(K+1)=a_c X_c+b_c, where
  a_c=N/(2*3^o), b_c=A+1-a_c p_K and p_K in {-4,-6,-9}.
  The local formula also applies whenever X-p=8^r u with positive even u.
  For h=3r-K>=3, |b_c|/(a_c X_c) <=
  (|A+1|/N+9/2)/(2^h-9/2). Both original clocks, a0=2^(-k-1),
  and a=a0 Q/P are retained. If an ordinary whole I/J input has
  cofinal clearings with 2^h>2^j(|A+1|/N+9/2)+9/2 for j tending
  to infinity, this same original source diverges and its original
  completion satisfies C'_infinity=a0 C_infinity<infinity.
  No arbitrary-input supply of these guards or source H2 is asserted.
status: proved
tier: 0
depends_on: ["L4936"]
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T02:46:39Z
---

# State-dependent clearing of one originally paid source

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4937_state_dependent_original_run_clearing/_proof|_proof]]: An exact run recurrence retains the integer comparison term and primitive ternary conductor; cofinal growing guards imply divergence and bounded original normalized deposits.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent
verification or formalization is claimed. Its conclusions have exactly the
conditional and finite scope in the statement. L528 remains open.

**Dependency roles.** [[theory/g2_divergence/L4936_first_run_paid_sources/_index|L4936]] supplies the fixed paid source and literal first-run guards.

## How to verify

Read the proof and run the [[research/g2_original_source_carry/run_clearing/evidence/_index|exact evidence and its declared domains]]
from the repository root:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/run_clearing/evidence/main.py
```

## Roadmap

[[research/g2_original_source_carry/run_clearing/_index|The current original-source sketch]]
keeps arbitrary-H2 acquisition and cofinal complete source depth separate.
The stated proposition has no missing proof step; neither those open inputs
nor the global target is claimed here.

The cofinal hypothesis has no whole positive I/J realization for this
stripped source: [[theory/g2_divergence/L11541_stripped_source_carry_floor/_index|L11541]]
proves a strictly positive relative-carry floor depending on the fixed input.
This does not change the local formulas or the conditional implication.
Bounded positive residual remains a distinct open repair.
