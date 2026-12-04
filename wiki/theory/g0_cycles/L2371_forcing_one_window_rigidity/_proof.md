---
name: theory/g0_cycles/L2371_forcing_one_window_rigidity/_proof
desc: "Exact argument and scope for L2371."
tags: []
sources: []
created: 2026-10-27T23:25:00Z
updated: 2026-10-27T23:25:00Z
---

# theory/g0_cycles/L2371_forcing_one_window_rigidity/_proof

***

## Mirrored windows

Let rho be the unsigned numerator of the literal length-2t word. Put
E_j=sum_(i<j) w_i and h_j=sum_(i=j)^(j+t-1) w_i-a, so |h_j|=H.
Affine composition at the two windows gives exactly

    Delta rho = Delta P * 2^E_j * 3^(t-j-m) * (3^t+2^(a+h_j)).

The factor outside the parentheses is a unit modulo DM. The positive odd
integers D,M are coprime to each other and to six. Reducing the factor in
parentheses modulo D and M, respectively, gives

    gcd(DM,3^t+2^(a+h_j)) = gcd(D,2^H+1)gcd(M,2^H-1) = G.

The same statement for h_j=-H follows by multiplying by the unit 2^H.
For an ordinary forcing-one cycle the affine fixed-point formula is
x=rho/(2^(2a)-3^(2t)); hence DM divides both complete numerators. Therefore
DM/G divides Delta P. Unsigned injectivity at fixed length and total
makes this increment nonzero for a changed window.

The exact width from L2368 is

    (2^(E-m)-1)(2*3^(m-1)-2^m) < (2/3)*3^E.

Since D is a positive integer, DM>2*3^t. Also G<=2^(2H)-1. It follows that

    (2/3)*3^E > |Delta P| >= DM/G > 2*3^t/(2^(2H)-1),
    E > t+1-2H log_3(2).

No Diophantine approximation input is required for this bound.

## One interval and two complete blocks

For a single interval the context coefficients in L2368 are powers of
two and three, with a sign in the signed equation. They are units modulo
the full residuals. Retaining interval parity makes the head contribution
unchanged, so the complete divisibilities imply q_D|Delta P and
q_M|Delta J. The unsigned width applies to exponent changes; signed
injectivity applies only when the exponents are fixed.

For two complete blocks of clocks X,Y, concatenation gives
K=eps_2 Y J_1+X J_2. If both parities are retained, its increment is
exactly the same expression in the increments. For q|X^2+Y^2, X and Y
are units modulo q. From q|eps_2 Y u+Xv, squaring gives
X^2 v^2 = Y^2 u^2 = -X^2 u^2 modulo q, so q|u^2+v^2.
Each J is odd, hence u,v are even. Since q is odd, a nonzero squared
norm is a positive multiple of 4q. Fixed-exponent signed injectivity
ensures nonzero increments for a nontrivial flag operation.

The hypothesis cannot be discarded: (3,1,3) with flags {0} has
(P,J)=(49,-31), while (3,3,1) with flags {1} has (97,-31).
Both are admissible at H=2 with the same clocks and parity. They change
exponents and flags but have zero signed increment. An operation with
zero signed increments must be tested by its unsigned increments; it
has no positive signed norm floor.

## Controls

The context and norm identities hold with any odd multiplier p in place
of three and its own complete residuals. They concern replacements, not
cycle exclusion. Changing the forcing changes the residual divisibilities;
a denominator-clearing control cannot be inserted into the forcing-one
bound. Positive 3x-1 cycles, negative 3x+1 cycles and the multiplier-five
cycles therefore remain consistent with these local restrictions.
