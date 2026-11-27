---
name: theory/spine_potential/L8976_complete_merger_renewal/_proof
desc: "A complete diagonal and norm-defect renewal bounds the fractional Green norm without repeated original-pair charges. Complete argument and scope."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/L8976_complete_merger_renewal/_proof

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

L8975 gives well-defined finite normalized masses, even before a
spatial norm has been bounded. Direct expansion gives
e_(g+1)=P_p e_g+D_g, hence at finite g

```text
e_g=P_p^g e_0+sum_(h<g)P_p^(g-1-h)D_h.
```

F_p is monotone, homogeneous of degree 1/p and subadditive. Apply
it and sum a finite generation interval. Monotone convergence gives
the energy-defect upper bound, with every component's full future.

For the sharper inequality, Minkowski makes Q_p positive,
homogeneous and subadditive, and
Q_p^n b=(P_p^n(b^p))^(1/p). The exact equality
b_(g+1)=Q_p b_g+delta_g therefore implies

```text
b_g<=Q_p^g b_0+sum_(h<g)Q_p^(g-1-h)delta_h.
```

Apply the norm b -> N_p(x^s b) and sum, first finitely and then
monotonically. This proves the sharper bound. Finally, for S>=Q>=0,
(S-Q)^p<=S^p-Q^p, so delta_g^p<=D_g and monotonicity of J_p gives
the comparison. No later collision is discarded: all later defects
of the actual b_g occur in the exact recursion before subadditivity.
These are diagonal energy futures, not scalar G-futures restarted
at v(y); their stated inequalities pay the original scalar law.

For v_K=v 1_(B_K), perform this entire construction using only those
original labels and their original weights. Write

```text
Cstar_K=J_p((v_K/x^s)^p)+sum_h J_p(delta_(K,h)^p).
```

G is linear and N_p a norm. Thus sum_K Cstar_K<infinity implies
sum_g N_p(G^g v)<infinity. At p=7/5, L8974 pays all ordinary
windows, giving M finite, and L8952 supplies the direct L529
consumer. The finite-source identities retain the full end boundary;
no infinite-tail estimate is smuggled into this implication.

For a component e supported on {1,2}, let b_i=e(i)^(1/p).
Its entire remaining J_p is exactly

```text
[b_1(1+2^(1/q)(3/2)^s)+b_2(2^(s+1/q)+1)]/[1-(3/4)^s].
```

Indeed R swaps 1 and 2, d(1)=(3/4)^s, d(2)=1, and every two
steps multiply the pth-root energy by (3/4)^s. The two endpoints
lie in separate bands, so their contributions add. This proves
the tail formula without asserting that every other source reaches
this particular cycle. The native minus expanding cycle cannot use it.
