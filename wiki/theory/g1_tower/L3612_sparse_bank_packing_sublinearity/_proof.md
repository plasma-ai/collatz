---
name: theory/g1_tower/L3612_sparse_bank_packing_sublinearity/_proof
desc: A fixed positive three-coordinate S-unit estimate makes each long run sublinear in phase and bank height; vanishing tail weights then control the entire ordered packing.
tags: []
sources: []
created: 2026-10-27T03:07:55Z
updated: 2026-10-27T03:07:55Z
---

# theory/g1_tower/L3612_sparse_bank_packing_sublinearity/_proof

***

Write alpha=log2(3), M=1+2^L, L>=1. A maximal run [l,K) of
3^a*M-1 has l>=1. Its canonical offset
c=2^l-(3^a*M modulo 2^l) is positive odd, less than 2^l and less
than 3^a*M, and satisfies v2(3^a*M+c)=K. Its length obeys
K-l<=K-log2(c).

Apply Evertse (1984), Theorem 2, display (14), over Q with
S={infinity,2,3}, T={2}, to the three coordinates

```text
3^a, 3^a*2^L, c.
```

They are positive integers, so every nonempty subsum is nonzero.
Their maximum dyadic norm is one, their sum has dyadic norm 2^-K,
and the product of their S-norms is at most c. Their ordinary height
H is less than 3^a*(1+2^L). Thus for every eta>0 there is C_eta,
independent of a and L, such that each run length is at most

```text
eta*(alpha*a+L+1)+C_eta.                               (1)
```

The same holds for every all-one subinterval. The dimension is always
three; the number of selected packing intervals does not enter (1).

Fix a packing endpoint A, and put S_R=sum_(r<=R)w_r. Spatial
disjointness bounds total selected length by alpha*A+L+2.
Applying (1) to the first R ranked lengths and the largest tail
weight to the rest bounds the unpriced reward by

```text
eta*S_R*(alpha*A+L+1)+S_R*C_eta
  +w_(R+1)*(alpha*A+L+2).                              (2)
```

Discarding the threshold only enlarges this upper bound. Given any
epsilon>0, first choose fixed R so that w_(R+1) is sufficiently small,
then eta so that gamma=eta*S_R+w_(R+1)<min(epsilon,p/alpha).
If all weights vanish, the assertion is immediate. After subtracting
p*A, (2) is at most

```text
gamma*L+C_(epsilon,w,p),
```

because the coefficient alpha*gamma-p of A is negative. Taking the
supremum over every packing and endpoint gives
0<=P_(w,s,p)(1+2^L)<=epsilon*L+C_(epsilon,w,p).
Divide by L and let L tend to infinity, then let epsilon decrease to
zero. This proves the claim. Since log2(1+2^L)/L tends to one, the
asserted failure of a universal positive linear height lower bound
follows.

All weights, prices and thresholds are fixed before the bank parameter
varies. This family is used only to test a proposed resource-cost bound;
it does not replace the fixed positive integer in the H1 telescope.
