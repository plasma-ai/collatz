---
name: theory/g0_cycles/L10594_polynomial_source_reach/_proof
desc: "Polynomial degree controls denominator powers; affine reach and fixed source clocks are strictly smaller certificate classes."
created: 2026-10-28T21:01:12Z
updated: 2026-10-28T21:01:12Z
---

# theory/g0_cycles/L10594_polynomial_source_reach/_proof

***

Write e for the positive exponent word, s_i=sum_(j<i)e_j,
A=sum e_i, D=2^A-3^K and

    C(e)=sum_i 3^(K-1-i)2^s_i.

Composing the literal rows gives x_0=C(e)/D. Both C and D are odd,
and D is coprime to three. At any prime p not dividing six a negative
p-adic valuation is preserved by x -> (3x+1)/2^e. Thus the reduced
denominator q, which is coprime to six, is common to all phases.
Positive p-adic valuations need not be common: the word (1,1,3) has
phases (19,31,49)/5 and 7-adic valuations (0,0,2).

Every product of at most d source phases lies in q^(-d)R, proving
one inclusion for bounded degree. Write x_0=n/q in lowest terms and
choose integers a,b with an+bq=1. Then a*x_0+b=1/q, so multiplying
(a*x_0+b)^d by an arbitrary element of R proves the reverse inclusion.
This also covers d=0. Taking the union over d gives the asserted ring.
Since q' is coprime to six, membership of a reduced target phase in
that ring is exactly containment of its denominator primes in q.

The following literal counterexamples delimit this result.

* For source word (1,1,3), the eight-phase target with word
  (1,1,1,1,2,5,1,4) has values (7,23,47,83,137,109,11,29)/25.
  Its root is 7(4x_0-15)^2=7/25. Every affine R expression in the
  source phases has 5-adic denominator exponent at most one, so it
  cannot give that root. Every target row and the seam hold literally.
* A rank-compatible version uses source word
  (1,1,1,1,1,2,1,1,2,1,2,3,2,1,1,1,5), root187/5 and maximum2773/5.
  The same target root is 7(3x_0-112)^2, with smaller primitive period.
  The three-phase target (19,31,49)/5 is affine-reachable but cannot
  have a seventeen-phase fixed-clock presentation: three does not
  divide seventeen.
* The source word (1,2,1,2,2) has counts (5,8) and conductor13.
  The word (4) has root1/13, but a fivefold presentation has total
  exponent20 rather than8. Polynomial or affine membership does not
  discharge a source clock's count restriction.

These examples are checked by certificate_scope.py in the linked evidence.
They refute an equality of certificate classes, not the positive cycle
statement. A source-dependent rule may have a guarantee only on ordinary
sources even when its formulas can be evaluated on rational data.
