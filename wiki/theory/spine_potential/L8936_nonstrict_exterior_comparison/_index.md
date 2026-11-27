---
name: theory/spine_potential/L8936_nonstrict_exterior_comparison
desc: "Refuted non-strict depth-16 exterior comparison, defeated by one exact positive source that remains exterior."
tags: []
sources: []
id: L8936
statement: |
  For shortcut T, tau(m)=max(1,floor(log_2 m)), R(m)=T^tau(m)(m), lambda_t(m)=3^o_t(m)/2^t, L_n(m)=lambda_(sum_(i<n)tau(R^i(m)))(m)^(1/4), and v(m)=2^v_3(m+1)/(m+1)^(5/4), one has sum_(m>=3:R^16(m)=y) v(m)L_16(m)<=v(y) for every integer y>=3.
status: refuted
tier: 0
depends_on: [L8933]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T05:32:25Z
---

# theory/spine_potential/L8936_nonstrict_exterior_comparison

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8936_nonstrict_exterior_comparison/_refutation|_refutation]]: One exterior source refutes the entire depth-16 row bound by exact integer replay.

***

For shortcut T, tau(m)=max(1,floor(log_2 m)), R(m)=T^tau(m)(m), lambda_t(m)=3^o_t(m)/2^t, L_n(m)=lambda_(sum_(i<n)tau(R^i(m)))(m)^(1/4), and v(m)=2^v_3(m+1)/(m+1)^(5/4), one has sum_(m>=3:R^16(m)=y) v(m)L_16(m)<=v(y) for every integer y>=3.

This is NS16, a sufficient condition for the
[[theory/spine_potential/L8935_finite_potential_source_consumer/_index|conditional finite-potential consumer]].
Whether this sufficient condition is necessary for L529 is unknown;
no equivalence or strictness is claimed.
No keystone classification or independent standing is claimed. The
[[theory/spine_potential/L8933_exact_size_renewal_kernel/_index|exact guarded kernel]]
fixes every original source and its actual future. The coefficient is never
killed at a stopping event.

## Verification

The [refutation](_refutation.md) is author-recorded, tier 0. The source
193750432677795965819 reaches 39191921826368811259324 after sixteen
renewals, with 661 odd steps and 1040 total steps. Every renewal point is
exterior, and this one source term already exceeds v at the endpoint.
No independent verification or Lean warrant is claimed. The
[[theory/spine_potential/L8939_complete_small_endpoint_rows/_index|complete incoming rows through endpoint 40]]
are below one half, including their infinite source tails. Other retained
panels are lower-bound falsification tests and do not certify a full row.

## Roadmap

The statement is refuted. Its sufficient finite-window version NSW16 also
fails at the same source and endpoint. The conditional implication L8935
remains valid, with a false hypothesis. The
[[research/spine_potential/late_source_green/maximum_envelope|maximum-envelope replacement]]
retains arbitrary nonlocal corrections and each source's full sampled future;
its infinite norm is open.
