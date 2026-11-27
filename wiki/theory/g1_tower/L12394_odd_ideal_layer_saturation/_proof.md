---
name: theory/g1_tower/L12394_odd_ideal_layer_saturation/_proof
desc: Complete high binary layers stabilize at the ceiling with its odd ideal factor.
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g1_tower/L12394_odd_ideal_layer_saturation/_proof

***

Let K be the embedded complete lattice, f(K)=delta Z, nu=v2(delta),
D=delta/2^nu, and choose u with f(u)=delta. Put L=ker f, decompose
u=p+w with p perpendicular to span L, and set R=||p||>0.
At t=nu+h the entire class and difference lattice are

    A_h=2^h u+L+2^(h+1) Z u,
    Gamma_h=L+2^(h+1) Z u.

Here h>=0 is an integer. Write lambda_h for the full class minimum,
mu_h for the minimum norm of an intrinsic Gamma_h-dual pairing with
the offset in Z+1/2, and Theta_h=2^(nu+h+1)mu_h.

Every odd dual has a unique root-space component eta in L* and an integral
extension index j. Its exact squared norm is

    ||eta||^2 + ((2j+1)/2^(h+1)-<eta,w>)^2/R^2.          (L1)

This follows by pairing with L and with2^(h+1)u, retaining the odd pairing
with2^h u. In particular eta=0,j=0 gives

    mu_h <= 1/(2^(h+1)R),
    Theta_h <= 2^nu/R = delta/(D R).                    (L2)

The vector p/(2^(h+1)R^2) is an odd dual. It is the canonical evaluation
functional divided by the ODD value-ideal factor D. The odd value-ideal factor must therefore remain in the ceiling.

If L has positive rank, let sigma=lambda_1(L*). When
2^(-h-1)/R<=sigma, every eta!=0 in (L1) costs at least sigma^2, while
eta=0 attains1/(4^(h+1)R^2). Therefore

    mu_h=1/(2^(h+1)R), Theta_h=2^nu/R                    (L3)

at EVERY sufficiently large h. If L=0 this is true for all h. The complete
high-layer minimum stabilizes, rather than merely approaching an unspecified
interval. Primal rounding also gives

    2^h R <= lambda_h <= sqrt(4^h R^2+rho(L)^2),
    lim 2^(nu+h)/lambda_h=2^nu/R.                       (L4)

In the joint embedding, V=span K and e_C=(0,...,0,C,1) represents f.
Its projection is delta*p/R^2, because it vanishes on span L and
pairs with u to give delta. Thus ||projection_V e_C||=delta/R. It implies
2^nu/R<=sqrt(C^2+1)/D. All of these are integer consumers and generic
geometry, not a prohibition on an H1-conditioned contradiction proof.

**Literal counterexample to a delta/R supremum.** Take the
positive seed x0=2, C3, grade1/order1, F(0)=1, wc1. The joint lattice has

    u=(0,1,0,2,0), f(u)=6,
    ell=(1,-2,1,-1,3), f(ell)=0.

Here delta6,nu1,||ell||^2=16 and R^2=4. Thus delta/R=3, while
Theta_h=1 for every h>=0. Exact whole-dual minima at h0,1,2,3,8 confirm
the formula. This source satisfies every literal finite condition used by
the generic layer statement; no infinite H1 assertion is made.

**Verification record.** Author-recorded complete proof. The exact seed2 layer checks are part of the complete-class evidence entry point. No H1 growth estimate is implied.
