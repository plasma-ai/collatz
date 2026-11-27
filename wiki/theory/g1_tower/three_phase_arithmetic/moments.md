---
name: theory/g1_tower/three_phase_arithmetic/moments
desc: Common three-phase moment, bank, and coefficient-content conventions.
tags: []
sources: []
created: 2026-10-26T06:44:00Z
updated: 2026-10-26T06:44:00Z
---

# theory/g1_tower/three_phase_arithmetic/moments

***

Let a be an odd positive integer, q=a/2, d>=1, eta in {1,-1}, and

    phi(3b+r)=3b(b+1)/2+r(b+1), 0<=r<3,
    p_j=phi(j)+dj,
    w_j(q,X)=q^{p_j}X-eta sum_{l=0}^j 2^l q^{p_j-p_l},
    W_n(q,X)=det(w_{i+j}(q,X))_{0<=i,j<n}.

Equivalently w_0=X-eta and
w_j=q^{d+ceil(j/3)}w_{j-1}-eta 2^j for j>=1. After specializing q,
the coefficients lie in Z[1/2]. For an odd prime p, content valuation means
the minimum p-adic valuation of all polynomial coefficients; the zero
polynomial is assigned valuation +infinity. Clearing powers of 2 does not
change these valuations.

The bank substitution is X=-a^d M for both signs. Its p-content change is

    min_k(v_p(c_k)+dk v_p(a))-min_k v_p(c_k)

for W_n=sum c_k X^k. It is zero for p not dividing a, and lies between
zero and d deg(W_n)v_p(a) otherwise. In particular the 3-adic bank
substitution at a=3 contributes at most dn, and cannot alone supply cubic
content growth.

The sign identity is W_n^-(q,X)=(-1)^n W_n^+(q,-X), so coefficient
contents agree for both offsets. For an actual multiplier-a orbit chart,
y=(a-2)x+eta=2^d M. At a=5 this retains 2^d M=eta mod3, in
particular y=1 mod3 for the positive offset. Formal polynomial variables
do not assert chart realizability.
