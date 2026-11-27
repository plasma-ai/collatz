---
name: theory/spine_potential/L10841_undamped_window_occupation/_refutation
desc: "Every original power of two enters the sampled 1,2 cycle, whose undamped weighted occupation is infinite."
tags: []
sources: []
created: 2026-10-28T21:08:54Z
updated: 2026-10-28T21:08:54Z
---

# theory/spine_potential/L10841_undamped_window_occupation/_refutation

***

**Verification.** Author-recorded direct argument; finite checks only
confirm representative integer paths. The actual damped occupation
and complete source-weighted Green estimate are not refuted.

For every K>=1, m=2^K belongs to B_K and its first K steps are even,
so R(m)=1. The convention ell(1)=1 gives R(1)=2 and R(2)=1.
Hence this one original source contributes infinitely many positive
terms (g+1)^(21/50) to each of N(K,0) and N(K,1). The proposed sum
is infinite for every K.

If d(x)=[lambda_ell(x)(x) x/R(x)]^(1/4) and
D_g(m)=product_(i<g)d(R^i m), the correct diagonal normalization is

```text
lambda_tau_g(m)^(1/4)=D_g(m)(R^g(m)/m)^(1/4).
```

Removing D_g destroys the geometric cycle payment. Keeping it, or
using the linear diagonal consumer of L10835, avoids this specific
false occupation bound. The
[[research/spine_potential/late_source_green/diagonal_charge/failed_reductions|repaired weighted occupation formulation]]
states the remaining unknown input.
