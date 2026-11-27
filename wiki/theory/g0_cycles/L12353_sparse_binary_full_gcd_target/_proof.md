---
name: theory/g0_cycles/L12353_sparse_binary_full_gcd_target/_proof
desc: "A specified primitive sparse binary source has an exact full-gcd nonbinary target with strict original block rank."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L12353_sparse_binary_full_gcd_target/_proof

***

## Exact block identity

Use the notation and literal source of
[[theory/g0_cycles/L12352_primitive_sparse_binary_sources/_index|L12352]].
For the seventeen-letter blocks,

$$
X=134217728,\quad Y=129140163,\quad D_0=X-Y=5077565,
$$

and their numerators are $330667235$ and $339170291$.
Changing positions $8,9$ from $22$ to $13$ subtracts $4478976$ from each
block numerator. Consequently for every mask, including the specified one,

$$
D_0N(t)=D_0N(w)-4478976D.                                  \tag{1}
$$

Writing the affine block map as $F_{v,c}(z)=(Yz+cN(v))/X$, direct
substitution proves $F_{v',c}H_c=H_cF_{v,c}$ for both blocks.
Equation (1) alone does not cancel primes dividing $D_0$.

## Complete divisor and intermediate payment

For $p=80,q=81$, reduce the explicit rational expression (1) of L12352 and
its translate by $-4478976/D_0$. Exact integer gcd calculation gives the
same denominator $c$ for both, with $D_0\mid c$. Thus the boundary map is
integral and the complete gcd is $G=D/c$ on both words. The shared evidence
also computes each numerator by the independent recurrence
$N_{\rm new}=3N+2^S$ and checks its gcd against the original $D$.
This includes every prime of the pole $D_0$.

Starting at each reduced numerator, literal iteration checks every one of
the $K$ source and target rows for exact exponent, positivity and oddness,
then checks the closing row. No rational forcing clear or local-gcd
cancellation replaces these checks. These finite integer calculations are
part of the proof of the specified fixture.

## Original rank

The source is primitive by L12352. In the target the letter three appears
in precisely one residue class modulo seventeen, so every period is a
multiple of seventeen. Its distinct blocks recover the same primitive mask.
Every block lowers $b=\#\{e_i>1\}$ by one, while preserving length and total.
There are $12960$ blocks, giving the stated ranks. The literal phase replay
also proves the stated strict minimum intervals at the original forcing.

The target supplies at least $K$ residue-zero presentations despite
count/$G<2^{-8527}$. Uniform random occupancy is therefore not an upper
bound after conditioning on this complete source. The fixed denominator
$D_0$ prevents inferring an ordinary supplier by specializing $c$ to one.
