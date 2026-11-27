---
name: theory/g2_divergence/L4150_signed_return_certificates/_proof
title: "Proof of signed return certificates at the original seed"
desc: "Constant weighted deposit columns give an exact original-seed divisibility, with full scalar content and explicit nonvanishing conditions."
tags: []
sources: []
created: 2026-10-26T07:04:33Z
updated: 2026-10-26T07:04:33Z
---

# Proof of signed return certificates at the original seed

***

Use the conventions of [[theory/g2_divergence/L4150_signed_return_certificates/_index|the exact statement]].

## Ordered deposits

An odd shortcut step sends z to 3z/2 and an even step sends z to
(z+1)/2. Thus a word w has `2^L z'=3^O z+E(w)`, with

```text
E(uv)=3^(O_v) E(u)+2^(L_u) E(v).
```

A length-m letter window has deposit
`sum_(r<m) e_r P^(m-1-r)Q^r`. Weighted column constancy makes
the sum of its K deposits equal to `kappa R_m`, where
`R_m=(P^m-Q^m)/(P-Q)`. Sum the actual window identities modulo Q^m,
multiply by P-Q, and cancel the odd P^m. The resulting congruence
is exactly `N=0 (mod Q^m)`. No disjointness assumption is used.
When kappa=0 the weighted deposit sum is zero, so the odd factor
P-Q is unnecessary.

For varying but aligned profiles (P_r,Q_r), the identity
`prod P_r-prod Q_r=sum_r (P_r-Q_r) prod_(s>r)P_s prod_(s<r)Q_s`
similarly gives `prod Q_r | sum_i gamma_i z_i+mu` if each
weighted column deposit is `mu(P_r-Q_r)` for an integer mu. This is a conditional
extension, not an assertion that arbitrary H2 rows align.

## Complete pullback and integrality

Multiply the starting expression by 2^t_* and substitute every
actual prefix identity. This gives exactly A and B in the statement;
no earlier time is discarded. Divide the entire pair by g.
Odd factors cost no precision, while its 2-part costs v_2(g).
If that exceeds the guaranteed exponent, ordinary integrality
still supplies precision zero.

For a nonzero evaluation at the one positive integer z_0,
`2^M<=|a z_0+b|<=z_0(|a|+|b|)`. This proves the height conclusion
and is the same integer mechanism as
[[theory/g2_divergence/L1014_seed_certificate_characterization/_index|L1014's nonzero certificate consumer]].
It does not apply to an arbitrary two-adic seed or to varying positive
finite realizers. Finally, a nonconstant primitive pair with integer
root has a dividing b; coprimality forces |a|=1.

## Growth bounds and an exact zero trap

For positive deposits, P>Q, and C=e_max/(P-Q), direct summation gives
`(P/Q)^s z<=z_s<=(P/Q)^s(z+C)-C`. This bounds the complete height
of a specified signed configuration; it does not force occurrences.
Nonnegative weights and kappa give nonvanishing when at least one
contribution is positive. Signed weights require the primitive root
test, a direct evaluation, or an independently justified dominance
estimate.

The swap identity is

```text
E(uabv)-E(ubav)=3^(O_v)2^(L_u)(E(ab)-E(ba)).
```

Therefore the three letters a=yyx, b=yxy, c=xyy obey
`P_y e_a-(P_y+Q_y)e_b+Q_y e_c=0`. For depth-two y and
depth-three x their deposits are (2348,2060,1736), with weights
(9,-17,8). But in the actual ordered segment yyxyy these words
start at z,F_y(z),F_y^2(z), and

```text
P_y z-(P_y+Q_y)F_y(z)+Q_y F_y^2(z)=0
```

identically. Substitution of `F_y(z)=(P_y z+e_y)/Q_y` proves it.
Distinct realized types and a nontrivial deposit relation alone do not
supply a nonzero polynomial, let alone a nonzero value at the seed.

## Controls

For odd branch (q x+c)/2, use z=(q-2)x+c: an odd step is qz/2
and an even step is (z+c)/2. All composition and pullback algebra
survives. The 3x-1 deposits have opposite sign and its cycles give
zero evaluations. For 5x+1 retain z=3x+1 and its lattice z=1 mod 3.
Its three calibration deposits are (17012,14612,7112) and weights
(25,-33,8). The finite evidence replays nonperiodic histories and
exact cycles on these maps. The algebra distinguishes none of them;
a base-three actual-orbit supply theorem remains additional input.
