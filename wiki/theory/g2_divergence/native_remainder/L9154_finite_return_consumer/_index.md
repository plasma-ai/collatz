---
name: theory/g2_divergence/native_remainder/L9154_finite_return_consumer
title: L9154 Finite native windows certify divergent shallow returns
desc: A finite count cone closed by a zero and an endpoint height payment bounds the complete future depth; consecutive product-gain windows supply divergence.
tags: []
sources: []
id: L9154
statement: |
  Let Z(t)=S^t(R), R>=2 an integer, where S(z)=3z/2 for even z and
  S(z)=(z+1)/2 for odd z. Let O(a,b) count even states at times a,...,b-1,
  and D(a)=sup_{h>=0}(3v2(Z(a+h))-2h). Fix nonnegative integers b,c and
  C=50+ceil((21/2)(b+c)). A window (a,N), N>=1, qualifies if:
  -b<=5k-O(a,a+7k)<=(4/3)k+c for every integer 0<=k<=floor(N/7);
  Z(a+N) is odd; Z(a+N)^3<=2^(2N+C); and
  3^O(a,a+N)>=2^(N+1). Every qualifying window satisfies D(a)<=C
  and Z(a+N)>=2Z(a). If t_0>=0 and t_{j+1}>t_j form an infinite
  sequence for which every (t_j,t_{j+1}-t_j) qualifies with the same b,c,
  then Z(t) tends to infinity and has cofinal pd times, defined by
  D(t)=3v2(Z(t)), of depth at most floor((C+3)/3).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T15:40:00Z
updated: 2026-10-28T15:56:01Z
---

# L9154 Finite native windows certify divergent shallow returns

[[theory/g2_divergence/native_remainder/_index|..]]

[[theory/g2_divergence/native_remainder/L9154_finite_return_consumer/_proof|_proof]]: A zero endpoint closes the observed runs, its height bounds the unobserved tail, and positive forcing converts repeated product gains to actual divergence.

***

The [[theory/g2_divergence/native_remainder/L9154_finite_return_consumer/_proof|proof]]
uses finite observations of one literal orbit to certify its entire future
discounted depth. Growth has a separate product payment. The count slope
$4/3$ is therefore allowed even though it exceeds the growth threshold in
[[theory/g2_divergence/native_remainder/L9139_count_cone_consumer/_index|L9139's all-future count-cone consumer]].
Both arguments use the same seven-step run packing; the present proof
re-derives it and the elementary envelope lemma.

**Standing.** Author-recorded, tier 0. No independent review, formal
verification, or proof that any chosen smaller original supplies an
infinite chain is asserted. The full-future cutoff uses $27<32$, and
product gain forces value gain through the positive additive term.

**How to verify.** Read the analytic proof and run, from the repository root:

    uv run --no-sync python wiki/research/g2_native_remainder/native_returns/evidence/main.py

The [[research/g2_native_remainder/native_returns/evidence/_index|exact evidence]]
checks actual finite windows, the complete return graphs of three
retained outputs, finite-word packing, native affine states, and the
arithmetic controls. It does not prove the infinite supplier.

## Roadmap

The conditional theorem is closed at author standing. The
[[research/g2_native_remainder/native_returns/supplier|native-return supplier]]
still needs a fixed original-dependent budget and infinitely many
qualifying consecutive returns. Applying the binary construction to
arbitrary H2 sources is a separate gap.
