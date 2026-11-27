---
name: theory/g0_cycles/L2591_ordinary_prefix_rational_shadows/_proof
desc: An expanding exponent-one tail and one long division close arbitrarily near a genuine ordinary prefix without preserving its integer closure.
tags: []
sources: []
created: 2026-10-27T14:56:00Z
updated: 2026-10-27T14:56:00Z
---

# theory/g0_cycles/L2591_ordinary_prefix_rational_shadows/_proof

***

Let the fixed prefix endpoint map be u*x+beta, with u>0, beta>=0
and b=u*a+beta. Appending t rows of exponent one sends its endpoint
z to (3/2)^t(z+1)-1. One last exponent M then gives the full map

    x -> lambda*(u*x+beta+1)-2/2^M,
    lambda=3^(t+1)/2^(t+M).

Whenever lambda*u<1, its unique fixed point is

    x=[lambda*(beta+1)-2/2^M]/[1-lambda*u].

Choose t,M tending to infinity so that lambda tends to a/(b+1).
This is possible because alpha=log_2(3/2) is irrational: a rational
value would equate a positive power of 3 with a power of 2. The positive
multiples of an irrational alpha are dense modulo one. For completeness,
pigeonhole gives nonzero steps q*alpha modulo one arbitrarily close to
zero, either clockwise or counterclockwise. The successive nonnegative
multiples of such a step visit a grid with gaps at most its distance
from zero before making a full turn. Translating this grid by any
starting multiple proves density of every positive tail. Apply it to

    log_2 lambda=log_2 3+t*alpha-M

and the target log_2(a/(b+1)); choose the integer M to remove the
integer part of the difference. Since t tends to infinity, M does too.

The limiting full gain is u*a/(b+1)<1, because b+1=u*a+beta+1.
The limiting fixed point is a. The finitely many prefix vertices are
continuous affine functions of x and all exceed one at a, so they
remain above one for sufficiently close approximations. The appended
exponent-one values increase whenever their starting value exceeds one.
The last row returns to x>1. Thus every vertex of each sufficiently
late closed rational source exceeds one.

For sufficiently large M it exceeds every exponent of the prefix and
also exceeds one. It occurs exactly once, so the whole word is primitive.

It remains to show x!=a for all sufficiently late choices. For any
contracting word with total length K and exponent sum E, write
D=2^E-3^K. Its rational fixed vertices are C_i/D with integer full
unit carries C_i, and the rotation identity gives

    2^e_i C_(i+1)=3C_i+D.

Here D and every C_i are odd. If one fixed vertex were the integer a,
D would divide its carry, hence every carry by the displayed identity
and gcd(D,2)=1. All fixed vertices would then be odd integers with
exact prescribed exponents. But a positive odd integer b supports at
most v_2(b+1)-1 consecutive exact exponent-one rows: its jth formal
iterate is 3^j(b+1)/2^j-1, which is even at j=v_2(b+1).
Therefore an appended all-one run of unbounded length cannot occur
when x=a. This proves the required inequality.

Finally, an affine relation F with nonzero slope A and F(a)=0 has
F(x)=A(x-a), nonzero and tending to zero. The prefix coefficients and
every two-sided exponent window contained there are unchanged. The
argument makes no assertion about gcd(K,E) on the approximating
sequence; imposing that extra condition would require a further input.
