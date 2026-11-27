---
name: theory/g1_tower/L12577_sparse_nonliteral_integer_source/_proof
title: A sparse nonliteral integer-source control — argument
desc: |
  A nonnegative nonrational integer series has bounded real mass, arbitrarily long late zero gaps and 2-adic value minus three, but is not literal.
tags: []
sources: []
created: 2026-10-30T03:48:27Z
updated: 2026-10-30T03:48:27Z
---

# A sparse nonliteral integer-source control — argument

***

This proves [[theory/g1_tower/L12577_sparse_nonliteral_integer_source/_index|L12577]] at author standing. All displayed finite prices concern the complete coefficient arrays and the original source.

Put rho=2/3, d=m-1 and N=2m-2. For an integer series F=sum c_k z^k, write s_k=[z^k]F^2. The native lattice Lambda_m consists of integral A=P0+P1 X+P2 X^2 with deg P0<=m-1, deg P1,P2<=m-2 and A(z,F)=O(z^N). Its full weighted norm is sum_(j,a)|P_j[a]|rho^a. For an integer C put I_m(A)=3^(m-1)A(rho,-C). A form is selected when this value is nonzero; an absent selected minimum is infinity.

Set C=3, B_j=j(j+1)/2, M_0=3. Recursively put

    c_(B_j)=(-M_j) mod 2^(j+1), chosen in [0,2^(j+1)),
    M_(j+1)=3^(j+1)(M_j+c_(B_j))/2^(j+1),            (D1)

and put all other coefficients zero. At the cut B_j,

    C+F_<B_j(rho)=rho^(B_j) M_j.                    (D2)

Induction proves (D2) and M_j positive integral. Its valuation is at least
B_j, so the infinite 2-adic value is F(rho)=-3. On the real side,

    sum c_k rho^k <= sum_j 2^(j+1)rho^(j(j+1)/2)<infinity.

There are arbitrarily long zero gaps. There are infinitely many nonzero
deposits: a finite nonnegative polynomial could not have value -3. The
series is nonrational, either by the late-gap recurrence argument or because
a rational function converging at this positive real rho would have the
same rational value in the real and 2-adic evaluations, an impossibility.

The first deposits are (B,c)=(0,1),(1,2),(3,6),(6,15),(10,26),(15,16).
This is **nonliteral**: already 1+c0+c1+c3=10 is not a power of two.
That exact failed cumulative-clock equation identifies the missing input.

Let g_m=gcd I_m(Lambda_m), alpha=log2(3), r_m=rank Lambda_m, and let
lambda_(r_m) be its last successive minimum for the stated weighted norm.
By [[theory/g1_tower/L10462_normal_fixed_source_escape/_index|the adjacent normal determinant]], cofinal qualitative escape holds and g_m>0 cofinally. At every such order the
actual fixed integer C=3 and its ordinary consumer force

    v2(g_m)-alpha(m-1)-log2 lambda_(r_m) <= 2log2(3).  (D3)

Indeed, a nonzero source functional has kernel rank r_m-1, so every
independent set of r_m forms contains a selected form. Therefore the last
successive minimum is at least the selected minimum, which is at least
g_m/(3^(m-1)C^2), and hence at least 2^(v2(g_m))/(3^(m-1)C^2).

Thus bounded real mass, nonrationality, and arbitrarily long zero gaps do
NOT imply unbounded balance room. This is a constructed counterexample to
that attempted implication, not merely an invocation of the ceiling.
[[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|the complete integral-block evidence]] generates it exactly; at m=20,32 the entire normal
bases have V=38,62. The computed room lower bounds are -0.6713 and 1.4489.
Those rounded finite numbers are illustrative; (D1)-(D3) prove the infinite failure.

Trying to literalize this control fails at its third deposit: after complete
c0=1,c1=2 the even clock is 2, so the next nonzero coefficient would have
to be 4(2^r-1), never 6. The freedom to choose the residue in (D1) is precisely
the freedom the literal law removes. A repair must consume that law, not just
rename the gaps as H1.
