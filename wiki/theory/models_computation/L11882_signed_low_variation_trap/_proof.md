---
name: theory/models_computation/L11882_signed_low_variation_trap/_proof
desc: "An eternal positive binary native source has no zero signed-filter entrance of boundary mass at most seven."
tags: []
sources: []
created: 2026-10-29T20:02:55Z
updated: 2026-10-29T20:02:55Z
---

# theory/models_computation/L11882_signed_low_variation_trap/_proof

***

Let 8g_(j+1)=9g_j+e_j, e_j in {0,1}, be the native recurrence,
and f_j=g_(j+1)-g_j. Write delta_i=e_(i+1)-e_i,
z_i=c(E)delta_i, h_i=c(E)f_i, r=9/8 and
M=||(x-1)c||_1/2. The exact identity is
8h_(i+1)=9h_i+z_i; the zero-sum coefficients of (x-1)c give
|z_i|<=M.
Suppose a nonzero c has M<8 and h_0=0 on a hypothetical eternal
positive integer binary native path. If h_i=0, integrality and
|z_i|<=M<8 imply z_i=0 and h_(i+1)=0. Hence h_i=0 for every i.

For the same original source,

    g_j/r^j -> a=g_0+sum_(k>=0) e_k/(8r^(k+1)) >0,
    f_j/r^j -> a/8.

Dividing h_j=0 by r^j and taking limits gives c(9/8)=0. But the
total variation2M of the coefficient path, extended by0 at both
ends, bounds every |c_k| by M<8. Clearing denominators in
c(9/8)=0 and reducing modulo8 forces8|c_p, impossible for the
nonzero leading coefficient. Thus no such zero entrance exists.

Consequently one affordable nonzero filter with M<=7 already
excludes that eternal integer source. A complete family and an
overlap chain are unnecessary IF this more special certificate
can be supplied. Its universal supplier is open and still equivalent
to E9 by this implication and the vacuous converse. No
strict-weakness or K claim follows.

The fixed-source first tests use the already retained roots:

- g_0=56, word0110, c=1-2x+x^2, M=4. The states are
  56,63,71,80,90. Both available signed entrances are0. Appending
  binary digit0 or1 gives first defect2 or3; neither preserves
  the original integer guard. This is not repaired by changing
  the source to the positive lift of a longer word.
- g_0=6487/433, word101110110101001,
  c=1+x+x^2-x^4-x^5, M=2. The retained signed entrances are0.
  The two formal binary exits give defects-1 and-2. Both fail
  the guard in Z[1/433] at this same root. This is a rational
  control, not an ordinary positive integer premise. Its odd
  denominator still permits the divisibility check at2.

These first tests confirm the trap's handling of the two root
examples. They do not force a low-variation filter on a general
integer tape. A generic small-height filter may have arbitrarily
large M, so small height alone does not enter this alternative.

## Evidence and controls

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/_index|The research owner states the exact finite scope, complete evidence command and native controls]]. All displayed arguments are author-recorded, with no independent tier claimed.
