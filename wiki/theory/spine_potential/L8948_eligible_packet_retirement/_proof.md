---
name: theory/spine_potential/L8948_eligible_packet_retirement/_proof
desc: "Eligible backward streams have a finite first exit, injective defect ownership, and a summable complete packet-birth budget. Proof scope and boundary accounting."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/L8948_eligible_packet_retirement/_proof

***

For any path ending at y with o odd steps, the x+1 coordinate gives
n+1>=(y+1)(2/3)^o. The eligibility condition and
log_3(3/2)<3/8 give n+1>=(y+1)^(1/10). Positive carry then yields

```text
F(y)<=13*2^(1/4)y^(1/4)(y+1)^(-11/80)
     <=13*2^(1/4)(y+1)^(9/80).                         (1)
```

Every source's time-zero pair is eligible, so u<=F. The actual all-odd
predecessor for y+1=3^r b has o=r and 3^(5r)<=(y+1)^12, proving
F>=v by L8945. F<=K. The finite-above-epsilon argument of L8945
also proves that F's positive supremum is attained by finitely many pairs.

For a fixed n define R_t=3^(5o_t(n))/(T^t(n)+1)^12. On an odd edge
its ratio is exactly rho_*=2^12/3^7>2^(4/5)>1, since 3^5<2^8.
On an even edge x>=2 its ratio is
((x+1)/(x/2+1))^12>=(3/2)^12>rho_*.
Thus eligibility is lost once and never regained. As R_0=(n+1)^(-12),
its first exit sigma is finite and

```text
sigma(n)<=15log_2(n+1)+1,
z_n+1<=(3/2)^sigma(n)(n+1)<=(3/2)(n+1)^10,             (2)
```

using log_2(3/2)<3/5. No later future is discarded by (2).

At a defect x choose the least source n and time t attaining F(x).
If its next pair were eligible, f(Tx)>=a(x)f(x), contrary to the
defect inequality. Monotone eligibility therefore gives t=sigma(n)-1,
z_x=z_n and r_x=u(n)^4lambda_sigma(n)(n). A fixed n has only one
first-exit edge, so this assignment from D to sources is injective.

Put b_n=u(n)^4lambda_sigma(n)(n). Positive carry and (2) imply

```text
b_n/w(z_n)
 <=13^4(n+1)^(-9/2)(z_n+1)^(1/5)/n
 <3*13^4(n+1)^(-7/2).                                 (3)
```

Here 1/n<=2/(n+1) and 2(3/2)^(1/5)<3. With a further factor
(z_n+1)^(1/8), the same calculation gives
4*13^4(n+1)^(-9/4). Summing these decreasing powers and comparing
with their integrals on [N,infinity) proves both stated tails. The
injection is essential: no packet receives a new source price later.

The native-minus positive cycle 5,7,10 has coefficient 9/8 and fails
positive carry. For native five, the correct odd homogeneous coordinate
is 3x+1; the analogous odd eligibility ratio is 2^12/5^7<1. Hence
the finite monotone exit proof does not transfer. The original native-five
moment and tail losses are not removed by this construction.
