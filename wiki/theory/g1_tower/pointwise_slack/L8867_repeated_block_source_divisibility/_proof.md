---
name: theory/g1_tower/pointwise_slack/L8867_repeated_block_source_divisibility/_proof
desc: |
  Conjugating one repeated affine map keeps a single integer source and separates its zero cycle branch.
tags: []
sources: []
created: 2026-10-28T15:26:19Z
updated: 2026-10-28T15:26:19Z
---

# theory/g1_tower/pointwise_slack/L8867_repeated_block_source_divisibility/_proof

***

For U(m)=(A-B)m+T, direct substitution gives B U(f(m))=A U(m).
Iterating through the integer banks yields B^j U(m_j)=A^j U(M).
Since gcd(A,B)=1, B^j divides U(M). The nonzero branch gives the
stated size bound. If U(M)=0, positivity requires B>A and
M=T/(B-A), a positive fixed point; no size bound is drawn.

For a positive equal-clock block, let its cumulative clocks be B_i,
with B_0=0 and B_r=N. Write lambda=(2/3)^N. Its complete toll has

```text
T/3^N=sum_i C_i 2^B_i/3^B_(i+1)
       <sum_i (2/3)^B_(i+1)<=(4/5)(1-lambda).
```

For the last inequality put u_i=(2/3)^K_i<=4/9. Each summand
u_i product_(l<i)u_l is at most
(4/5)(product_(l<i)u_l-product_(l<=i)u_l); sum the telescoping
bound. Thus A=3^N>B and
0<U=(A-B)M+T<AM+(4/5)A<2AM. Divisibility gives
jN<log2 M+log2(3)N+1.

Let L0=sum_block log2 C_i>=0, a=log2(3), and X_j=B^j m_j.
Positive affine expansion gives log2 X_j>=ajN+log2 M. Consequently

```text
jN-log2 M-jL0-delta log2 X_j
 <(1-delta j)aN+1-jL0-delta log2 M<=1
```

when j>=1/delta. This proves the stated strict inequality.

**Controls and verification record.** Native minus and native five
fixed-bank cycles give U=0 with their actual signed toll or multiplier;
no division by U is allowed. The three positive-three floor-cycle
controls also give U=0. The equal-clock branch relies on A>B and
positive T, and does not exclude them. This is an elementary author
proof without independent review. No periodicity theorem for a general
growing-clock path is assumed.
