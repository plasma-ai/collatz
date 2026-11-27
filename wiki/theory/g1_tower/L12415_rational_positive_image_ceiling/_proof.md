---
name: theory/g1_tower/L12415_rational_positive_image_ceiling/_proof
desc: Positive representatives of one binary congruence and a fixed lattice inclusion give the exact rational-height limit.
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g1_tower/L12415_rational_positive_image_ceiling/_proof

***

First omit the lattice P and let h_t be the nonnegative l1 minimum in V_t. Every nonzero nonnegative pair satisfies

    2^t <= pa+qb <= M(a+b),

so h_t>=2^t/M. If p>=q, choose 0<=b<p with qb congruent to 2^t modulo p, and set a=(2^t-qb)/p. Coprimality gives such b. For 2^t>=q(p-1), a is nonnegative, and

    a+b = 2^t/p+b(1-q/p) <= 2^t/p+p.

If q>p, interchange the coordinates. Thus for all sufficiently large t,

    2^t/M <= h_t <= 2^t/M+M.

Odd saturation commutes with intersection with V_t:

    (P intersect V_t)^odd = P^odd intersect V_t.

Indeed an odd multiple dv in V_t implies v in V_t, since d is invertible modulo 2^t; the reverse containment uses the same odd multiple that places v in P. The full-rank assumption gives an integer D>0 with D Z^2 contained in P. Writing D=2^s d with d odd proves that some 2^s Z^2 is contained in P^odd.

For t>=s, the complete lattice Gamma_t consequently contains 2^s V_(t-s). Its nonnegative minimum exists and satisfies

    2^t/M <= H_t <= 2^s h_(t-s) <= 2^t/M+2^s M

once t-s is sufficiently large. Division by 2^t and continuity of the logarithm prove the limit.

For an original image pair (A,B) and C=p/q, the nonzero integer pA+qB has the same binary valuation as AC+B. Odd content is removed by odd saturation; binary content cancels between contact order and image height. Thus the ceiling is the fully normalized rational consumer, not a failure of a subset of images. A finite odd clearing gives an original lift for every saturated image. No coefficient norm is inferred from this image statement.

The fixed-lattice quantifier is essential. The theorem neither supplies a uniform constant as P varies nor constrains irrational two-adic sources. A theorem deriving unbounded selected surplus from hypothetical actual H1 would contradict its rational consumer; the existence of that consumer does not prohibit such a contradiction proof. Author proof only; the actual-H1 estimate is open.
