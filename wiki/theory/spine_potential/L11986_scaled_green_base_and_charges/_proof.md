---
name: theory/spine_potential/L11986_scaled_green_base_and_charges/_proof
desc: "Author argument for L11986 at its stated scope."
tags: []
sources: []
created: 2026-10-29T13:45:00Z
updated: 2026-10-29T13:45:00Z
---

# theory/spine_potential/L11986_scaled_green_base_and_charges/_proof

***

[[theory/spine_potential/L11986_scaled_green_base_and_charges/_index|L11986]] states the precise claim.


Use the notation of
[[research/spine_potential/late_source_green/class_coarsening/definitions|the exact source classes]].
The evidence follows every integer 1<=x<=1024 to 1 by integer iteration,
and encloses g(x)=H_t(x)+f_t(x)(1+b)/(1-ab) at that first arrival.
Consecutive 2^-100 fourth-root enclosures, each verified by exact fourth
powers, give g(x)<256. The cycle tail is complete.

For N in [1,512], membership of x in J_N is equivalent to
N in ((x+1)/2,x+1]. It changes only at half integers. Between consecutive
changes, each class numerator is constant and division by N decreases.
Checking every half-integer point and its right limit therefore bounds
the full continuum, including all endpoint atoms. Exact enclosures give
class suprema below 9.757,17.686,17.044,30.358 for E0,E2,C,R,
respectively. In particular all four are below 70.

Each C_M or R_M occupies one residue modulo 2^(M+2), so its count in
J_N is at most N/2^(M+2)+1. No M>floor(log2(2N)) can occur. For
L=floor(log2(2N)), the ideal infinite source charges are

```text
sum_(M>=1)P_M/2^(M+2)=(b+2)/(4(2-b)),
sum_(M>=1)D_M/2^(M+2)=(1-a+A)/(4(2-b)).
```

These follow by summing the finite geometric formulas for P_M and D_M.
The respective errors are at most N^-1 sum_(M=1..L)P_M and
N^-1 sum_(M=1..L)D_M, hence at most the same sums divided by 2^(L-1).
They decrease for L>=10. To see this for P, write S_L=sum_(M<=L)P_M.
We have P_(L+1)=1+bP_L and S_L>=P_L+P_(L-1). The inequality
P_(L+1)<=P_L+P_(L-1) is equivalent to
(1+b-b^2)P_L>=1+b. For L>=2 this follows from b<9/8 and P_L>3.
Consequently S_(L+1)<=2S_L, proving the desired decrease. For D use
D_(L+1)=bD_L+(1-a); the same calculation requires
(1+b-b^2)D_L>=(1+b)(1-a), which follows from D_L>1,
1-a<1/5 and 1+b-b^2>55/64.

Since N>=512 implies L>=10, the worst error enclosure occurs at
L=10,N=512. Direct rational root enclosures in the evidence give
cR<1.055354<11/10 and dC<0.527989<3/5. The even counts are at most
N/4+1, giving e_i<=1/4+1/512. These are analytic all-N estimates;
the ten-term arithmetic is their final finite check.

Let d=(841/2000)(513/512) and e=1/4+1/512. With beta ordered as
E0,E2,C,R, the four upper right sides are

```text
e+d(70+95)              =14288889/204800 <70,
e+d(95+129)             =6056187/64000   <95,
3/5+(841/2000)(95+129)  =11849/125       <95,
11/10+d(27/20)(95+129)  =82244837/640000 <129.
```

The exact R transfer needs only r in its last row; replacing it by d
is a harmless positive enlargement. The budgets sum to 389, and
389(513/512)<400. This finite supersolution does not establish the
coarsening premise itself.
