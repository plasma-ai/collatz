---
name: theory/g1_tower/L3513_paid_past_congruence_pullback
title: Paid pullback of past congruences
desc: Polynomial congruences on earlier orbit banks pull back to the original bank with explicit norm and factorial content costs.
tags: []
sources: []
id: L3513
statement: |
  Let p be an odd prime, e in {1,-1}, and let a parity prefix have
  S_i odd letters and unsigned carry C_i through time t_i, so that
  x_i=(p^S_i x_0+e C_i)/2^t_i. In bank coordinates z_i=-e(p-2)x_i,
  put A_i(z)=(p^S_i z-(p-2)C_i)/2^t_i. Let R be a primitive
  integer polynomial in these banks, of total degree D and separate
  degree bounds D_i. Set H=sum_i t_i D_i and
  Q(z)=2^H R(A_1(z),...,A_k(z)), and suppose Q is nonzero.
  For b>=1 put B_i=(p^S_i b+(p-2)C_i)/2^t_i, and let W denote
  coefficient l1 norms with the displayed radius weights. Then
  Q is integral and W_b(Q)<=2^H W_B(R). If R(A_1(n),...,A_k(n))
  is in p^U Z_p for every n in Z_p, then
  v_p(content(Q))>=max(0,U-v_p(D!)). If additionally the value of R
  at the same actual integer orbit has dyadic order at least T,
  then Q at its original bank has order at least T+H and
  2^(T+H) oddpart(content(Q))/W_b(Q)
  >=p^(-v_p(D!))*2^T p^U/W_B(R).
  In the single-anchor case, V(zeta)=0 modulo p^S, where
  zeta=-(p-2)C 2^(-t) modulo p^S, implies p^S divides every
  coefficient of 2^(tD)V(A(z)); this case has no factorial loss.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T13:47:48Z
updated: 2026-10-27T13:47:48Z
---

# Paid pullback of past congruences

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3513_paid_past_congruence_pullback/_proof|_proof]]: Affine denominator clearing and the Newton basis give explicit norm and coefficient-content bounds.

***

The [proof](_proof.md) is author-recorded at tier 0. There is no
independent review or Lean proof. The order $U$ is a nonnegative integer
and is uniform on the entire indicated $p$-adic affine graph, not merely
at one unknown realized bank. The carry $C_i$ is nonnegative and does
not include the offset sign.

This transports a polynomial construction and its cost; it does not
exclude its construction. A nonzero polynomial in several banks can
pull back identically to zero, which is why $Q\ne0$ is a hypothesis.
Neither pullback nor content division supplies a missing root guard.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/_index|modular-contact research]] explains the scope and the remaining H1
cost estimate. Its [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/evidence/_index|exact checks]] retain a sharp cubic factorial-loss example and bank controls.

## Roadmap

The stated transport is proved at the recorded standing. An H1-specific
root-separating source remains an additional obligation.
