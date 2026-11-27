---
name: theory/spine_potential/L8949_first_defect_packet_identity/_proof
desc: "The full maximum equals its eligible comparator plus the maximum of whole first-defect packets; two complete post-birth renewals are paid. Proof scope and boundary accounting."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/L8949_first_defect_packet_identity/_proof

***

Consider any stream u(n)^4lambda_t(n) ending at y. If its finite path
has no positive f-defect, u(n)^4<=f(n) propagates to a bound by f(y).
Otherwise take its first positive defect x. Before that edge the stream
is at most f(x); just after it the stream is at most r_x=a(x)f(x).
Keep the whole remaining actual path, giving the upper bound in

```text
K(y)^4=max(f(y), sup_(x in D,t>=0:T^t(z_x)=y)r_x lambda_t(z_x)). (1)
```

Conversely F<=K and K propagates along every edge. Hence
r_x<=K(z_x)^4 and every packet descendant is at most K(y)^4.
This proves (1). The argument applies to every finite path, without a
no-repeat hypothesis. Taking suprema retains full cycle tails. Later
defects never reset or enlarge the packet being carried in this argument.
This is a maximum identity, not finiteness of the L7773 Green sum.

Divide (1) by w(y). The known bound f(y)<=2*13^4(y+1)^(9/20)
makes sup f/w finite. Interchanging the two suprema in the packet term
shows that sup K^4/w is finite exactly when P is finite. Either bound
then yields K(y)<=A_0(y+1)^(1/5), and L8946 proves L529. No converse
from L529, strict-weakness assertion, or keystone classification follows.

On an odd edge z_x+1=(3/2)(x+1); on an even edge x+1<2(z_x+1).
Using (1) of L8948 in each case gives

```text
r_x<=4*13^4(z_x+1)^(9/20).                            (2)
```

As 9/20+7/20=4/5, the sufficient amplifier bound in the statement
gives P<=4*13^4 C. P itself retains more source information and can
be smaller. No claim that the sufficient uniform bound is necessary is made.

## Every packet's first two complete renewals

Write d=log_2 3<8/5. The complete-segment height bound proved in
L8946 gives, for 0<=t<=T_2(z),

```text
y=T^t(z)<3^(1+d)z^(d^2)<3^(13/5)z^(64/25).
```

Positive carry lambda_t(z)<=y/z yields

```text
lambda_t(z)w(z)/w(y)
 <=2^(4/5)z^(-1/5)y^(1/5)
 <2^(4/5)3^(13/25)z^(39/125)<4z^(39/125).              (3)
```

The last constant is certified by 3^13<2^30. Since
7/20-39/125=19/500, (3) proves the stated head allowance. Both
renewal endpoints are included, and r_x remains the original frozen
birth weight. Together with (2), this uniformly pays the corresponding
part of P by 16*13^4: indeed z^(39/125)/(z+1)^(7/20)<=1.
Only times after T_2(z_x) are unpaid.

Repeated use of (3) with a fresh price is not a proof of P. The
weighted operator is unbounded on moving all-odd sources, as L8946
shows, and three consecutive defect flights can also expand (L8950).
The required all-source arithmetic control of later packet futures is open.
Native minus has infinite A on its 9/8 cycle; native five fails the
eligible first-exit construction supplying the packet birth budget.
