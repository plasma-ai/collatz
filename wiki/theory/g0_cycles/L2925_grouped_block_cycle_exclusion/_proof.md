---
name: theory/g0_cycles/L2925_grouped_block_cycle_exclusion/_proof
desc: "The integer cut forces a small full divisor, contradicted by an explicit analytic tail and all 2047 monotone finite representatives."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2925_grouped_block_cycle_exclusion/_proof

Put P=(1,2), U=P^3 (2), V=P^2 (2). At an ordinary cut after
exponent two, x is odd and congruent to one modulo three, so
y=(x+5)/6 is an integer. Direct affine composition gives

    U(y)=a*y+1/4, a=2187/2048,
    V(y)=c*y+1/4, c=243/256.

With u=512/139, v=64/13, these yield
U^r(y)=a^r(y+u)-u and V^t(y)=v+c^t(y-v).
Define

    Lambda=t log(1/c)-r log(a)>0,
    Delta=2^(11r+8t)-3^(7r+5t), C_t=256^t-243^t.

The fixed point of U^r V^t satisfies

    13*(139*y+512)*Delta=15552*2^(11r)*C_t.        (1)

The positive conductor Delta is prime to two and three, the only
prime factors of 15552. Ordinary integrality of y in (1) therefore
forces Delta|C_t. We prove Delta>C_t for all positive-defect r,t.

## Uniform tail and the nonsector range

First suppose r>=2048 and t<2r. Set n=3r+2t and c0=r+t.
Then 0<c0<n/2, n<7r, and

    Lambda=c0 log(4/3)-n log(9/8).

The positive sector bound of
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921]] gives

    Lambda>2^(-18433)*(7r)^(-14/3).

For every r>=2048,

    2^(11r)>2^18434*(7r)^5.                       (2)

At r=2048, use 7r<2^14 and 11*2048>18434+70.
For the induction step, ((r+1)/r)^5<=2^5<2^11.
When Lambda<=1, 1-exp(-Lambda)>Lambda/2>2^(-11r)
by (2). When Lambda>1, the same conclusion follows from
1-exp(-Lambda)>1/2. Hence

    Delta=2^(11r+8t)*(1-exp(-Lambda))>2^(8t)>C_t. (3)

For t>=2r and any r>=1, no logarithm bound is needed:

    exp(-Lambda)<=((2187*243^2)/(2048*256^2))^r.

The base is less than one, and its gap from one is
5077565/134217728>1/2048>=2^(-11r). Equation (3) follows.

## Complete finite remainder

It remains to handle 1<=r<=2047. With z=(243/256)^t,

    Delta/C_t=(2^(11r)-3^(7r)*z)/(1-z).            (4)

Its derivative in z is negative. Thus (4) strictly increases with t,
and it suffices to check the least positive-defect t for each r.
The exact [evidence](evidence/_index.md) maintains

    X=2048^r*256^t, Y=2187^r*243^t,
    C=256^t, D0=243^t

and verifies, for every r in the complete range,

    X>Y, 243*X<=256*Y, X-Y>C-D0.                  (5)

The second comparison is precisely failure of positive defect at t-1.
The least t cannot decrease when r increases, since 2187/2048>1;
the streaming calculation increases t until the first comparison holds.
All 2047 representatives pass. The minimum of (4) in this range is
5077565/6487 at (r,t)=(1,2). Equations (3)-(5) prove the full
inequality. The contradiction to Delta|C_t excludes rotations and
repetitions too, since they describe the same rational fixed orbit.

## Integrality, controls and scope

One actual ordinary cut supplies the integer y in (1). Rational
phases and real lower bounds on the run quotients do not supply it.
Positive 3x-1 cycles have negative logarithmic defect; multiplier five
changes the conductor and both affine blocks. Negative 3x+1 cycles
violate positivity. The retained evidence checks these controls.

**Verification record.** Complete author argument with the explicit
L2921 premise and a complete finite remainder. No independent or Lean
verification is asserted. Arbitrary interleavings are not reduced to
(1); the linked research page gives an exact guarded rational
counterexample to extending its core by block counts alone.
