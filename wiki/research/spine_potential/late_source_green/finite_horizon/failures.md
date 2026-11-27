---
name: research/spine_potential/late_source_green/finite_horizon/failures
desc: "First-exit and flat-fraction counterexamples preserve the exact killed multiplier repair and its unresolved source price."
tags: []
sources: []
created: 2026-10-29T01:24:48Z
updated: 2026-10-29T01:24:48Z
---

# research/spine_potential/late_source_green/finite_horizon/failures

***

Use the definitions in [[research/spine_potential/late_source_green/finite_horizon/_index|the finite-horizon source construction]].
Put Psi_g(z)=1_(g<gamma(z))(x_g/z)^r and
h_Psi(x)=[(R^2(x)/x)^r-4/5]_+. Positive carry gives
lambda_tau_g(z)^r<=Psi_g(z) while the head survives.

## The omitted first exit

Taking positive parts separately gives a valid majorant
Q^Psi_H<=sum_(z,g)theta_g w(z)Psi_g(z)h_Psi(x_g).
However, [[theory/spine_potential/L10862_unkilled_flat_pairing/_index|the proposed payment by Psi_(g+2) fails]]
at 81809->8191->1062881: the old head exits at its first window and
cannot be restored by its later rebound. Split the majorant into
g+2<gamma(z) and the last at most two ages of each completed head.
Only the former is paid by shifted flat energy.

One can instead bound the positive true defect directly with the guard
g+2<gamma(z). If that guard fails, the exact defect is negative. This
avoids introducing an unnecessary boundary cost.

## The original multiplier is already Markov

Define L(x)=lambda_ell(x)(x), mu(x)=L(x)L(R(x)), and
h_lambda(x)=[mu(x)^r-4/5]_+. Multiplicativity gives exactly

```text
V_(H,g+2)-(4/5)V_(H,g)
 =sum_(z in B_H,g<gamma(z)) w(z)lambda_tau_g(z)^r
   [1_(g+2<gamma(z))*mu(x_g)^r-4/5].
```

Consequently Q_H(N) is at most

```text
sum_(g<N)theta_g sum_(z in B_H,g+2<gamma(z))
  w(z)lambda_tau_g(z)^r h_lambda(x_g).
```

Every term has its original price, root threshold and complete intervening
orbit. Both future sample endpoints must survive. This algebraic upper
bound is proved; a uniform source price for it remains open.

## Flat energy does not automatically contract

[[theory/spine_potential/L10863_flat_energy_fraction/_index|The zero-allowance flat-energy fraction is refuted]]
on the complete band B_12, with exact ratio between
2288380/10000000 and 2288381/10000000, exceeding 764/5445.
An additive source-paid allowance or an eventual cutoff is not refuted.

A price for the first age is not an envelope for every future age.
Native-five 208 is R-fixed with multiplier 125/128: its Psi head is
constant forever, while the polynomial multiplier tail is finite.
Native-plus source 1 has the same distinction on the 1,2 cycle.
Thus an unrestricted deterministic flat-to-contraction pairing is invalid.

Since Psi_g>=2^-r on a surviving head, finite Psi energy forces that
head to terminate. If such an estimate held for every H>=12, the held
finite-core replay through 4095 would make it sufficient for full Collatz.
An unspecified larger cutoff only gives a finite cycle core; the 4095-root
replay cannot silently cover it. The multiplier supplier does not impose
that pointwise orbit-ratio finiteness.

The first orbit-ratio window can nevertheless be paid: its affine additive
part is at most (3/2)^H-1, so R(z)/z<=lambda_H(z)+(3/4)^H. Concavity
at r<1 and the actual first survival guard give
V^Psi_1<=V_1+W_H(3/4)^(rH). The weaker bound on the additive part
c<=3^H would not justify this conclusion.

## Precise limits of support and all-odd controls

[[theory/spine_potential/L10858_survivor_residue_support_barrier/_index|The sparse first-survivor support bound]]
prevents full next-residue uniformity. It does not by itself bound the
Renyi concentration of an occupation law summed over all ages, including
g=0. A full-band Holder obstruction for that occupation has not been proved.

A first all-odd window does not force a second one. For z=511 the first
eight inputs are odd, but its entire h_Psi head charge is zero. The
moving all-odd family must be replayed or bounded at its actual later
states; no universal two-window exponential-growth law is supplied.

These failures remove specific closures. They do not refute the fixed-source
norm or [[theory/spine_potential/L10861_finite_source_tail_defect/_index|the finite signed supplier]]. The unresolved
arithmetic is already present at g=1 on the inherited first-window image.
