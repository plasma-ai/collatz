---
name: theory/spine_potential/L8972_size_window_walsh_identity/_proof
desc: "Finite Walsh product and shifted size-window recursion with the original source law retained. Complete argument and scope."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/L8972_size_window_walsh_identity/_proof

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

For epsilon in {0,1}, c_epsilon=phi(1+kappa(-1)^epsilon).
Multiply this equality over the first t actual parities and expand
the finite product. Summing against a is legitimate because a has
finite mass and lambda_t^s<=c1^t. This proves the first identity.

For x in B_H, R(x)=T^H(x) and
chi_xi(T^H(x))=chi_(xi+H)(x). Multiply the H-step product by that
character. Its indices are disjoint from [0,H), so character
multiplication is indexed by the stated union. Finite expansion
and summation prove the second identity.

The complete law v in the first identity gives the full ordinary
Green norm when subsequently summed in t. Restricting v to m<2^t
instead gives its late part only. Mixed high-index coefficients and
next-band conditioning remain in the second identity. No low-index
marginal estimate is thereby propagated.
