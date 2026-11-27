---
name: theory/g0_cycles/shifted_gcd/L11928_guarded_a_return_lattice/_proof
title: "Proof of guarded a-landing reconstruction"
desc: "Exact argument and scope controls."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: "2026-10-29T00:00:00Z"
---

# Proof of guarded a-landing reconstruction

***

Put a=3^266, b=2^422 and E=3a-2b. The exact integer comparisons give
0<a<b, E>0, and gcd(E,6)=1. Let d be a positive odd integer. Write A and B
for the two maps in the statement, including their exact valuation guards.

## Coordinate and its domain

Set V(z)=Ez+2bd. An A input has v2(V)=422 and its image satisfies

    V(Az)=(a/b)V(z)+ad.

A B input has v2(V)>=424 and satisfies

    V(Bz)=(3a/(2b))V(z).

If an A input is bo with o positive and odd, its landing is z=ao+d.
Consequently its landing coordinate is

    p=V(z)/a=Eo+3d.

This proves the congruence and positivity in the statement. Conversely,
if p>3d, p=3d modulo E, and p is even, then o=(p-3d)/E is a positive
odd integer. It reconstructs exactly the A input bo and landing

    z=(ap-2bd)/E=ao+d.

An arbitrary integral p does not supply this divisibility by E.

Suppose the next return contains k consecutive B inputs and then A.
The multiplicative B rows divide V by 2^423 each, and the final A input
has v2(V)=422. Thus the landing condition is v2(p)=422+423k. Full
composition, including the A row's additive term, gives

    p_next=3^(266+267k)p/2^(422+423k)+d.                  (1)

For the converse, start with the domain conditions and (1). At the ell-th
B input, 0<=ell<k, V has valuation 422+423(k-ell)>=845. Subtracting 2bd
and dividing by E gives an integer z of valuation 423. At ell=k this
calculation gives valuation 422. The required integrality follows modulo E:
3a/(2b)=1 modulo E, while the A multiplier a/b=2/3 modulo E. Hence all
intermediate z coordinates are integral and

    p_next-3d=(2/3)(p-3d) modulo E.

The original positive affine maps preserve positivity. Their final A landing
again has p_next>3d. This proves the exact guarded converse for each return.
A further prescribed ternary past remains an additional requirement; nothing
here invents the part of the past before bo.

## The actual scale and both exits

For the actual target, K=5C with

    C=310369601280422700989674066019429196920747677297323405336958853511641.

Use a primitive offset d dividing C and the sole scale g=C/d. At an
intermediate B phase the original endpoint condition Z=5gz<M is exactly

    5g*(a*(3a/(2b))^ell*p-2bd) < E*M.

At the preceding A input it is 5gb(p-3d)<E*M_previous. These bounds, the
complete past, and the next-input valuations are separate conditions.
Clearing the coordinate denominator does not imply any of them. No
strict rank or lifetime estimate follows just from (1).

## Exact omitted-domain controls

Here is a short description of an actual-C finite counterexample to dropping
the lattice condition. Start with p=2^422 and t=423. Three times replace

    p by 2^422*((p-C)*a^(-1) modulo 2^t),
    t by t+422.

The resulting 1688-bit p and its next three A-return inputs all have
valuation 422. Direct evaluation gives p>3C but p!=3C modulo E. The
reconstructed (ap-2bC)/E is positive with a 421-bit reduced denominator.
The retained exact checker constructs these integers and checks all four
returns. This is a finite return-coordinate path, not an actual-C cycle.

A closed changed-offset control uses 25 return lengths
(0,...,0,1), with 24 zeroes. Its products give

    D=2^10973-3^6917,       gcd(D,E)=101.

At d=D/101 its return coordinates are integral, close, satisfy every
return valuation and exceed 3d. The reconstructed original phase has
reduced denominator 101. The checker evaluates the full return sum and
all phases. Here d>C, so this is not an actual-C countercycle.

Finally the physical fixture supplied by L11927 follows the complete future
1111011011111000 after past A. The A landings are 5,8,14,15,16. They all
satisfy the reconstruction guard at both K and C scalings. The selected
return B^5 A^2 passes through landing 14. With alpha=a/b and kappa=a/E,
its full additional term is alpha*kappa*K=a^2*K/(bE). Retaining landing
14 pays that term exactly; deleting it makes the proposed endpoint have
valuation -422. The final actual output has valuation 1. The fixture is
neither a cycle nor a fixed-radius zero-source walk.
