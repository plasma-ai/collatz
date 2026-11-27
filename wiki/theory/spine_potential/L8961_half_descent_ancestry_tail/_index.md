---
name: theory/spine_potential/L8961_half_descent_ancestry_tail
desc: "An explicit tail bounds omitted original-source ancestry in any fixed reset band, including unknown unfinished ancestors."
tags: []
sources: []
id: L8961
statement: |
  Let s=1/4, v(n)=2^v_3(n+1)/(n+1)^(5/4), b=sum_j Q^j v and
  b_M=sum_j Q^j(v*1_[1,M]) for L8953's completed half-descent transfer.
  For integer k>=0, integer M>=2^(k+1)-1, and bounded nonnegative f
  supported on B_k={n:2^k<=n<2^(k+1)},
  sum_(n in B_k)(b(n)-b_M(n))f(n)
   <= [4/(1-2^(-2s))]*sup_(B_k)f*2^(s(k+1))*M^(-2s).
  The bound includes all completed ancestry and assumes no completion
  of any unfinished half descent.
status: proved
tier: 0
depends_on: [L8953]
created: 2026-10-28T00:00:00Z
updated: 2026-10-31T20:24:32Z
---

# theory/spine_potential/L8961_half_descent_ancestry_tail

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8961_half_descent_ancestry_tail/_proof|_proof]]: A one-visit reset-band inventory bounds every omitted original ancestor by its full-path carry price.

***

**Dependency roles.**
[[theory/spine_potential/L8953_half_descent_green_identity/_index|L8953 supplies the nonnegative ancestry expansion and strictly decreasing reset sources]].

The [proof](_proof.md) uses the unchanged original price, at most one
visit to a reset band, and positive affine carry along the full path.
This distinguishes finite-original-source diagnostics from complete b.

**Standing.** Author-recorded, tier 0. The
[[research/spine_potential/late_source_green/labelled_windows/diagnostics|finite incoming-measure experiment]]
uses this bound to assess its omitted ancestry; its displayed floating
numbers are not certified intervals.

## Roadmap

The bound is proved. A maximum cost can make it too coarse
to close the full late-head norm; a sharper cost/ancestry correlation
remains open.
