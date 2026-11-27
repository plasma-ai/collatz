---
name: theory/g0_cycles/L2637_bounded_height_descent/_proof
desc: "Bounded exponent-height profiles give an exact full-modulus integer test and strict maximum descent; canonical rational smoothing terminates at a balanced word. Proof and scope."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2637_bounded_height_descent/_proof

***

All indices are cyclic. The source formula is x_i=b*rho_(e rotated i)/D,
so b/D>0. Every maximum phase has R_i=0. Hence any allowed nonzero r
has both a zero and a positive entry. Prefix sums telescope to give

```text
rho_v(m) = 2^r_0 sum_i w_i 2^(-r_i).
```

The identity is in rational numbers with dyadic denominators; v has
positive integer letters and total A. Since E is odd, the powers of two
are units modulo E. The usual exact anchor condition D|b*rho_v is
equivalent to the stated congruence modulo the entire E, including each
prime power. It does not use separate mode solutions.

At an arbitrary phase i, let w_(i,j)>0 be its original carry weight
attached to phase j. The target value is

```text
y_i = (b/D) sum_j w_(i,j) 2^(r_i-r_j)
    < 2^r_i (b/D) sum_j w_(i,j) = 2^r_i x_i <= M.
```

At least one r_j is positive, making the inequality strict at every
phase. The rational target is positive. If its anchor is integral,
rotation transport propagates divisibility by D, since two and m are
coprime to D. Its integer values are odd: b and each carry are odd, and
D is odd. Thus every row m*y_i+b=2^v_i*y_(i+1) is literal, with exact
valuation v_i. Its primitive period divides K, and its maximum decreases.
This lowers rank (primitive odd period, maximum odd state). For a
nontrivial ordinary source A<2K excludes a fixed target 1, which would
have all letters two. The maximum on the full shortcut cycle is a
monotone function of the maximum odd state, so that convention gives
the same rank comparison.

For canonical admissibility, suppose R_(i+1)>=R_i+e_i. Then

```text
2^R_(i+1) x_(i+1) >= 2^R_i (m*x_i+b)
                   > 2^(R_i+1) x_i > M,
```

contrary to the defining cap. R is nonzero exactly when M>=2 min x;
for odd integer states equality is impossible, so this is M>2 min x.
The same argument holds for rational fixed words with odd numerator and
denominator; their ratio cannot equal two either. If m=3,b>0 and
every x_i>b, put z_i=2^R_i x_i, so M/2<z_i<=M. Then

```text
2^v_i z_(i+1) = (3+b/x_i) z_i,
3M/2 < (3+b/x_i) z_i < 4M.
```

Together with M/2<z_(i+1)<=M and v_i>=1 this gives v_i in {1,2}.

For the rational unit-forcing iteration, start with any positive word
with 3^K<2^A<4^K, not necessarily primitive. Its positive cycle is
given by the carry formula, and 3x_i+1>2x_i. Whenever the spread
exceeds two, apply the canonical profile. The maximum carry numerator
strictly decreases; there are only finitely many positive compositions
of the fixed totals. Therefore iteration stops at spread at most two.
Reduce the terminal word to its primitive counts (t,a). The
[[theory/g0_cycles/L2636_narrow_cycle_exclusion/_index|narrow-word coding
and carry coprimality]] give gcd(t,a)=1 and reduced denominator 2^a-3^t.
The repetition multiplicity must be gcd(K,A), proving the stated counts.

There is no divisibility-monotonicity assertion for the denominators.
For example, the canonical operation sends (1,1,1,3,1,3) to
(2,2,1,2,2,1), with reduced denominators 59 and 5. Both have counts
(6,10). A smaller rational maximum can introduce a new denominator prime.

For a hypothetical ordinary source, L2636 supplies a nonzero canonical
profile. Its modular value need not be known to vanish. The missing
existence statement is a second zero, besides r=0, in the feasible
height box. The unchanged source only supplies the first zero. Full
integer control cycles in the research account show why this implication
cannot be generalized freely to other multipliers or forcings.
