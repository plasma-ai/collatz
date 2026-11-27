---
name: theory/spine_potential/L8974_fractional_window_norm/_proof
desc: "A fractional band norm pays complete windows and admits the transported seed. Complete argument and scope."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/L8974_fractional_window_norm/_proof

***

**Verification.** Author-recorded argument only. Finite executable checks do not replace its universal reasoning.

Use the shortcut map T(x)=x/2 for even x and (3x+1)/2 for odd x,
s=1/4, lambda_t(x)=3^o_t(x)/2^t, and
v(x)=2^v3(x+1)/(x+1)^(5/4). Put B_H=[2^H,2^(H+1)) intersect positive
integers, ell(x)=max(1,floor(log_2 x)), R(x)=T^ell(x)(x),
r(x)=lambda_ell(x)(x)^s, and Ga(y)=sum_(R(x)=y)r(x)a(x).
For each original m, x_j=R^j(m), tau_0=0 and
tau_(j+1)=tau_j+ell(x_j). All weights are v(m)lambda_tau_j(m)^s.
This iterated G differs at source 1 from the birth transport Gamma_0,
which uses floor(log_2 m) including zero; it is not the section transfer
in L8965. No original price or actual future is replaced.

Every parity word of length t has exactly 2^(H-t) representatives
in B_H when t<=H. Holder therefore gives the claimed estimate.
Because 0<q/4<1, strict concavity gives phi_(q/4)<1. Summing over
0<=t<H pays the entire window by
[1-phi_(q/4)^(1/q)]^(-1) times its band norm. The source x=1 has
a one-term window reward, so the same constant covers B_0.
All windows of each original source partition its ordinary future.
Nonnegative summation proves the stated implication to M.

For p in the specified interval, 1/q<59/200, so
N_p(nu)<=sum_x nu(x)x^(1/q)<infinity by L8963. Also p<log_2 3.
The divisor expansion of 2^(p v3(m+1)) gives a uniform O(2^K)
sum on B_K: its main geometric series has ratio 2^p/3<1,
and the integer-rounding term is O((2^K)^(p log_3 2))=O(2^K).
Thus N_p(v 1_(B_K))=O(2^(-K/4)), proving summability.

In particular p=7/5 has q=7/2, q/4=7/8 and 1/q=2/7<59/200.
The full operator is not asserted to contract this norm. Moving
all-odd atoms and actual late coalescence remain in the supplier.
Native five has phi_(7/8)>1: (1/2)^(7/8)>1/2 and
(5/2)^(7/8)>3/2, the latter following from 2*5^7>3^8.
