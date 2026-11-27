---
name: theory/models_computation/L11880_affordable_kernel_recurrence_stitching
desc: "Complete affordable native kernels force compatible rational recurrences across connected prefix scales; the required chain supplier remains open."
tags: []
sources: []
id: L11880
statement: |
  Let r=9/8 and suppose one positive integer g_0 has an infinite native
  path 8g_(j+1)=9g_j+e_j with e_j in {0,1}. For m,n>=1 define
  Q_(i,j)=e_(i+j+1)-e_(i+j), 0<=i<m,0<=j<n, and
  B_(m,n)=8^m/[(r^n-1)(g_0+1)+2n]. If ker(Q) over Q has a spanning
  family of integer vectors of coefficient height strictly below B_(m,n),
  then delta_j=e_(j+1)-e_j has a rational continuation of order q<=m
  agreeing for n+q-1 terms. Two such continuations at (m,n),(mprime,nprime)
  coincide whenever n>mprime and nprime>m. Consequently there is no
  unbounded chain of these complete affordable original-prefix kernels
  with n_i>m_(i+1) and n_(i+1)>m_i and unbounded agreement lengths:
  such a chain would force eventual digit periodicity, which a positive
  ordinary integer native path cannot have. This is a conditional
  obstruction; construction of the chain is not asserted.
status: proved
tier: 0
depends_on: [L11873]
created: 2026-10-29T18:14:19Z
updated: 2026-10-29T18:23:54Z
---

# theory/models_computation/L11880_affordable_kernel_recurrence_stitching

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11880_affordable_kernel_recurrence_stitching/_proof|_proof]]: Affordable complete native kernels yield rational continuations that coincide across paid overlapping prefix scales.

***

**Standing.** Author-recorded conditional proof, tier 0. No infinite native
exclusion, Collatz boundedness result or strict-weakness claim is asserted.
The complete argument is in [_proof.md](_proof.md).

**Dependency roles.**
[[theory/models_computation/L11873_overlap_native_filter_family/_index|L11873 supplies divisibility of each entrance difference and its signed coefficient-height bound]].
The theorem uses one unchanged original source at every prefix.

The
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/_index|research owner states the missing binary completion supplier and exact first tests]].

## How to verify

Read the full proof and L11873's stated finite estimate. The research
owner's evidence replays finite calibrations; it does not replace the
proof or establish the missing universal hypothesis.

## Roadmap

The conditional implication is complete at author standing. Complete
affordable kernels on connected unbounded prefix scales remain unproved.
