---
name: theory/models_computation/pair_trace/L7848_maximal_run_arithmetic_limits/_proof
desc: "Complete argument and precise scope for L7848."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7848_maximal_run_arithmetic_limits/_proof

***

For an odd state x and the shortcut rule T(x)=(a*x+b)/2, put

    z=(a-2)*x+b.

For the controls (a,b)=(3,1),(3,-1),(5,1), z is positive except for the
minus-map fixed point x=1. If z>0, exactly k=v_2(z) successive steps are odd
steps: under an odd step z changes to a*z/2, so its valuation drops by one;
z is even exactly when x is odd. Their endpoint is the even integer

    x_k=(a^k*x+C_k)/2^k,
    C_k=b*(a^k-2^k)/(a-2).

Afterward, halve until the first value <=N, or until the next odd state if
there has been no return. For a root p of the first-exit forest on [1,N],
the first odd step exits; subsequent odd steps strictly increase in the
positive cases under consideration. Consequently the first return, if it
occurs in this block, is exactly the first qualifying halving. If the
incoming affine coordinates are (A,B,Q), the odd block changes them to

    (a^k*A, a^k*B+C_k*Q, 2^k*Q);

j following halvings multiply Q by 2^j. Full coordinates, the original p,
the exact return value, and the physical maximum are retained. Repeated
external odd states certify a cycle rather than a divergent orbit. The
z=0 case is handled as a fixed point. No averaging or new source label
occurs in this compression.

This rule is stronger than a fixed step cutoff: it certifies arbitrarily
long individual blocks. Composing its certified returns in the complete
root graph uses the same original-source accounting as the complete return certificate. Stopping
a finite experiment after J blocks leaves its other rows explicitly unknown;
J is not a theorem about all excursions.

## Arbitrarily many returning blocks

Write W for the word 110 (two odd shortcut steps and an even step):

    W(x)=(9*x+5)/8,             x=3 mod 8.

For any r>=1 choose h>=2 with 2^h=-5 mod 9^r, and set

    b=(2^h+5)/9^r,
    p=8^r*b-5,
    x_j=9^j*8^(r-j)*b-5       (0<=j<=r).

Such an h exists: 2 generates the units modulo 3^(2r). This elementary fact
follows from its order 2 modulo 3 and
v_3(2^(2*3^k)-1)=k+1, proved by the binomial induction; its order is therefore
2*3^(2r-1). One may add multiples of that order to make p arbitrarily large.

Each x_j for j<r is 3 mod 8. Thus these are the actual successive W states
of the single positive integer p. They increase strictly, since W(x)>x
for positive x. For j<r-1 the W endpoint is odd, so W is exactly one full
maximal odd/even block. At the last block x_r=2^h; the preceding odd step
has value 2^(h+1), and its ensuing halvings first return to [1,p]. The first
return therefore takes exactly r maximal blocks. All these sources converge
to 1 and are noncyclic; this is not a conjectural divergent family.

The normalized trace loss can also be arbitrarily small. Put A=(9/8)^r.
At x_r, and unchanged throughout the final halvings, the ratio to the
original inverse-square weight is

    (A*p/(A*p+5*(A-1)))^2.

Hence its loss is less than 10/p. Long certified return chains need not
supply a uniform multiplicative loss. This defeats a fixed macro horizon
and a loss-per-macro closure, but does not defeat an N-dependent or
original-source-dependent certificate. The sources in this counterfamily
vary, which cannot stand in for one fixed escaping source.

The first test constructs the required exponents by exact order lifting
for r=1,...,6. The exponents are 2, 50, 266, 266, 22136, 22136. Every
congruence, intervening guard, endpoint, and number of blocks is checked
with integers. The last example has a 22135-bit original source; no
floating approximation decides its orbit segment.

## Fixed-word divisibility and a limited descent class

Repeating W r times gives

    W^r(p)+5 = 9^r*(p+5)/8^r.

Integrality forces 8^r to divide p+5. For one fixed positive integer p,
therefore, r<=floor(v_2(p+5)/3). This is genuine arithmetic fuel, unavailable
for the negative rational fixed point -5 or a freely chosen parity family.
It explains why arbitrarily long runs from different sources do not make
one infinite positive W orbit.

To test transfer of this fuel between words, let E denote the complete
odd/even block 10 on p=1 mod 8:

    E(p)=(3*p+1)/4.

Whenever E W^s is an actual string of complete blocks, its endpoint is

    x = 3^(2*s+1)*(p+7)/2^(3*s+2) - 5.

For a string ending at another E input, write p=8u-7. The full guards are
equivalent to u=2^(3*s)*v with positive odd v=1 mod 4. In particular
p>=8^(s+1)-7. For s=0,1,2 respectively,

    x-p = (1-p)/4,
          (29-5*p)/32,
          (421-13*p)/256.

These are negative on their guarded positive domains, except for p=1 in
the first case. Thus a positive orbit made only of E and W blocks, with
at most two W blocks between successive E blocks, cannot diverge: its
E-boundary integers strictly decrease until the bounded exception. An
eventual infinite string of W blocks is separately impossible by the
fixed-word divisibility bound. This is a statement about a declared class
of words only; arbitrary Collatz macro blocks are not covered.

## Mixed-word counterexamples and exact remaining gap

The first expansion already occurs at three intervening W blocks:

    V = E W^3 = 10(110)^3,
    V(p)=(2187*p+5069)/2048.

The actual noncyclic witness p=36857 reaches 39361>p, again 1 mod 8,
so the expansion returns to the same E input class. Its full segment is

    36857, 55286, 27643, 41465, 62198, 31099,
    46649, 69974, 34987, 52481, 78722, 39361.

The complete source orbit reaches 1 in 101 shortcut steps, with maximum
179576. This refutes monotone height at arbitrary E-boundary returns; it
does not exhibit divergence. The s<=2 descent conclusion cannot be
extended to all s.

Repeating this particular expanding word still has its own finite fuel:

    139*V^r(p)+5069
      = (2187/2048)^r*(139*p+5069).

Consequently 2^(11*r) divides 139*p+5069 when the repeated word is integral.
The positive integer on the right supplies a bound for one fixed p. This
is the fixed-period positivity mechanism at its valid scope, not a bound
on arbitrary changes of period.

A simple attempt to combine the W fuel with the odd-run fuel fails.
Let F(p)=v_2(p+1)+v_2(p+5). For every h>=3 the actual complete E block

    p=2^(h+2)-7  -->  q=3*2^h-5

has F(p)=2 and F(q)=h+2, while q/p tends to 3/4. Thus the valuation fuel
can replenish without bound in a contraction of bounded logarithmic size.
In particular there is no globally decreasing potential

    c*log(p)+d*F(p),          c,d>=0, (c,d)!=(0,0),

on every positive maximal odd/even block: for d>0 this family defeats it,
and for d=0 the complete block 11->17->26->13 defeats it. Nor can a
constant bound per E transition pay the fuel increase. These statements
concern this displayed local class, not all signed, nonlocal, or
source-conditioned potentials. They do not impose a noncyclic hypothesis
on the universal local inequality being refuted. The finite examples
h=3,5,8,12,16 are additionally certified to reach 1. At h=5 the concrete
noncyclic edge is 121->182->91, with fuel 2->7.

The natural full-history version has not been bounded. If the original
label is n and the current state is (A*n+B)/Q, the repeated-V fuel is

    v_2(139*(A*n+B)+5069*Q) - v_2(Q).

The original label remains fixed, but both affine coordinates and the
word's fixed-point numerator change. Positivity bounds one repetition by
the size of this integer; it supplies no uniformly summable charge when
the word changes. Replacing this expression by a fresh independent
valuation or by a fresh source would lose exactly the required invariant.
An estimate on these coupled changes is unknown here, not proved false.
