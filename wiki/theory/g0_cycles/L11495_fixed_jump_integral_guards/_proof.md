---
name: theory/g0_cycles/L11495_fixed_jump_integral_guards/_proof
title: "Complete integer guard enumeration at a fixed smooth jump \u2014 argument"
desc: "Author-recorded argument, precise premises, and exact computational reduction."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Complete integer guard enumeration at a fixed smooth jump — argument

***

Use the palette and schedule conventions in
[[research/g0_cycles/native_boundary_occupation/definitions|the native chart definitions]].

Let `U=3^k`, `V=2^h`, `D0=V-U`, `da=c-a`, `db=b-d`. First suppose both
differences are nonzero. Equality at the same pair gives

    R=D0*(x+a)-U*da,
    rho=V*db/R,  y+b=V*db*(x+a)/R.

Integer slope content forces `core6(|R|) | core6(|db|)`. Integrality of
`y` gives `R | V*db*(x+a)`; multiplying by `D0` gives the necessary condition
`R | U*V*da*db`. Also `R=-U*da mod D0`.
Consequently all possibilities have

    R=+-s*2^e*3^f,
    s | core6(|db|),
    0<=e<=h+v2(|da*db|),  0<=f<=k+v3(|da*db|).

There are finitely many. Reconstruct `x` from the displayed congruence,
then compute `rho,y,sigma` exactly and test positivity, integrality, and both
point equalities. The divisor conditions are necessary; this last test
removes any surplus candidates. The common content divides `core6(|db|)`
and is thus at most 135. No source determinant is imposed, so the exclusion
also holds for the narrower primitive-determinant class.

If `a=c`, then `y=(U*b-V*d)/D0` and `D0 | b-d`. If `b=d`, then
`x=(U*c-V*a)/D0` and `D0 | c-a`. Both differences cannot vanish at this
nontrivial jump and a positive point. These cases are checked separately.

The exact nondegenerate counts and largest simultaneous entrances are:

| h | k | Ordered chart pairs | Largest min(x,y) |
| --- | --- | --- | --- |
| 8 | 5 | 248167 | 4904 |
| 19 | 12 | 949 | 10799 |
| 65 | 41 | 0 | none |
| 84 | 53 | 0 | none |
| 485 | 306 | 0 | none |
| 1054 | 665 | 0 | none |

Only the first jump has positive degenerate fixed entrances: 188 and 1198.
For all other listed jumps `|D0|>135`, so neither degeneracy exists.
`jump_guards.py` enumerates the full divisor ranges. The largest case has
15074010 unsigned divisor candidates. `jump_guard_crosscheck.py` independently
enumerates every point in `1<=x,y<=64` at `(8,5)` and agrees on all 184
nondegenerate ordered chart pairs. This bounded cross-check tests the
implementation, not the all-scale reduction by itself.

The largest tested jump passes the coarse height closeness test
`(3^665-2^1054)*304642<270*2^1054`, yet has no integral coincidence.
Closeness alone therefore does not establish guard occurrence. No assertion
about every possible pair of exponents follows from the six cases.


## Verification record

Author-recorded. The accompanying exact evidence checks the stated finite
obligations; the mathematical reduction and any published input have not
received independent review here.
