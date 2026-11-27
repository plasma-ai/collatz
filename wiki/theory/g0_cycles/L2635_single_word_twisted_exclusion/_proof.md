---
name: theory/g0_cycles/L2635_single_word_twisted_exclusion/_proof
desc: "A single positive exponent word cannot cancel its anti-return determinant; distinct block differences are outside that exclusion. Argument and scope."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2635_single_word_twisted_exclusion/_proof

***

Suppose z_0=-rho_V(3)/(2^a+3^t) were an integer. Following the affine rows
2^V_i z_(i+1)=3z_i+1 gives z_t=-z_0>0 while z_0<0. Every intermediate
state is dyadic rational by forward recurrence from z_0 and has denominator
a power of three by backward recurrence from z_t. It is therefore an
integer. But 3z+1<0 at every negative integer z, so a positive endpoint is
impossible. This proves the divisibility exclusion.

For the second assertion, positivity of every exponent gives
E_V(i)<=a-t+i. Therefore

```text
rho_V(3) <= 2^(a-t) sum_(i=0)^(t-1) 2^i 3^(t-1-i)
         = 2^(a-t)(3^t-2^t) < 3^(2t),
```

where a<=2t was used. The complementary sum is at least 3^((p-1)t),
which is at least 3^(2t) when p>=3.

The result is about a single carry. It does not exclude the difference of
two carries. For equal-count words u,v with U=2^a, M=3^t, carries r,s,
the normalized two-block source satisfies

```text
x_0-x_t=(s-r)/(U+M),
x_0+x_t=(r+s)/(U-M).
```

For u=(1,1,3,2,1,3) and v=(5,1,1,1,1,2), r=1441, s=6995,
and s-r=2*(2^11+3^6)=5554. This is a genuine complementary cancellation
of a block difference; r+s is not divisible by 2^11-3^6=1319. The shared
evidence checks the actual positive 3x+1319 cycle and the full finite
equal-half census. No ordinary-source descent follows from this exclusion.
