---
name: theory/spine_potential/L8956_paid_half_descent_windows
desc: "All post-reset first size windows are paid, with geometric band decay and an exact labelled late boundary."
tags: []
sources: []
id: L8956
statement: |
  Use b,g,sigma and C_B from L8953. For n>=2 put h(n)=floor(log_2 n), A(n)=sum_(0<=t<min(h(n),sigma(n)))lambda_t(n)^(1/4). Then A(n)<10n^(3/20), sum_(n>=2)b(n)A(n)<infinity, and each band [2^k,2^(k+1)), k>=1, contributes at most 10C_B 2^(3/20)2^(-k/10). For sigma(n)>h(n), put z(n)=T^h(n)(n), r(n)=b(n)lambda_h(n)(n)^(1/4) and ell(n)=sum_(j>=0:h(n)+j<sigma(n))lambda_j(z(n))^(1/4). Then the full fixed-v Green norm equals b(1)g(1)+sum_(n>=2)b(n)A(n)+sum_(n>=2:sigma(n)>h(n))r(n)ell(n), with the first two terms finite and all sums nonnegative. The outgoing labelled measure has tail sum_(n>=R:sigma(n)>h(n))r(n)<=C_B 2^(3/20)R^(-1/10)/(1-2^(-1/10)), R>=2. Finiteness of the last head-cost sum is not asserted.
status: proved
tier: 0
depends_on: [L8953]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T12:26:00Z
---

# theory/spine_potential/L8956_paid_half_descent_windows

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8956_paid_half_descent_windows/_proof|_proof]]: All post-reset first size windows are paid, with geometric band decay and an exact labelled late boundary. Complete argument and scope.

***

[[theory/spine_potential/L8953_half_descent_green_identity/_index|The complete incoming source moments]]
pay these windows after every reset, including resets arbitrarily late
in the original orbit. Each outgoing atom retains its head's threshold
n/2 and its original label. Resetting that threshold at z(n) would
change the unproved remainder.

## Roadmap

The paid terms and exact boundary are proved. The
[[theory/spine_potential/L8957_late_head_summability/_index|labelled late-head norm]]
is the remaining open estimate.

The [complete argument](_proof.md) gives the stated scope.

## Verification

Author-recorded only. The analytic argument carries its universal
quantifiers; the
[[research/spine_potential/late_source_green/half_descent/evidence/_index|exact finite checks]]
reconstruct the specified witnesses and boundaries. They do not establish
any open global Green norm. No independent review or Lean warrant is asserted.
