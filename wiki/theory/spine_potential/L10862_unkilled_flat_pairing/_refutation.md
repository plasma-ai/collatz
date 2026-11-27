---
name: theory/spine_potential/L10862_unkilled_flat_pairing/_refutation
desc: "An exact first exit followed by a rebound defeats the un-killed flat pairing."
tags: []
sources: []
created: 2026-10-29T01:24:48Z
updated: 2026-10-29T01:24:48Z
---

# theory/spine_potential/L10862_unkilled_flat_pairing/_refutation

***

**Verification.** Author-recorded exact counterexample; no independent review.

Take z=81809. Its first size window has length 16 and eight odd inputs,
and the next window has length 12 and twelve odd inputs:

```text
R(81809)=8191, R(8191)=1062881.
```

Since 2*8191<=81809, gamma(z)=1. Thus Psi_0(z)=1 and Psi_2(z)=0.
But 1062881>81809 implies h(z)>1/5>0. The claimed inequality at g=0
therefore has positive left side and zero right side. The same windows
have homogeneous multiplier 3^20/2^28>1, so dropping the first-exit guard
also creates an unpaid positive multiplier charge.

The valid repair retains g+2<gamma(z) on every positive charge. When
the head has exited, the exact two-age defect is negative, and the
rebounding future cannot restore the old head. The
[[research/spine_potential/late_source_green/finite_horizon/failures|killed multiplier identity and its remaining source estimate]]
retain this distinction. A single-source counterexample does not refute
an aggregate band inequality proved by another argument.

The evidence entry point reconstructs both integer windows and checks
their lengths, odd counts, first exit, and rebound directly.
