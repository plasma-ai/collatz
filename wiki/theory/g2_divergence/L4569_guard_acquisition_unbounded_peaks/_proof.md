---
name: theory/g2_divergence/L4569_guard_acquisition_unbounded_peaks/_proof
title: Guarded joining ancestors can repay unbounded inverse-price peaks — proof
desc: Complete author-recorded argument with its exact ordinary-source scope.
tags: []
sources: []
created: '2026-10-27T03:43:21Z'
updated: '2026-10-27T03:43:21Z'
---

# Guarded joining ancestors can repay unbounded inverse-price peaks — proof

***

The inverse pair EO maps z to (4z-1)/3 and fixes1. The prefix
W_k=(EO)^(k-2) EEEOO has k odd steps and length2k+1, sends1 to3,
and has multiplier2^(2k+1)/3^k. At n=1+103*3^k*q every division is
literal: each prefix with o<=k differs from its integral path at1 by
103*2^ell*3^(k-o)*q. Its endpoint is

    r=3+103*2^(2k+1)*q.

An odd inverse sends z+1 to (2/3)*(z+1). Therefore s consecutive odd
inverses are literal precisely when3^s divides r+1. The congruence in
the statement is solvable because103*2^(2k+1) is a ternary unit; positive
even solutions exist by adding suitable multiples of3^s. The resulting
ancestor obeys

    x+1=(2/3)^s*(r+1),
    lambda=2*(4/3)^k*(2/3)^s.

Since2/3=35 mod103, 35^102=1 and35^89=99, one gets
x+1=4*99=87 mod103. The endpoint is odd, giving x=189 mod206.
Moreover r+1 is a positive multiple of3^s, so x+1>=2^s and x>=395.

During the EO repetitions the price increases by4/3 per complete pair;
the peak in EEEOO is at its third E. All subsequent O steps reduce it.
Thus the exact maximum is H_k=8*(4/3)^(k-2). Maximality of k gives
12<lambda<=16. As s tends to infinity, k tends to infinity, so H_k is
unbounded. These are exact inequalities, not decimal comparisons.

Put c=9/206. The forward replay from x to n gives
x+1<=lambda*(n+1) by monotonicity of K. Thus

    m+1=c*(x+1)+16*(c-1)<c*lambda*(n+1)
         <=(72/103)*(n+1).

The phase makes m integral, and x>=395 makes m positive. The strict bound
implies m<n. As k>=2, v2(r+1)=2, so v2(x+1)=s+2.
The constant16*(c-1)=-1576/103 has valuation3, whereas c*(x+1)
has valuation s+1>3. Hence v2(m+1)=3. This is current depth only.

For the untuned root take q=2. The W_k endpoint is
r=3+206*2^(2k+1)=1 mod3, making the next O illegal. Tuning q in
the constructed family changes the original root. It is not an operation
available at an already prescribed source.

The written algebra proves the all-parameter family. Four retained ordinary
fixtures separately reach1, but their convergence is not a premise of this
proof and is not asserted for every q. Their finite histories do not supply
cofinal paid outputs or full-depth exits on a fixed divergent source.
