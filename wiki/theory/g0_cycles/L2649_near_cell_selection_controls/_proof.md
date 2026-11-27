---
name: theory/g0_cycles/L2649_near_cell_selection_controls/_proof
desc: "Exact source-target witnesses and the finite reduction proving least original rank at forcing 14303."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2649_near_cell_selection_controls/_proof

***

The three source words are

```text
e1=(3,1,1,2,2,3,1,1,1,2,2,1,1,2,1,2,1), b=14303;
e2=(3,1,3,1,1,1,2,1,3,2,1,1,1,2,2,1,1), b=14303;
e3=(2,2,1,2,1,2,2,2,3,1,1,1,2,1,1,2,1), b=71515.
```

The first two targets have word

```text
v=(1,1,2,1,2,1,2,2,1,3,1,1,2,2,1,1,3)
```

and states

```text
(1253497,1887397,2838247,2132261,3205543,2407733,3618751,
 2717639,2041805,3069859,1152985,1736629,2612095,1962647,
 1475561,2220493,3337891).
```

Their maxima decrease from 4461475 and 4807555 to 3618751.
The third target is (1,1,2,1,2,2,1,2,1,2,2,1,2,1,2,1,3), and
its maximum decreases from 22341179 to 15651119. All periods are 17,
since a period divisor must divide both 17 and 27.

For the first pair the explicit amplitudes are

```text
c=(993448,-1733750,-1785314,1390693,483500,-2932478,
   6731200,3398200,-3042212,-165392,3100838,-1647254,
   -1780592,2032570,791564,-1025119,154984)/4964886.
```

The evidence reconstructs the unique exact quotient Gamma for each pair by
rational linear algebra, verifies Gamma*rho_e=rho_v in the full algebra,
and puts c_s=2^S_s*[Y^s]Gamma. It checks sum(c)=1, all mass and trace
rows, all literal target rows, and gcd(odd denominator,D)=1. This is the
certificate of [[theory/g0_cycles/L2646_full_dyadic_signed_transport/_index|L2646]],
not a separate-mode calculation. The strict inequalities are also checked in
the [[theory/g0_cycles/L2648_complete_maximum_cone/_index|exact maximum cone of L2648]].
Only these nonsingular source multiplications are inverted; no arbitrary
word is assumed invertible in a reducible algebra.

For every target rotation, the equation v_i=e_i+r_i-r_(i+1)
fixes the height differences. Subtract their minimum; this is the only
normalization that could fit nonnegative height caps, since some source
maximum has cap zero. The checker rejects all 17 alignments for each pair.

To prove leastness at b=14303, first check that b is prime. A periodic
orbit either has all states divisible by b or none, by reducing each row
modulo b. In the divisible case scaling by b gives an ordinary cycle.
For each k<=17 put a_k=ceil(k log_2 3). Exact integer arithmetic gives

```text
(3*200+1)^k < 2^a_k*200^k.
```

If an ordinary cycle of length k had minimum at least 200, its product
identity would contradict this inequality and A>=a_k. Every odd start
below 200 is checked to reach one. Thus this case yields only the fixed
state b.

All 7152 odd starts at most b are checked for a return in at most 17
odd steps; only b returns, as a fixed state. Every remaining nonfixed
cycle of these lengths therefore has minimum greater than b and all
states nonzero modulo b. The product and congruence conditions are

```text
3^K < 2^A < 4^K,    2^A = 3^K modulo 14303.
```

Over K<=17 these leave only (17,27), by exact modular powers. The complete
5,311,735-word composition census computes every rotated carry and the
least maximum among the words with 355|rho_e(3). It gives the displayed
v and maximum 3618751. All larger primitive periods have greater original
rank regardless of maximum. This completes the finite reduction.

The same census at b=355, E=14303, gives the minimum word
(1,1,1,2,3,1,2,1,2,1,2,1,1,2,3,1,2), with extrema 30449 and
117203 and q=10. The exact count inequality, 30449/355>3 and
117203<4*30449 are checked. This refutes the forcing-independent small-q
shape assertion under these restrictions. The normalized values are rational;
ordinary integer-gap arguments do not apply to them.
