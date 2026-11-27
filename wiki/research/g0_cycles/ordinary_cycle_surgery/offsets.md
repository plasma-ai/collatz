---
name: research/g0_cycles/ordinary_cycle_surgery/offsets
desc: "Actual-source signed offsets permit count changes and phase crossings but still require cyclic integer selection and a nontrivial target."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:08:36Z
---

# research/g0_cycles/ordinary_cycle_surgery/offsets

***

Let an actual ordinary source satisfy 2^e_i x_(i+1)=3x_i+1.
Write a proposed target as y_i=x_i-2h_i. Subtraction gives the exact
local equation

    2^(f_i+1)h_(i+1)
      =(2^f_i-2^e_i)x_(i+1)+6h_i.                 (1)

If integer h closes, all y_i are positive odd integers, f_i>=1,
and (1) holds, the target is an ordinary closed orbit with exact
valuations f_i. At a source minimum, 1<=h_0<=(m-3)/2 yields
3<=y_0<m. Requiring every y_i>1 excludes the trivial basin even
when total divisions change. Repeated source traversals permit a
common phase count for targets of different periods, but no bound
on the necessary repetition is known.

The actual value x_(i+1) in (1) is exactly what formal constant-slope
conjugacy removes. This construction therefore escapes formal
equal-count rigidity. Both signs of h are necessary to allow the
phase crossings forced by the product identity in
[[research/g0_cycles/ordinary_cycle_surgery/dual_returns|the dual-return analysis]].

The valuation rule gives a more precise crossing description. For a
nonzero integer offset h put r=1+v2(abs(h)), and let e be the source
letter. The positive target numerator is 2^e*x_next-6h.

- If e<r, then f=e, h_next=3h/2^e, and r_next=r-e.
- If e>r, write h=2^(r-1)q with q odd. Then f=r and
  h_next=(3q-(2^(e-r)-1)x_next)/2.
- If e=r, write h=2^(e-1)q. Positivity gives x_next-3q>0;
  set d=v2(x_next-3q)>=1. Then f=e+d and
  h_next=((2^d-1)x_next+3q)/2^(d+1).

These follow by factoring the smaller power of two, or by factoring
their common power in the last case. A positive-to-negative offset
crossing therefore requires f<e; a negative-to-positive crossing
requires f>e. Equal letters preserve sign. Distinct synchronized
closed cycles cannot have a zero offset, since an equal state fixes
the entire future. For changed counts the exact product relation is
A_target-A_source=sum_i log_2((3+1/y_i)/(3+1/x_i)); an everywhere
smaller positive target must have more divisions. The sign reverses
for negative forcing. This distinction is preserved in the native tests.

The native controls test the enlargement exactly. Two laps of the
3x-1 minimum17 cycle and seven laps of its minimum5 cycle have fourteen
odd phases, totals22 and21, and offsets

    (6,9,16,24,18,27,43,5,10,15,25,17,28,42).

The forcing cancels in (1), so the same equation holds for this sign.
The 5x+1 comparison (17,43,27) to (13,33,83) has offsets
(2,5,-28), and the coefficient6 becomes10. Disallowing negative
offsets would incorrectly discard this valid same-count comparison.
Two laps of the latter cycle can also map to three laps of the
5x+1 base (1,3), with totals14 and15. Thus freeing the counts
without an explicit base guard permits a trivial-basin leak.

All nineteen rational affine witnesses satisfy their pointwise
equations, but none has integer offsets at every phase. V7 even has
integer h_0=97 at its translated start. That is insufficient for an
ordinary all-phase witness. The retained exact replay checks the
whole offset vector, not just its first coordinate.

The conditional argument is complete: a selected cyclic integer h
and legal f with all y_i>1 and h_0>0 contradict a least-minimum
ordinary countercycle. **[GAP 11e-P]** The source does not yet supply
that nonidentity vector. For a proposed full f, solving the linear
equations merely recovers rho_f/(2^sum(f)-3^length(f)); its full
determinant must still divide. The zero-offset source is always a
closed solution and proves no strictness. The
[[research/g0_cycles/ordinary_cycle_surgery/profiles|signed-height family]] gives a more structured same-count
subproblem, while [[research/g0_cycles/ordinary_cycle_surgery/sparse_edits|sparse surgery]] identifies exact
limits of the first changed-count repairs.
