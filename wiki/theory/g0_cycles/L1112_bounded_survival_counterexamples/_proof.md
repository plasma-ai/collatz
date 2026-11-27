---
name: theory/g0_cycles/L1112_bounded_survival_counterexamples/_proof
desc: "Product-of-marginals and prefactor-two survival bounds fail on actual bounded integer paths."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T00:00:00Z
---

# theory/g0_cycles/L1112_bounded_survival_counterexamples/_proof

***

The definitions of \(S,C_m,B,R,J\) are those of
[[theory/g0_cycles/L1111_displacement_transport/_index|L1111's actual
integer transport]]. Its injectivity gives
\(|S_u\cap T^v(S_v)|=C_{u+v}\), while the two marginal sizes are
\(C_u,C_v\). Thus the first proposed estimate is exactly a
product-of-marginals upper bound on these two sets.

The complete \((46,29)\) window gives

\[
C_m=(28037,14079,7060,3504,1753,878,444,224,113,
61,32,16,8,4,1,0,0,0).
\]

The literal products at depths 1 and 5 are those in the statement;
there are 58 violating positive-depth pairs with \(u+v\le17\).
These integers are obtained by exhaustive iteration of every
\(1\le a<5174657\); the checker keeps a path only if all 47 states
are in that interval and the 46 steps have weight 29.

The complete \((35,20)\) window has

\[
C_m=(192,84,38,20,13,9,6,5,4,3,2,1,0).
\]

Its depth-11 survivor has the following full 35-step orbit:

```text
2290,1145,1718,859,1289,1934,967,1451,2177,3266,1633,2450,
1225,1838,919,1379,2069,3104,1552,776,388,194,97,146,73,
110,55,83,125,188,94,47,71,107,161,242.
```

The endpoint difference is \(-2048\), its two-adic valuation is 11,
and the weight and bound follow by literal replay. Since
\(2\,2^{-11}192=3/16<1\), the proposed bound fails. The component
containing this point consists of its first 12 listed states. The finite
component counts by lengths \(1,2,3,4,5,6,12\) are respectively
\(62,28,11,3,1,2,1\). They give the whole profile through L1111.

At \((16,10)\) the complete window has 30 starts. Filtering by the
last parity leaves 23 starts and gives the stated counts \((8,6,9)\).
A residue-advancing permutation would biject the three residue classes,
which these unequal counts prohibit. Preserving the full first \(N-1\)
parities is even stronger: they fix the starting value modulo
\(2^{N-1}\), and \(B=573<2^{15}\), so each such tail contains at
most one point in the window.

The evidence enumerates the stated finite domains and checks these
equalities, rather than reading cached profiles. The same transport and
component formulas retain the 3x-1 cycles through 5 and 17 and the 5x+1
cycles through 13 and 17. No control cycle is excluded.
