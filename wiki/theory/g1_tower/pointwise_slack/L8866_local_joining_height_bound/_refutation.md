---
name: theory/g1_tower/pointwise_slack/L8866_local_joining_height_bound/_refutation
desc: |
  Consecutive equal clocks and unit tolls yield an exact ordinary-source counterfamily to the local height payment.
tags: []
sources: []
created: 2026-10-28T15:26:19Z
updated: 2026-10-28T15:26:19Z
---

# theory/g1_tower/pointwise_slack/L8866_local_joining_height_bound/_refutation

***

For any integer k>=2 take D_0=K_0=k, D_1=K_1=k+1 and C_0=C_1=1.
Choose M in the residue class

```text
3^(2k+1) M+3^(k+1)+2^k =2^(2k+1) modulo 2^(2k+2).
```

It has a unique odd representative in (0,2^(2k+2)); add the modulus
once if this representative is divisible by three. The complete
numerator then has exact dyadic valuation 2k+1, so the terminal bank
is a positive odd integer. Reducing the same congruence modulo
2^(k+1) shows 3^k M+1 has exact valuation k, so the intermediate bank
is also a positive odd integer. Both banks are prime to three by their
edge equations. The original tolls are units and satisfy every floor.

On an equal-clock prefix, divide the affine expansion by 3^B_j to get
m_j/(3/2)^B_j=M+sum_(i<j) C_i 2^B_i/3^B_(i+1).
Here that sum is less than sum_(l>=1)(4/9)^l=4/5. Since M>=1,
m_j<2M(3/2)^B_j, giving the required c=1 envelope.

Put q_k=3^k-2^k. Its gcd with q_(k+1) is one, since a common divisor
divides q_(k+1)-3q_k=2^k and both numbers are odd. Therefore the
fixed-point difference has reduced numerator and denominator

```text
p=-2(3^k-2^(k-1)), q=q_k q_(k+1),
out(p)=3^k-2^(k-1), H=q_k q_(k+1).
```

The displayed H is the denominator for k>=2: q_k>=5 and
q_(k+1)>=19 imply their product exceeds 2(q_(k+1)-q_k).
With a=log2(3),

```text
log2 out(p)=a k+o(1), log2 H=a(2k+1)+o(1).
```

For any fixed delta<1/2 the difference grows as a(1-2delta)k,
whereas the proposed allowance
A[(1+log2(2k))+(1+log2(2k+2))] is O_A(log k). The inequality
fails for all sufficiently large k, including k>=h for any proposed h.

**Scope and verification record.** This is a complete author refutation
of the local statement. The source M varies with k and can pay a global
source term; no source-sensitive supplier is refuted. At delta=.01,A=2
the exact k=12 example passes, and k=40,100,300 fail. The finite checks
illustrate the all-k proof; they are not independent verification.
