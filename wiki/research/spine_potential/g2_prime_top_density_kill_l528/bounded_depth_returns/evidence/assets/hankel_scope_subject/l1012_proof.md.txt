---
name: theory/g2_divergence/L1012_shallow_pd_gap_depth_equivalence/_proof
title: Proof of bounded shallow-pd gaps and bounded depth
desc: |
  L1012: an eventual global depth ceiling is equivalent to the existence
  of a bounded-gap shallow-pd induction, with the shallow ceiling allowed
  to change. Deep excursions force long returns but no carry sign.
tags: []
sources: []
created: 2026-10-24T21:23:56Z
updated: 2026-10-24T21:23:56Z
---

# Proof of bounded shallow-pd gaps and bounded depth

***

Use the conventions of [[theory/g2_divergence/L1012_shallow_pd_gap_depth_equivalence/_index|the statement]].

For a sufficiently late time t, let a be the preceding selected
anchor. Then `0<=t-a<=L-1`, and its pd inequality gives

```text
3d_t <= 3d_a+2(t-a) <= 3V+2(L-1).
```

Conversely suppose the eventual ceiling B holds, and put
`R=floor(3B/2)`. For any time t on that tail, the score
`3d_(t+s)-2s` is negative when s>R and is nonnegative at s=0.
It therefore has a global maximum at an offset at most R.
A maximizing time u is pd: comparing its score with each later one
is exactly the defining pd inequality at u. Every interval [t,t+R]
on the tail contains such a time. In particular the interval beginning
one step after a pd time contains the next pd time within R+1 steps.
All these pd times have depth at most B.

For the final assertion, pd at a implies
`u-a>=3(D-V)/2`. At depth D, the next D odd shortcut steps reduce
the depth by one each. Thus times u through u+D-V-1 all have depth
strictly greater than V; the right shallow anchor must satisfy
`b-u>=D-V`. Adding the inequalities proves the claim. No sign of
the complete affine increment follows from this time estimate. ∎
