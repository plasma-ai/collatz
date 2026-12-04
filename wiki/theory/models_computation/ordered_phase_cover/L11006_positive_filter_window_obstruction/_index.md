---
name: theory/models_computation/ordered_phase_cover/L11006_positive_filter_window_obstruction
desc: "Positive cumulative feasibility is independent of the window cut; an exact 17-phase source admits seven cancelled times and forbids eight."
tags: []
sources: []
id: L11006
statement: |
  Let r,A be positive integers with gcd(r,A)=1 and 0<=L<=r.
  In the real algebra R[Y]/(Y^r-1/2), fix f. Existence of a nonzero
  coefficientwise nonnegative R for which fR vanishes on L consecutive
  temporal coordinates Aj mod r is independent of the starting time.
  For r=17, A=27, J={2,4,7}, P_q=1-1_J(q)/2 and f=(1-Y)P,
  the largest such L is exactly seven. The associated complete positive
  rational 3x+1 word has proper original denominator, so this is an
  obstruction to that filter cone, not to an ordinary-source-only assertion.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T01:37:55Z
updated: 2026-10-29T01:46:18Z
---

# theory/models_computation/ordered_phase_cover/L11006_positive_filter_window_obstruction

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L11006_positive_filter_window_obstruction/_proof|_proof]]: Proof with full original conductor, exact hypotheses and control scope.

***

Let r,A be positive integers with gcd(r,A)=1 and 0<=L<=r.
In the real algebra R[Y]/(Y^r-1/2), fix f. Existence of a nonzero
coefficientwise nonnegative R for which fR vanishes on L consecutive
temporal coordinates Aj mod r is independent of the starting time.
For r=17, A=27, J={2,4,7}, P_q=1-1_J(q)/2 and f=(1-Y)P,
the largest such L is exactly seven. The associated complete positive
rational 3x+1 word has proper original denominator, so this is an
obstruction to that filter cone, not to an ordinary-source-only assertion.

**Standing:** proved, tier 0 (author-recorded). No independent examination
or kernel construction is claimed. Published-source qualifications in the
proof remain part of this warrant.

**Significance:** Positive cumulative feasibility is independent of the window cut; an exact 17-phase source admits seven cancelled times and forbids eight.

**Dependency roles.** The proof uses direct twisted multiplication and explicit rational arithmetic; no prior claim is needed.

The [proof](_proof.md) gives the argument and its exact limits. The
[[research/models_computation/ordered_phase_cover/evidence/_index|shared exact replay]] retains the complete words,
all required integer vectors, the finite reductions and native controls.
Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/ordered_phase_cover/evidence/main.py
```

## Roadmap

The stated result is closed at author level. The
[[research/models_computation/ordered_phase_cover/sketch|complete cycle-exclusion sketch]] keeps the uniform
filter-existence, all-height and ordinary-unit descent obligations open.
