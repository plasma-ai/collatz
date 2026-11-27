---
name: theory/models_computation/growing_burst_arithmetic/L8191_native_twisted_kernel_divisibility
title: "L8191: Native twisted-kernel divisibility with the original price"
desc: "Every native conductor enters a finite integer kernel certificate and its full primitive affine price."
tags: []
sources: []
id: "L8191"
statement: "Let n_0,...,n_J be one positive odd complete-burst Collatz prefix with k_i=v_2(n_i+1) and e_i=v_2(3^k_i(n_i+1)/2^k_i-1). Put z_i=n_i+1, p_i=3^k_i, q_i=2^(k_i+e_i), b_i=2^k_i(2^e_i-1), Pi_i=product_(j<i)(p_j/q_j), and D_i=z_i/Pi_i-z_0. For integers t>=1, n>=0 with n+t<=J, let a nonzero integer vector c satisfy sum_(i=0)^n c_i (Pi_i/Pi_(i+h)) b_(i+h)/p_(i+h)=0 for every 0<=h<t. Then E=sum_i c_i z_i equals sum_i c_i (Pi_i/Pi_(i+t)) z_(i+t) and is divisible by 2^s, where s=min_(c_i!=0)(v_2(abs(c_i))+sum_(j=i)^(i+t-1)(k_j+e_j)+v_2(z_(i+t))). Let D be a common positive integer denominator of Pi_i and Pi_i D_i, A=D sum c_i Pi_i, B=D sum c_i Pi_i D_i. If E!=0 and g=gcd(abs(A),abs(B)), then AZ+B at Z=z_0 equals DE and v_2(D)+s-v_2(g)-log2((abs(A)+abs(B))/g)<=log2(z_0)."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T07:07:29Z
---

# L8191: Native twisted-kernel divisibility with the original price

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8191_native_twisted_kernel_divisibility/_proof|_proof]]: Exact finite proof of twisted-kernel divisibility, the signed consumer and the full original price.

***

Let n_0,...,n_J be one positive odd complete-burst Collatz prefix with k_i=v_2(n_i+1) and e_i=v_2(3^k_i(n_i+1)/2^k_i-1). Put z_i=n_i+1, p_i=3^k_i, q_i=2^(k_i+e_i), b_i=2^k_i(2^e_i-1), Pi_i=product_(j<i)(p_j/q_j), and D_i=z_i/Pi_i-z_0. For integers t>=1, n>=0 with n+t<=J, let a nonzero integer vector c satisfy sum_(i=0)^n c_i (Pi_i/Pi_(i+h)) b_(i+h)/p_(i+h)=0 for every 0<=h<t. Then E=sum_i c_i z_i equals sum_i c_i (Pi_i/Pi_(i+t)) z_(i+t) and is divisible by 2^s, where s=min_(c_i!=0)(v_2(abs(c_i))+sum_(j=i)^(i+t-1)(k_j+e_j)+v_2(z_(i+t))). Let D be a common positive integer denominator of Pi_i and Pi_i D_i, A=D sum c_i Pi_i, B=D sum c_i Pi_i D_i. If E!=0 and g=gcd(abs(A),abs(B)), then AZ+B at Z=z_0 equals DE and v_2(D)+s-v_2(g)-log2((abs(A)+abs(B))/g)<=log2(z_0).

This is an author-recorded finite theorem, tier 0. The [complete proof](_proof.md) retains all denominators and both original coefficients. No cofinal gain or exclusion of divergence is asserted.

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/evidence/_index|exact finite evidence]] replays native prefixes, full integer kernels and source-zero lifts. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/_index|full-target sketch]] identifies the quantitative gap.

## Roadmap

Construct a useful nonzero direction with its native integer lift at unbounded dimensions. The finite divisibility theorem alone supplies no such estimate.
