---
name: theory/models_computation/L11197_finite_alphabet_qdifference/_proof
title: "Proof of the finite alphabet difference obstruction"
desc: "A dominant exponential scale forces an eventual finite-alphabet recurrence, hence periodicity."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Proof of the finite alphabet difference obstruction

***

Clear the denominators in a putative relation from the
[statement](_index.md). Write its nonzero polynomial coefficients as
P_j(X)=sum_s p_(js)X^s. The right side is a polynomial after clearing
the rational inhomogeneous term as well. For k beyond all relevant
degrees, divide its coefficient equation by Q^binom(k,2). The result is

```text
sum_(i=0,1;j,s) c_i p_(js) alpha_i^(-s)
  Q^(s(s+1)/2-js) (alpha_i Q^(j-s))^k zeta_(k-s)=0.       (1)
```

Let ell be the least j-s for which p_(js) is nonzero. Since 0<Q<1
and 0<alpha0<alpha1, the largest exponential base in (1) is
alpha1 Q^ell. All terms with this base have i=1 and j=ell+s.
Every other base is smaller by a fixed factor strictly below one.
The alphabet is bounded, so division by the largest base gives

```text
A_k=sum_s c1 p_(ell+s,s) alpha1^(-s)
             Q^(s(s+1)/2-(ell+s)s) zeta_(k-s)=O(theta^k),
0<=theta<1.
```

A_k takes only finitely many real values, since it is a fixed linear
combination of finitely many letters from a finite alphabet. Therefore
A_k=0 eventually. This is a nontrivial constant-coefficient recurrence:
for each lag s there is at most one coefficient p_(ell+s,s), and at
least one is nonzero. The nearest nonzero lag determines the next letter
from a fixed window of preceding letters. If there is only one lag, the
letters are eventually zero. Otherwise there are finitely many windows
and a deterministic successor for each occurring window. Repetition of
a window forces repetition forever. Both cases imply ultimate periodicity,
contradicting the hypothesis.

## The complete paired Thue source

For Thue signs zeta_k=(-1)^popcount(k), ultimate period p would imply,
for every sufficiently large m,

```text
zeta_(2^m-p)=zeta_(2^m)=-1.
```

The m-bit complement identity instead gives
zeta_(2^m-p)=(-1)^m zeta_(p-1), which alternates with m. Thus the
alphabet sequence is not ultimately periodic.

L11198 decomposes the complete paired source as

```text
G(X)=T(X)/6+(5/6)sum_i c_i Theta(Q,alpha_i X)
                  +sum_i c_i r z_i Theta(Q,beta_i X),
Theta(Q,Y)=sum_(k>=0) Q^binom(k,2)Y^k.
```

Each Theta(Q,gamma X) lies in the finite-dimensional space over R(X)
spanned by itself and 1, stable under sigma F(X)=F(QX), because

```text
sigma Theta(Q,gamma X)=(Theta(Q,gamma X)-1)/(gamma X).
```

A finite linear difference equation also gives a finite sigma-stable
space: solve its highest-shift term in terms of the lower shifts and
adjoin 1 for an inhomogeneous equation. Conversely, infinitely many
forward shifts in a finite-dimensional space have a nontrivial rational
linear dependence. If G belonged to such a space, the sum of that space
and the four theta spaces would contain T and be finite and stable.
The general lemma rules this out.

A finite vector system with rational forward evolution has precisely
such a finite stable span after adjoining 1. This consequence does not
refer to arbitrary singular constraint systems that leave a coordinate
unconstrained. The argument does not change Q under sigma and gives no
obstruction to the known branching decimation system.
