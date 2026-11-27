---
name: theory/spine_potential/L8979_lorentz_renewal_cone/_refutation
desc: "Lorentz concentration and the source-sized band envelope do not form an invariant forced-renewal class. Complete argument and scope."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/L8979_lorentz_renewal_cone/_refutation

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

Put m_K=2^(K+1)-1, epsilon_K=2^(-K/2), and
a_K=v+epsilon_K delta_(m_K). The original v has a uniform Lorentz
concentration bound. To see this, Holder with p=7/5 bounds L_H(v)
by a constant times 2^(H/q)||v 1_(B_H)||_p=O(2^(-H/4)), using
L8974's divisor estimate; also v(B_H)>=c2^(-H/4).
The extra atom costs 2^(K/4)epsilon_K=2^(-K/4) in Lorentz norm.
The Lorentz functional is a norm: its decreasing rank weights express
it as a positive sum of sums of the largest i coordinates, each
subadditive. Therefore all a_K satisfy the input conditions with
the SAME finite E,C, independent of K.

The actual all-odd window gives R(m_K)=y_K=2*3^K-1 and
r(m_K)=(3/2)^(K/4). The forced output has an extra atom of mass
(3/8)^(K/4) at y_K. Write H_K=floor(log_2 y_K).
The unperturbed v+Gv mass on B_(H_K) is O(3^(-K/4)). For v this
is its source-band bound; for Gv it follows from L8963's finite
beta=59/200>1/4 moment, apart from the finite correction at 1.
The extra atom divided by that background scale grows like
(9/8)^(K/4), and thus dominates the band. The output concentration
ratio is at least 2^(H_K/4) times that atom's fraction of the band
mass, and tends to infinity. No uniform Cprime exists.

This source perturbation has an artificial extra price. It refutes
the stated invariant-class claim, not Lorentz concentration for the
actual fixed-v calendar laws and not the original Green estimate.
