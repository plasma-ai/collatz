---
name: theory/g1_tower/L10785_parity_repunit_interface/_proof
desc: |
  Either repunit factor and either excess parity give an exact seed, common endpoint, size filter and necessary first-drop law.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L10785_parity_repunit_interface/_proof

***

**Dependency roles.** [[theory/g1_tower/L10773_equal_clock_small_inverse/_index|L10773 supplies the necessary numerator size bound and the equal-clock partner criterion]].

The construction allows either excess parity and either factor, including a
factor with zero prime valuation. Full realization of the partner is separate.

Let q be 3 or 5, Q=q^d>A=2^h, B=Q-A, e>=1, x=2^e,
eta in {0,1}, E=2e+eta, H=2^E, and choose either epsilon in {-1,1}.
Set

    T=x+epsilon,   k=v_q(T),   C=T/q^k,
    M=q^(du-k),    du>k,
    F_w=w*x^2-s*x+s*epsilon,    w>=1.

Unlike the original interface, k is allowed to be zero and no sign
of T is privileged. The identities below require only these definitions.

## Arithmetic interface and separate obligations

Choose an integer w satisfying M divides F_w and put z=C F_w/M.
The polynomial identity is

    T F_w=s+x^2(wT-s),       Q^u z=s+x^2(wT-s).            (O0)

Thus z is a positive odd integer. The exact final excess is E precisely
when

    wT-s>0,          v2(wT-s)=eta.                        (O1)

The first inequality is needed for a positive endpoint. Integrality of
the two endpoints is a separate bank condition

    wT=s modulo B.                                       (O2)

Indeed, Q=A modulo B and x is invertible modulo B; (O0) gives the
equivalence with A^u z=s modulo B. Under (O1)--(O2), the endpoints are

    n=(wT-s)/(2^eta B),       m(u)=(A^u z-s)/B.            (O3)

They are positive odd integers. For fixed w,T,eta and Q,A, n is common
to every admitted clock u. This is not a claim that the old uniqueness
bound for the coefficient has already been proved for this extension.

Starting at m(u), the seed h^(u-1),h+E is exact. Before the last edge,
the bank at step j is

    m_j=(Q^j A^(u-j)z-s)/B,       0<=j<u.

The formula proves integrality and positivity; for j<u-1 its next
quotient by A is odd, so the valuation is exactly h. Equations
(O0)--(O1) prove the final letter h+E and endpoint n. Nothing in this
seed calculation returns n to m(u).

Impose the signed integer clock, with X=A^u H and Y=Q^u, and the
same exact necessary size bound

    z <= Z=(H-1)Q^(u-1)(Q+AH)/abs(X^2-Y^2).

This is equivalent to w<=W(u), where R=X/Y and

    W(u)=[(H-1)(1+AH/Q)/(T*abs(R^2-1))+s*x-s*epsilon]/x^2. (O4)

For eta=0, w even, the preferred sign and w=2v recover the original
interface. For eta=1, (O1) requires w odd and fixes its residue modulo
four; for e>=2 that residue is w=-s*epsilon modulo four. Allowing k=0
also changes which coefficients are q-units. Therefore neither the
old 3-unit assertion nor every large-depth height estimate is silently
transferred to the new parameter set.

## First drop and full integrality

Put

    alpha=Bn+s=[wT+s(2^eta-1)]/2^eta.                     (O5)

If alpha=0, necessarily s=-1 and B=n=1. Then n=1 is fixed with
letter h and cannot supply a partner of positive excess. Otherwise
put a0=v2(alpha).

For eta=0 this is v2(w), recovering 1+v2(v) in the old convention.
For eta=1 it is v2(wT+s)-1. Along a letter h, the transformed bank
variable Bn+s is multiplied by Q/A. More explicitly,

    Qn+s=Q(Bn+s)/B-s*A/B.

If a0>h, its valuation is h and a0 decreases by h after the step;
if a0<h the first valuation is a0; at equality it is strictly above h.
Hence a partner of length u and positive total excess must satisfy

    a0=hr,             1<=r<=u.                            (O6)

Its first r-1 letters are h and its rth is above h. This remains only
a necessary condition. The complete deterministic u-step partner must
still have every valuation at least h, total excess E, and endpoint
m(u). The existing decoder is called with this E and, on success,
replays every bank and every exact valuation in the resulting cycle,
including coprimality to 2q. These are actual integer cycles; an
inverse residue, (O6), or the local seed alone is not called a cycle.

The unit conclusion also follows directly from the closed edge equations:
modulo q, every incoming edge gives 2^K m_next=s, so q divides no bank.
Every bank is odd because each edge uses its exact binary valuation.
Thus the complete return criterion proves the natural-unit condition
without relying on a finite decoder test.
