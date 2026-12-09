---
name: theory/spine_potential/L10868_joint_likelihood_consumer/_proof
desc: "Author argument for L10868 at its stated scope."
tags: []
sources: []
created: 2026-10-29T04:27:30Z
updated: 2026-12-09T08:21:53Z
---

# theory/spine_potential/L10868_joint_likelihood_consumer/_proof

***

Put s=log_3(3/2), d=log_2(5/4), delta=s-d. Exact certificates
3^631>2^1000 and 5^500<2^1161 imply s>369/1000,
d<322/1000 and delta>47/1000. Also 0<s<1/2 and 0<delta<1/2.
For a window starting at x>=2 and ending at y, [[theory/spine_potential/L10866_exact_inherited_image_transfer/_index|L10866]] gives y<2*3^o,
while ell(x)<=log_2 x. Therefore q(x)>=2^(-s)y^s/x^d.
For any surviving original with gamma(z)>G,

```text
A_G(z)>=2^(-sG)x_G^s z^(-d) product_(1<=i<G)x_i^delta
       >2^(-G)z^(47G/1000).
```

All x_i exceed the same original z/2. No carry approximation or fresh
second parity law enters. With G=28, the original atom lower bound and
W_H<=8*2^(-3H/4) from [[theory/spine_potential/L10851_head_moment_decoupling/_index|L10851]] imply

```text
J_(H,28)/W_H > [2^(-28-7/4)/8]2^((79/250)H).
```

Since 79/250>1/4, the hypothesis excludes such a survivor for large H
in S. The forward-minimum argument in [[theory/spine_potential/L10864_higher_degree_finite_source_consumer/_index|L10864]] then proves [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]. If all
large bands are covered, actual half-descents also give the finite core.

The first likelihood price is already bounded: original-weight Holder
(9/8,9), the valuation ratio 2^63<3^40, and the first-H parity bijection (the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only)
give

```text
J_(H,1)<=C W_H2^(a H),
a=(1/9)log_2((1+(3/2)^9)/2)-log_2(5/4)<1/6.
```

Indeed exp_2(9a)=5169920/1953125, whose square is less than 8.
Consequently J_(H,28)/J_(H,1)<=C2^(H/12) on infinitely many bands
would be sufficient. That continuation bound is open; its expectation
uses nu_H(z)=w(z)q(z)/J_(H,1), never a new band law at R(z).

The 28-window sum is un-killed. In particular it includes the rebound
after the first exit at 81809 with the same original price. It is a
finite-depth sufficient moment, not the full Green norm. No necessity
or strict weakening of [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]] is established.

**Verification record.** Complete conditional author proof, tier 0. Exact
exponent and telescope tests accompany finite original-source diagnostics.
The uniform supplier in [[theory/spine_potential/L10869_joint_likelihood_bound/_index|L10869]] remains open.
