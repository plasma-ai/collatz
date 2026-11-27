---
name: theory/g0_cycles/L2922_two_run_cycle_exclusion/_proof
desc: "A complete conductor divisor, an explicit logarithm tail, and a monotone finite remainder exclude the two-run class."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2922_two_run_cycle_exclusion/_proof

All logarithms are natural. Write P=(1,2), E=(2), and

    p=(9/8)^r, q=(3/4)^t,
    Delta=8^r 4^t-9^r 3^t,
    Lambda=t log(4/3)-r log(9/8)>0.

The two affine runs satisfy

    P^r(x)=p(x+5)-5,
    E^t(x)=1+q(x-1).

Their fixed point, read just before P^r, is therefore

    x+5=6(1-q)/(1-pq)
       =6*8^r*(4^t-3^t)/Delta.                    (1)

The odd integer Delta is prime to three. If x is an ordinary integer,
(1) forces Delta to divide 4^t-3^t. We prove the strict opposite size
inequality. It then excludes every rotation and every repeated
presentation, since those have the same rational orbit.

## The uniform tail

Suppose r>=8192. First let 0<t<r/2. The logarithm assertion of
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921]] gives

    Lambda>2^(-18433)r^(-14/3).

For 0<Lambda<=1, the inequality exp(Lambda)>1+Lambda implies
1-exp(-Lambda)>Lambda/2. Also

    8^r>2^18434 r^5>=2^18434 r^(14/3).              (2)

At r=8192=2^13, (2) follows from 24576>18434+65.
It persists for larger r because 8r^5>(r+1)^5 for r>=2:
(1+1/r)^5<=(3/2)^5<8. Hence

    1-exp(-Lambda)>8^(-r).

If Lambda>1, the same conclusion follows from
1-exp(-Lambda)>1/2>8^(-r). Thus

    Delta=8^r4^t(1-exp(-Lambda))>4^t>4^t-3^t.      (3)

For t>=r/2 no logarithm theorem is needed. Indeed

    exp(-Lambda)<=(243/256)^(r/2)<=243/256,

where r>=2. Thus 1-exp(-Lambda)>=13/256>8^(-r),
using 13*64>256. Equation (3) again follows.
This covers every positive t in the tail.

## The complete finite remainder

For fixed r, put z=(3/4)^t. Then

    Delta/(4^t-3^t)=(8^r-9^r z)/(1-z).             (4)

Its derivative with respect to z is
(8^r-9^r)/(1-z)^2<0. As t increases, z decreases, so (4)
strictly increases. It suffices to check the least positive integer
t for which Delta>0.

The [evidence](evidence/_index.md) recomputes this t for every
1<=r<=8191 by exact multiplication. It maintains
X=8^r4^t, Y=9^r3^t, C=4^t, D=3^t. At each r it checks

    X>Y, 3X<=4Y, X-Y>C-D.

The middle comparison says that t-1 fails the positive-defect
condition. The least t is nondecreasing with r, so the streaming
search begins at the previous t and increases it until X>Y.
All 8191 comparisons pass. The minimum of (4) on this remainder
is 5, attained at (r,t)=(1,1). Monotonicity (4) and the tail
prove the asserted inequality for all r,t, not just the sampled
small representatives.

## Integrality and controls

The step Delta|(4^t-3^t) uses one ordinary integer source value.
Positive rational closure does not supply it. In particular the
[[theory/g0_cycles/L2923_bounded_clock_rational_height/_index|bounded-clock
rational family]] has arbitrarily large period and height despite
satisfying the exact literal equations.

The positive 3x-1 cycles have negative logarithmic defect and do not
meet the tail's positive sector premise. Multiplier five changes both
run formulas and the conductor. Negative 3x+1 cycles are outside the
positive-source conclusion. The evidence reconstructs these controls;
none is excluded by transporting the displayed positive-unit proof.

**Verification record.** Complete author argument with a finite exact
remainder and the stated author-standing L2921 premise. No independent
or Lean verification is asserted. Arbitrary switching of P and E is
not reduced to (1).
