---
name: theory/g1_tower/L12589_accumulated_pd_clearance/_proof
title: "The ordinary depth clock bounds pd endpoint growth \u2014 proof"
desc: |
  A positive coefficient in the clock identity makes accumulated pd clearance dominate every logarithmic endpoint allowance.
tags: []
sources: []
created: 2026-10-30T11:15:00Z
updated: 2026-10-30T11:15:00Z
---

# The ordinary depth clock bounds pd endpoint growth — proof

***

Put rho=2/3, beta=log2(3/2), gamma=log2(4/3)=1-beta. For a
binary word, d_t is its remaining odd-run length and a pd time is a suffix
maximum of the score 3d_t-2t. At odd ordinal j, E_j counts all preceding
even letters, c_0=2^E_0-1 and c_j=2^E_j-2^E_(j-1) for j>0.
Thus F=sum c_j z^j is the complete literal series. The native integral
lattice at m has degree caps (m-1,m-2,m-2), contact A(z,F)=O(z^(2m-2))
and full norm sum_(a,j)|P_j[a]|rho^a. Selection means A(rho,-C)!=0
at the unchanged ordinary positive C. A nonzero nonnegative point image
(P0(rho),-P1(rho),P2(rho)) is a sufficient selection condition.

Let U_i be the odd ordinal at the endpoint of a pd run and E_i its preceding
even count. Between this endpoint and the next pd anchor are A_i odd and
B_i even letters; its depth is r_(i+1). Put

    Q_i=3r_(i+1)-2(A_i+B_i),  delta=2-3 beta>0.

[[theory/g1_tower/L12576_pd_endpoint_deposit_budget/_index|The complete pd-run criterion]] gives Q_i -> infinity under full H1, including all interior pd times.
At the next anchor let `kappa=r_(i+1)+E_i+B_i-beta(U_i+A_i)`.
Direct substitution gives the exact identity

    delta A_i+5 B_i+Q_i=3(beta U_i-E_i+kappa).                 (CI)

[[theory/g1_tower/L12586_quadratic_source_plateau/_index|The ordinary depth clock]] and the polynomial mass bound give
`kappa<=O_C(log(U_i+A_i+2))`. Since delta>0 and Q_i is eventually positive,
(CI) first implies A_i=O_C(U_i): for A_i>=U_i the logarithm is o(A_i),
and for A_i<U_i the assertion already holds. Consequently kappa=O_C(log U_i).
Also

    U_(i+1)=U_i+(5A_i+2B_i+Q_i)/3
       <=U_i+(5/delta)(beta U_i-E_i+O_C(log U_i)).             (EG)

The last step uses nonnegativity of A_i,B_i,Q_i and coefficient comparison.
In particular

    limsup U_(i+1)/U_i <= 1+5beta/delta = 12.932531...,
    log U_i=O_C(i).

After discarding finitely many early intervals, define S_i=sum_(j<i) Q_j.
Cesaro averaging and Q_j->infinity give

    S_i/i -> infinity, and therefore S_i/log(U_i+2) -> infinity. (SC)

For the general statement the displayed clock bound is a hypothesis. For an ordinary orbit it follows from L12586 and polynomial mass; the complete-source argument gives that mass on a divergent positive orbit. Nonnegative gap counts and delta>0 are essential. The corresponding quinary delta is negative.
