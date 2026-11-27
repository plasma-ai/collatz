---
name: theory/g2_divergence/L4398_binary_two_ended_lifts/_proof
title: "Proof: Two-ended lifts with their full source"
desc: "Exact endpoint slopes determine four CRT children; the full source identity gives a sufficient infinite growth criterion and a legal counterexample refutes a finite quotient."
tags: []
sources: []
created: 2026-10-27T16:47:25Z
updated: 2026-10-27T16:47:25Z
---

# Proof: Two-ended lifts with their full source

***

Use the original integer coordinate and map of L4396. Fixed words of
n past and n future letters determine one cell modulo M_n=D(PQ)^n.
Its least center r is positive, as its residue modulo D is 107, and
its inverse and forward endpoints l,u are positive in the same class.
The unique past and future words distinguish its 4^n possible cells.

Changing the center to r+M_n k, while keeping its inner word, changes
the endpoints by the slopes of the two fixed-word affine maps:

```text
l(k)=l+D Q^(2n)k,
u(k)=u+D P^(2n)k.
```

A new past letter s requires l(k)=s modulo P. A new future letter t
requires u(k)=t modulo Q. The multiplying constants are units in the
respective moduli, so CRT gives exactly the k in the statement. The
four pairs give distinct k modulo PQ. Applying the inverse and forward
branches gives the stated l',u'; the new word is s word t. Since
0<=r<M_n and 0<=k<PQ, the child is canonical modulo M_(n+1).
Conversely every depth-(n+1) cell has one such inner word and pair of
outer letters. This proves the exhaustive recurrence from depth zero.

The full original source has not been dropped: l is the positive source
of this cell's entire 2n-letter history. In particular

```text
l-1 < r/(P/Q)^n <= l.
```

Let B=P mu_n. Since mu_n<M_n, B<M_(n+1), so the assertion
mu_(n+1)>=B is exactly the absence of canonical children below B.
If B<M_n, only k=0 can give such a child. It is allowed exactly when
both endpoint residues are binary. This proves the minimum-dependent
test, without a distribution or independence assertion.

For the infinite growth implication put b_n=a_(2n), the least original
source of 2n future letters. L4396 gives

```text
mu_n=(P/Q)^n(b_n-e_n),   0<=e_n<1.
```

The b_n are nondecreasing positive integers. Any step satisfying
mu_(n+1)>=P mu_n gives

```text
b_(n+1)-e_(n+1)>=Q(b_n-e_n)>Q(b_n-1),
b_(n+1)>Q(b_n-1).
```

Here b_1=311297>=Q, and for b_n>=Q the last inequality implies
b_(n+1)>=(Q-1)b_n. Infinitely many such steps therefore force
b_n to infinity. This is sufficient for binary exclusion by L4396.
It does not establish the required infinitude. If b_n stays bounded,
nesting instead makes it eventually constant, and the minima eventually
follow one infinite orbit, mu_(n+1)=F(mu_n).

## A legal failure of the displayed finite quotient

At depth nine the following canonical cells have the same displayed
state (19841,486,11,23):

```text
word 100010000100000010:
r=300515869319334032271058027842080372679297,
l=938211334082875904993856964629049369217,
u=96257404309696422859319922753067722376003302;

word 101100001000101000:
r=322249564360369275982488852173578559291392,
l=1006063987139717968425696613078851527297,
u=103218863867379690130795419301695501631038822.
```

Their four lifts, ordered by (s,t), are 17998,29905,2126,14033.
At lift 17998 their new states are respectively
(11904,6318,66,19) and (24320,25029,66,88). Division exposes
higher endpoint digits not retained in the proposed state. The evidence
reconstructs these cells and all 126 shortcut branches of each positive
original history. This is a finite legal-word check, not a global pd
certification of its endpoints.

Both centers exceed P mu_9. Thus this counterexample refutes the
unrestricted quotient and does not refute a closure using a proved
minimum-dependent restriction. The recurrence and its source price
also transfer to the quinary macro after changing its parameters and
original conductor class; they are not a map-specific exclusion.
