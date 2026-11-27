---
name: theory/g0_cycles/L8632_seeded_small_carry_restart
desc: "An ordinary seeded continuation leaves the strong carry subcone at its first buffered precision release while staying far inside the required cone."
id: L8632
statement: |
  For every positive ordinary paired path from a crossing seed in the
  C=2 right-T family, let its first negative state have debt e=24m+3,
  m>=1, carry -M0 with M0=(2*2^e+103)/17, and left phase B or T.
  If the left first takes a one after j twos, then at the first accepted
  cut with Q=B-e-2j>2, where B is the actual right division sum,
  the carry satisfies M<2^d. Thus the small-carry entrance condition
  can always be restarted at that buffered release.
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T10:40:00Z
updated: 2026-10-29T10:53:49Z
---

# theory/g0_cycles/L8632_seeded_small_carry_restart

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8632_seeded_small_carry_restart/_refutation|_refutation]]: An ordinary seeded continuation leaves the strong carry subcone at its first buffered precision release while staying far inside the required cone.

[[theory/g0_cycles/L8632_seeded_small_carry_restart/evidence/_index|evidence/]]: Exact arithmetic replay for L8632.

***

**Standing.** Refuted at author standing, tier 0, in [_refutation.md](_refutation.md). No independent verification, universal seeded bound or nontrivial-cycle exclusion is claimed.

The refutation uses one explicit positive ordinary seed and its full native path; no rational center or separate residue choices supply the witness.

The [[research/g0_cycles/nonone_returns/seeded_resets/paid_windows|division-budget argument]] and
[[research/g0_cycles/nonone_returns/seeded_resets/residual_covers|residual-cover account]] explain the use and the
remaining source-conditioned gap. An ordinary open pair supplies no closed
source conductor. Primitive source minimality is not invoked by this claim.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8632_seeded_small_carry_restart/evidence/main.py
```

The [[research/g0_cycles/nonone_returns/seeded_resets/evidence/_index|shared evidence account]] states the complete
checked domains. The program reconstructs its certificates and witnesses;
saved output is not an input. The symbolic argument supplies the infinite
quantifiers, with any finite residue exhaustion explicitly identified.

## Roadmap

The stated refutation is complete at
author standing. The remaining residual branches and cumulative height price
are open in the [[research/g0_cycles/nonone_returns/seeded_resets/residual_covers|continuation argument]].
