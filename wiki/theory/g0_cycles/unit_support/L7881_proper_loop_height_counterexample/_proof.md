---
name: theory/g0_cycles/unit_support/L7881_proper_loop_height_counterexample/_proof
desc: |
  Exact argument, literal controls and limits of the conclusion.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7881_proper_loop_height_counterexample/_proof

***

## Literal witness

Direct integer arithmetic verifies the following five equations.

| $N_i$ | $g_i$ | $a_i$ | $N_{i+1}$ | Unit quotient row |
| ---: | ---: | ---: | ---: | --- |
| 1001 | 7 | 1 | 1505 | $143\to215$ |
| 1505 | 7 | 1 | 2261 | $215\to323$ |
| 2261 | 7 | 1 | 3395 | $323\to485$ |
| 3395 | 485 | 1 | 5335 | $7\to11$ |
| 5335 | 11 | 4 | 1001 | $485\to91$ |

Each displayed $g_i$ is the gcd of its two raw endpoints. The five
states are distinct positive odd integers and have total gcd one.
Their odd prime support is $\{5,7,11,13,17,19,43,97\}$.
The quotient rows are actual positive unit equations, but their inputs
are not one periodic ordinary orbit.

Every edge is proper, so there is no unchanged edge between consecutive
proper edges. Every unchanged-run exponent sum is zero and every target
height exceeds $2$. These are precisely the run-height inequalities
appearing as necessary conditions in
[[theory/g0_cycles/unit_support/L7867_accepted_loop_descent/_index|L7867's integral-defect criterion]].
No sufficiency claim is attributed to that criterion.

## Unique unit normalization

For any fixed word of length $r$ and exponent total $A$, write its affine
return as $(3^r x+C)/2^A$. The equation for a fixed point is
$(2^A-3^r)x=C$. For this word, $r=5,A=8,C=211$, and the nonzero
conductor is $256-243=13$. Successive unit equations therefore give

\[
 (x_0,x_1,x_2,x_3,x_4)=(211,323,491,743,1121)/13.
\]

Every state is positive and strictly below the corresponding raw state,
but none is integral. The defects are

\[
 (12802,19242,28902,43392,68234)/13,
\]

so the even-integral defect obligation fails. This proves that satisfying
every run-height inequality does not suffice for integral normalization.

The complete 24 cyclic orderings of these five row identities all have
the same cyclic exponent word, since four exponents are one and one is
four. Every normalization is therefore nonintegral. Twenty-three orders
pass every height guard, as checked in the shared evidence.

## Changing the balanced row family can change the denominator

The following ten literal unit rows have equal input and output products:

    (u,a,v) = (7,1,11),(143,1,215),(215,1,323),(323,1,485),
    (7,1,11),(215,1,323),(121,2,91),(485,4,91),
    (323,1,485),(1261,3,473).

For any ordering of balanced unit rows, begin with $R_0=1$ and set
$R_{i+1}=R_i v_i/u_i$. Balance closes this rational loop. Clear its
denominators and divide by its total gcd to obtain primitive positive
odd raw states $N_i$. Since $\gcd(u_i,v_i)=1$, the adjacent gcd
$g_i$ satisfies $N_i=g_i u_i$ and $N_{i+1}=g_i v_i$. Consequently
$3N_i+g_i=2^{a_i}N_{i+1}$, with no new support primes introduced.
This construction does not itself promise distinct raw vertices.

For the displayed order the vertices are distinct and equal to

    1506505,2367365,3559325,5347265,8029175,
    12617275,18955255,14255605,2674763,4016285.

Their successive gcds are

    215215,16555,16555,16555,1147025,
    58685,156655,29393,8281,3185.

Every edge is proper; the exact odd support is again
$\{5,7,11,13,17,19,43,97\}$. Now the conductor is
$2^{16}-3^{10}=13\cdot499$, and the normalization is

    (6029,9293,14189,21533,32549,49073,73859,55519,10441,15911)/499.

The factor 13 cancels, but 499 remains. Numerator support also grows,
for example to the prime 6029. This is a concrete repair of the old
denominator obstruction which still fails to give an ordinary descendant.
It does not exclude an unknown selector using a nontrivial positive
periodic source. The negative-unit and multiplier-five controls retain
their actual integral normalizations in the shared evidence.
