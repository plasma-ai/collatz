---
name: theory/g1_tower/L11763_pointwise_dual_price/_proof
desc: "A fixed affine lattice point has a dual phase price equivalent to its distance, without a character-order factor."
tags: []
sources: []
created: 2026-10-29T15:45:00Z
updated: 2026-10-29T15:45:00Z
---

# theory/g1_tower/L11763_pointwise_dual_price/_proof

***

Let L be a Euclidean lattice of rank n>=1 in E, and w in E. Define

    mu(w,L)=min_(l in L)||w+l||,
    nu(w,L)=sup_(0!=y in L^*) dist(<y,w>,Z)/||y||.

Every dual phase is unchanged on w+L. Cauchy--Schwarz gives nu<=mu.
If nu=0, duality gives w in L, so both are zero.

## Gaussian upper bound with no character-order loss

Write rho_s(x)=exp(-pi||x||^2/s^2). The Gaussian estimate derived in
[[theory/g1_tower/L11748_parity_coset_transference/_index|L11748, Gaussian estimate with constants]] states

    rho_s({x in L+w:||x||>=s sqrt(n)})<=beta^n rho_s(L),
    beta=sqrt(2 pi e)exp(-pi)<0.18.

Its proof uses Gaussian Poisson summation, including shifted lattices.
Put Gamma=L^* and Theta(s)=sum_(y in Gamma)exp(-pi s^2||y||^2).
Poisson summation expresses Theta(s) as s^(-n)/covol(Gamma) times
rho_s(Gamma^*). The latter factor has nonnegative derivative, so

    Theta'(s)/Theta(s)>=-n/s.

Differentiation of the original absolutely convergent Gaussian series gives
Theta'(s)/Theta(s)=-2 pi s E_s(||y||^2). Consequently
E_s(||y||^2)<=n/(2 pi s^2). Twisted Poisson summation now gives

    rho_s(L+w)/rho_s(L)=E_s(cos(2 pi<y,w>))
       >=1-2 pi^2 E_s(dist(<y,w>,Z)^2)
       >=1-pi n nu^2/s^2.

For nu>0 choose s=sqrt(2 pi n)nu. The ratio is at least 1/2. If the
shifted lattice had no point of norm below s sqrt(n), the tail estimate
would instead make it at most beta^n<1/2. Therefore

    nu<=mu<sqrt(2 pi)n nu.

No rationality or bounded-order assumption on the phase character is used.

## Full affine fibers and exact integer coordinates

Let v be in a containing Euclidean space, v=w+v_perp with w in E.
The minimum squared norm m(v+L)^2 is ||v_perp||^2+mu(w,L)^2, so

    ||v_perp||^2+nu^2 <= m(v+L)^2
       <= ||v_perp||^2+2 pi n^2 nu^2.

For an integer row basis B of L put G=B B^t, D=det G, C=adj G,
r=Bv and a=C r. When v is integral, all D,C,r,a are integral.
Every dual vector is y(z)=z^t G^(-1)B for z in Z^n, and

    ||y(z)||^2=z^t C z/D,   <y(z),v>=z^t a/D.

Thus with rem_D(t)=dist(t,D Z),

    nu^2=sup_(0!=z in Z^n) rem_D(z^t a)^2/(D z^t C z).

Every individual z supplies a lower bound for the entire affine fiber.
Changing v by B^t u changes a by D u; an integer basis change merely
reparametrizes z. The formula retains the complete Gram denominator.

## Scope of phase sensitivity

For L=N Z x Z and w=(0,1/2), nu=mu=1/2 for every N>=1, whereas
lambda_1(L^*)=1/N. A dual vector (a/N,b) has zero phase if b is even;
if b is odd its phase is 1/2 and its norm is at least one. The vector
(0,1) attains the bound. Small dual vectors with integral phase are harmless
for this particular point. In rank one the phase triangle inequality
dist(mt,Z)<=|m|dist(t,Z) proves nu=mu exactly, even for arbitrarily small
nonzero rational phases. These examples do not bound the actual trace
phase quantity; that is a separate source-specific assertion.
