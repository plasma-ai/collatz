---
name: theory/spine_potential/L10869_joint_likelihood_bound
desc: "The full original-weight 28-window likelihood has a passing finite first test and an open uniform band bound."
tags: []
sources: []
id: L10869
statement: |
  For T,R,ell,w,B_H,W_H as in L10864, set
  q(x)=(3/2)^o_ell(x)(x)/(5/4)^ell(x),
  J_(H,G)=sum_(z in B_H)w(z)product_(i<G)q(R^i(z)).
  There exist C<infinity and an infinite set S of positive band indices
  such that J_(H,28)<=C W_H2^(H/4) for all H in S.
status: open
depends_on: []
created: 2026-10-29T04:27:30Z
updated: 2026-10-29T04:27:30Z
---

# theory/spine_potential/L10869_joint_likelihood_bound

[[theory/spine_potential/_index|..]]

***

**Standing.** Open. No uniform proof or refutation is supplied.

The conditional consumer is [[theory/spine_potential/L10868_joint_likelihood_consumer/_index|L10868]]. Its paid first-window exponent is
strictly below 1/6, so the stronger continuation estimate
J_(H,28)/J_(H,1)<=C2^(H/12) on infinitely many H would suffice.
Neither estimate is proved or refuted. They retain the original z,w(z)
and all 28 actual windows, including every post-exit term.

Complete B_8 through B_16 tests give J_(H,28)/W_H between about 0.24
and 0.42, and the continuation ratio below one, in floating arithmetic.
Exact paths, clocks and original valuations are retained for 13,20,27,31,
81809,63728127, all-odd sources and the declared mixed valuation panel.
No infinite-band or all-source conclusion follows from this test.

Pointwise domination by any polynomial valuation profile is refuted in
[[theory/spine_potential/L10875_sampled_likelihood_profile_domination/_index|L10875]]. The size-only Holder calculation in [[theory/spine_potential/L10881_sparse_source_holder_barrier/_index|L10881]] has no strict gain.
Both failures leave open an aggregate estimate on the actual labelled
continuation law; neither is a refutation of this finite-depth supplier.

**Significance.** [[research/spine_potential/late_source_green/source_paid_returns/_index|The source-paid return sketch locates this result, its controls and its remaining gap]].

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/source_paid_returns/evidence/_index|the exact scope of the portable evidence]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/source_paid_returns/evidence/main.py
```

Finite diagnostics do not prove uniform suppliers or confer independent standing.

## Roadmap

Prove or refute the stated estimate while retaining its actual source labels and quantifiers.
