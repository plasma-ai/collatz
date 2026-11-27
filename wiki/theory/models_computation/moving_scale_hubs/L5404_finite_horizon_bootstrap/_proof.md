---
name: theory/models_computation/moving_scale_hubs/L5404_finite_horizon_bootstrap/_proof
title: "A complete conditional first-dip bootstrap: argument"
desc: "Exact argument and scope for the claim."
created: 2026-10-26T17:05:24Z
updated: 2026-10-26T17:05:24Z
---

# A complete conditional first-dip bootstrap: argument

***

Write \(\theta=41/64,\rho=5/8,\epsilon=1/16384,k_0=8192\)
and use the constant \(c\) in L5400. For \(3\le k<k_0\),
\(1<A^\epsilon<\sqrt2<2\). The only low integer is \(1\), and its
orbit \(\{1,2\}\) cannot exit \(A\ge8\). Thus every exiting start is
counted in its \(J\) fibre or in \(S_A\). Hypothesis (FH) proves the
whole base range without enumerating it.

Suppose \(k\ge k_0\) and the desired bound holds at all smaller
dyadic heights at least eight. If some \(m<A^\epsilon\) exits \(A\),
take the first odd image \(b\) on its orbit and set
\(B=2^{\lfloor k/2\rfloor}\). Then \(b\equiv2\pmod3\), \(b\le2m\),
and its future exits \(B\). The initial path to \(b\) is below \(B\).
The side condition \(B-1\ge64b\) follows from
\(A^{1/2-\epsilon}>258\), valid already at \(k_0\).
L5400 gives at its exit label

\[
\Phi_B\ge c((B-1)/b)^\theta\ge c(B/(4m))^\theta.
\]

Since \(B\ge A^{1/2}/2\), division by \(B^\rho\) yields

\[
\frac{\Phi_B}{B^\rho}
\ge c2^{-(3\theta-\rho)}A^\eta
\ge(c/4)A^\eta,\qquad
\eta=(\theta-\rho)/2-\epsilon\theta=8151/1048576.
\]

Here \(k_0\eta=8151/128>63\), and
\(236623599\cdot2^{63}>400\cdot222935164968095780060\).
The last lower bound therefore exceeds \(100\), contradicting induction
at \(B\). No low start exits \(A\). Again every exit is counted in
\(J\) or \(S_A\), so (FH) closes the induction. L5400 then contradicts
an unbounded orbit. Alternatively every fixed start is eventually below
\(A^\epsilon\) and cannot exit any such height.

The premise remains a strong all-scale estimate. The short-horizon
obstruction in L5403 does not apply to \(8\log_2 A\), but the elementary
word bound \(J_A(a)<2^{H(A)+1}\) is then insufficient. A fresh parity
law cannot be restarted after conditioning on a full integer prefix.
