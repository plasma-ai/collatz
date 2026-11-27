---
name: theory/g2_divergence/L4784_positive_gain_rational_sign/_proof
title: Proof of the positive-gain characterization
desc: Positive integer numerators bound negative rational targets; reduced lattices provide positive approximants for irrational targets.
tags: []
sources: []
created: 2026-10-28T10:26:06Z
updated: 2026-10-28T10:26:06Z
---

# Proof of the positive-gain characterization

***

Use the conventions of the [statement](_index.md). The pair (p,q)=(0,1)
has nonnegative score. If H=max(p,q)>2^T, its score is strictly
negative. Thus the maximum defining G_T is attained among finitely
many pairs with H<=2^T.

If alpha=-A/B with A,B>0, the ordinary integer Aq+Bp is positive and
at most (A+B)H. Hence

```text
v_2(q alpha-p)=v_2(Aq+Bp)-v_2(B)
              <=log_2 H+log_2(A+B)-v_2(B).
```

This bounds all G_T. If alpha is a nonnegative rational, choose its
exact representation p/q with p>=0,q>=1. Its score is T-log_2 H,
which tends to infinity.

It remains to treat irrational alpha. For each T choose the residue
r_T of alpha modulo 2^T. The lattice

```text
Lambda_T={(p,q) in Z^2 : p=r_T q modulo 2^T}
```

has basis (2^T,0),(r_T,1) and determinant 2^T. It has a reduced
basis u,v with |u|<=|v| and |u dot v|<=|u|^2/2, where the norm is
Euclidean. To obtain one, replace the longer basis vector by its
remainder after subtracting the nearest integral multiple of the
shorter vector, swap if the remainder is shorter, and repeat.
Every necessary swap strictly decreases a positive integer squared
norm, so the process terminates. The determinant is unchanged.
The angle condition gives

```text
|u||v| <= (2/sqrt(3))*2^T.
```

Every point of the plane is within (|u|+|v|)/2<=|v| of a lattice
point: express it in this basis and round both coefficients to
nearest integers. Apply this to (2|v|,2|v|). The resulting lattice
point has p,q>=|v|>0 and H<=3|v|. Therefore

```text
G_T(alpha)>=T-log_2(3|v|)
           >=log_2|u|-log_2(2sqrt(3)).
```

The norm of every nonzero vector of Lambda_T tends uniformly to
infinity as T grows. Otherwise a bounded integer vector occurs in
Lambda_T for arbitrarily large T. Finitely many integer vectors
lie in a bounded disk, so some nonzero (p,q) occurs infinitely
often. Then q alpha=p. If q=0 this forces p=0; otherwise alpha is
rational. Both contradict the assumptions. In particular |u|
tends to infinity, proving the required divergence. No rate for
that divergence was used. This completes the proof.

**Verification record.** The argument is author-recorded and
self-contained. The associated finite computation constructs
positive lattice witnesses for a binary digit-sum parity code
and checks the negative-rational inequality on explicit pairs.
It supplies no universal convergence rate or ordinary-orbit
coverage. The arithmetic lemma applies equally to signed and
quinary controls and is not an exclusion theorem for those maps.
