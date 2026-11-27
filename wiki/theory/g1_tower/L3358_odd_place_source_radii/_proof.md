---
name: theory/g1_tower/L3358_odd_place_source_radii/_proof
desc: "Positive integer growth, odd-run endpoints and exact atom valuations determine the stated radii."
tags: []
sources: []
created: 2026-10-27T13:06:38Z
updated: 2026-10-27T13:06:38Z
---

# theory/g1_tower/L3358_odd_place_source_radii/_proof

Let a>=3 be odd, eta in {1,-1}, and let one positive integer orbit have
infinitely many even and odd steps. Let e_m be its even gap after m odd
steps, J_m=sum_(i<=m)e_i, and z_m its odd state after that gap. Put

    V_m=(a-2)z_m+eta, d_m=v2(V_m),
    f_m=eta 2^J_(m-1)(2^e_m-1), W_m=2^J_m V_m,
    (1-aq/2)W(q)=Y+f(q), Y=(a-2)x_initial+eta.

The possible zero V_m for a=3, eta=-1 leads to the all-odd fixed
orbit and is excluded by the infinitely-many-even-steps hypothesis.
Write L_-=liminf J_m/m and L_+=limsup J_m/m. Then exactly

    R_infinity(f)=2^(-L_+), R_2(W)=2^(L_-).

For every fixed odd prime p,

    R_p(f)=R_p(W)=1.

Consequently, for every finite set S of odd primes,

    R_infinity(f) R_2(W) product_(p in S) R_p(W)
      =2^(L_--L_+) <= 1.

This holds also for a=5, eta=1 and nondegenerate positive 3x-1
orbits. No extra odd place increases this product.

### Proof

For positive integer x an odd step increases x by at most (a+1)/2;
an even step divides by two. Thus

    1 <= z_m <= x_initial ((a+1)/2)^m 2^(-J_m).

In particular J_m=O(m) and e_m=O(m). These bounds use one positive
integer orbit; they are not assumed for arbitrary formal shadows.
When e_m>0,

    2^(J_m-1) <= |f_m| < 2^J_m.

Between deposits J_m is constant, so J_m/m decreases. Its limsup
is attained along deposit indices. The root test gives the exact
real-radius formula.

The dyadic radius of W is 2^(liminf (J_m+d_m)/m). All d_m>=1.
From every ordinal m proceed to the final odd state of its run,
ordinal k>=m. Then J_k=J_m and d_k=1, giving

    (J_k+d_k)/k <= (J_m+1)/m.

Run ends occur arbitrarily far out. This proves the asserted liminf
equality and the exact dyadic-radius formula.

Fix an odd prime p, and let r=ord_p(2). If r does not divide e,
v_p(2^e-1)=0. Otherwise

    v_p(2^e-1)=v_p(2^r-1)+v_p(e/r).

To derive this without an external premise, write z=1+p^h u,
p not dividing u. The binomial expansion gives v_p(z^p-1)=h+1
for odd p. An exponent coprime to p leaves valuation h unchanged.
Iteration proves the identity. Therefore at every nonzero atom

    v_p(f_m) <= C_p+log_p(e_m)=O_p(log(m+1)).

There are infinitely many nonzero atoms and every coefficient is
integral. Hence liminf v_p(f_m)/m=0 and R_p(f)=1.

All W_m are integral. If R_p(W)>1, some epsilon>0 would give
v_p(W_m)>=epsilon m for all sufficiently large m. The recurrence

    2 f_m=2 W_m-a W_(m-1)

would force v_p(f_m)>=epsilon(m-1) for every large m, contrary
to the logarithmic bound along the infinite deposit subsequence.
Thus R_p(W)=1. This argument also covers p dividing a.

The conclusion concerns these disc radii and finite products only.
It does not exclude other analytic domains, additional coefficient
hypotheses, or cancellation estimates for specific forms. No external
rationality theorem is consumed.
