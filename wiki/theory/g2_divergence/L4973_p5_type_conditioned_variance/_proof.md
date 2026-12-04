---
name: theory/g2_divergence/L4973_p5_type_conditioned_variance/_proof
title: "One variance budget for a full-type past forest - proof"
desc: |
  Conditioning on complete counts preserves the signed factorization and lowers the total variance budget while changing its marginal.
tags: []
sources: []
created: 2026-10-27T22:10:00Z
updated: 2026-10-27T22:10:00Z
---

# One variance budget for a full-type past forest - proof

***

This proves [[theory/g2_divergence/L4973_p5_type_conditioned_variance/_index|L4973 at its stated scope]].

Partition P_b^* by its full type tau=(n_2,n_3), or, when using a terminal-dependent Fourier window, by tau=(n_2,n_3,last). Reveal tau before revealing the canonical inverse prefix. For every retained type and prefix let

```text
W_(tau,pi,r,d)
```

be the number of complete ordinary pasts in that class, with current r in {8,12} and next depth d in {2,3}. Define its row and column sums n_(tau,pi,r), t_(tau,pi,d), total T_(tau,pi), and determinant Delta_(tau,pi), as before. Empty cells are retained: their future coefficient need not be zero.

With the same full-future coefficients A_(pi,r,d), put

```text
R_typed = sum_(tau,pi,r,d) (n_r t_d/T) A_(pi,r,d),
C_typed = sum_(tau,pi) (Delta/T) D_pi,
V_typed(ell) = sum_(tau,pi:K_pi=ell) Delta^2/(T t_2 t_3),
Q_typed(ell) = sum_(tau,pi:K_pi=ell) (t_2 t_3/T) D_pi^2.
```

Terms with an empty child are zero. Then exactly

```text
e_b(27m) = R_typed + C_typed,
|C_typed|^2 <= V_typed Q_typed,
sum_ell V_typed(ell) <= B_typed,
B_typed = sum_tau n_(tau,root,8)n_(tau,root,12)/T_(tau,root)
        <= B_b.
```

Proof: each type has its own complete canonical prefix tree with pure ordinary leaves. Apply the variance identity within each tree and add the root budgets. The final inequality is the law of total variance for the current-row indicator. A prefix still contributes a nonzero D only at its one exact-cost level, so this does not buy a fresh budget at every cut. The exact rank-one identity and Cauchy--Schwarz give the first two assertions.

The entire weighted L4970 pair-path bound applies with R_typed, Q_typed and B_typed, including every cross-label term and the changed marginal defect. It is not legitimate to keep the old marginal while substituting the smaller budget. At any fixed prefix, if u_tau=n_(tau,8)/T_tau and v_tau=t_(tau,2)/T_tau, then

```text
Delta/T
  = sum_tau Delta_tau/T_tau
    + sum_tau T_tau (u_tau-u)(v_tau-v).
```

Thus conditioning moves the covariance between types into R_typed; it does not erase that covariance.

## Path inequality and remaining term

Use J_labels for the number of geometric labels and w_s=product_(t>s)1/q_t.
At q9 or an exactly evaluated band-step set R=actual child and C=Q=V=0.
At q27 use the typed formulas above. Applying L4970 with these quantities gives

```text
E_pair <= E_marg
 +2 sum_(i!=j) sqrt(B_typed,j sum_s w_s^2 R_(i,s)^2 Q_(j,s))
 +2 sum_(i<j) sqrt(B_typed,i B_typed,j max_s(w_s^2 Q_(i,s)Q_(j,s))),
E_marg=sum_s w_s[Psi(R_s)-Psi(e(m_s))/q_s]_+.
```

The same exact-cost nodes cannot be charged twice along a strictly increasing
modulus path. Type partitioning changes both R and Q. There is no estimate
here for the right side as J_labels grows. Resolved counts remain R=N*, so
the persistent zero interaction A0 is still present. The argument applies to
a binary partition in any system; for the signed control use its actual rows
4,8 so the fixed anchor4 survives. The quinary lattice and missing occupancy
input are as in L4971. These identities alone exclude neither control.


**Verification record.** The argument is author-recorded; the shared finite evidence checks the declared instances. No independent assessment is claimed.
