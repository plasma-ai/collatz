---
name: theory/spine_potential/paid_excursion/L11408_finite_binary_slab_and_carry/_proof
title: "L11408: Proof"
desc: "One positive original pays both the real slab and the full integer endpoint; deeper failed carries certify nonvanishing."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L11408: Proof

***

Put T_n=(d/p)sum_(i>=0)e_(n+i) beta^i for an arbitrary binary
extension. Absolute real convergence gives 0<=T_n<=1 and, on all
admitted states, Z_n=xi rho^n-T_n. This extension supplies no new
integer admission. The actual recurrence gives

    qS_(i+1)=pS_i+dR_i,
    q^h S_h=p^h S_0.

Since S_h is an integer and gcd(p,q)=1, q^h divides S_0. Also

    S_0-xi phi=-(d/p)sum_(i>=h)R_i beta^i.

Here |R_i|<=delta because the digits are binary. The geometric sum
is delta beta^h, proving the slab. It uses all states through
Z_(h+J-1); the real extension is only an evaluation device.

For the carry assertion, the actual residual and virtual carry obey

    S_(h+j)-u_j=(p/q)^j S_h.

Integrality through j=k implies q^k divides S_h. Write
t=p^k S_h/q^k, an integer. At the first failure, integrality of
S_(h+k+1) gives p t+(p u_k+dR_(h+k))=0 mod q. If the second
term has valuation b<a, then nu_2(t)=b because p is odd.
Hence nu_2(S_h)=ak+b and nu_2(S_0)=a(h+k)+b.
In particular S_0 cannot vanish. The last required digit is exactly
h+k+J-1, one later than the last row used to form S_(h+k).

A nonzero state sum therefore forbids

    (Z_0+1)|phi|+delta beta^h < q^h.

The deeper valuation can replace q^h by its proved larger integer
lower bound. Neither criterion says that an arbitrary selected vector
has nonzero state sum. The slab requires delta<p^h, not delta<p^h/2.
Integer admission is essential for divisibility; real positivity is
essential when xi is bounded using the same original Z_0.
