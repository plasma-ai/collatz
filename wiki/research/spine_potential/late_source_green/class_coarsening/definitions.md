---
name: research/spine_potential/late_source_green/class_coarsening/definitions
desc: "Exact original-source classes, shifted intervals and full-future weighted coarsening ratios."
tags: []
sources: []
created: 2026-10-29T13:45:00Z
updated: 2026-10-29T13:45:00Z
---

# research/spine_potential/late_source_green/class_coarsening/definitions

***

Let T(x)=x/2 for even x and T(x)=(3x+1)/2 for odd x, on positive integers.
Set q=1/4, a=2^(-1/4), b=(3/2)^(1/4), r=a/2, and

```text
f_t(x)=(3^o_t(x)/2^t)^(1/4),
H_n(x)=sum_(0<=t<n) f_t(x), H_0=0, g(x)=sup_n H_n(x),
B_K=[2^K,2^(K+1)) intersect Z, G^n(K)=2^-K sum_(B_K) H_n.
```

o_t counts odd inputs in the first t actual steps. Full g may be infinite.
Every sum below keeps the original positive integers and their actual futures.
There is no absorbing or killed cycle.

Partition the sources into E0={4 divides x}, E2={x=2 mod4}, and two odd
classes. Write x=2^M v-1 with M=v2(x+1)>=1 and v odd; C has 3^M v=1 mod4,
and R has 3^M v=3 mod4. Put

```text
A=1-a-a^2+(1+a)b,
D_M=(1-a)sum_(j=0..M-2)b^j+A b^(M-1),
P_M=sum_(j=0..M)b^j.
```

For real N>=1, use the half-open integer interval

```text
J_N={x in Z_(>0): N-1<=x<2N-1},
F_X^n(N)=N^-1 sum_(J_N intersect X) H_n(x).
```

For an active residual run M define c_M=(3/2)^M and

```text
N_E=(N+1)/2, N_C=N/2, N_M=(c_M N+1)/2,
A_M(N)={ (3^M v-1)/2 : x=2^M v-1 in J_N intersect R },
O_M(N)=J_(N_M) intersect {positive odd integers},
q_M(N)=(b/2)^M [1+(2/3)^M/N],
xi_M^m(N)=3^M sum_(A_M) H_m / sum_(O_M) H_m,
S_m(N)=sum_(M>=1) q_M(N) xi_M^m(N).
```

Set xi=0 when A_M is empty or m=0. Only finitely many A_M are nonempty.
For active M and m>=1 the denominator is positive. The set A_M is a
subset of O_M, including its lower endpoint when present. Each selected
integer appears once in that class, and a comparison integer occurring in
several pools keeps its own same future in every occurrence.

The actual image interval is
[(c_M N-1)/2,c_M N-1/2), while J_(N_M) extends its upper end by 1/2.
The exact image residue modulo 2*3^M is (3^M-1)/2 for odd M, and
(3^(M+1)-1)/2 for even M. Guards and endpoints are part of the definition.

These ratios do not assume equidistribution of H_m in any residue class.
The uniform quantitative supplier is S_m(N)<=27/20 for all real N>=512
and all integers m>=1. Its status is open.
