---
name: theory/g2_divergence/L4385_bounded_gap_pd_preconditioning/_proof
title: "Argument: Bounded-gap pd banks and exact support preconditioning"
desc: "H2 supplies arbitrarily large original-pd banks with an orbit-dependent bounded gap; small source circuits precondition their exact periods, while mask equations repair a real pd index defect."
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-31T21:28:12Z
---

# Argument: Bounded-gap pd banks and exact support preconditioning

***

## Extract bounded ordinary gaps

The score and depth portions of
[[theory/g2_divergence/L4367_clean_pd_bank_extraction/_index|L4367]]
do not require finite deposits. If pd depths are unbounded, H2 supplies
arbitrarily long consecutive pd blocks arbitrarily far out. Use G=1
on those blocks. If pd depths are bounded by D, consecutive pd times
t<u obey 2(u-t)<=5+3(d_u-d_t)<=5+3D. Thus every such gap is at
most floor((5+3D)/2). There are cofinally many pd times, so either
case gives the desired banks. G is allowed to depend on the entire
assumed orbit; it is not bounded here in terms of V alone.

## Local cost with a bounded gap

For three consecutive selected times, write their gaps as g_0,g_1<=G
and their modified count increments as a_0,a_1, with 0<=a_i<=g_i.
After removing a common source factor their three integer sources are

```text
2^(g_0+g_1), 3^a_0 2^g_1, 3^(a_0+a_1).
```

Both adjacent differences are nonzero by unique factorization. The
primitive relation formed from them as in
[[theory/g2_divergence/L4384_ternary_source_circuit_basis/_index|L4384]]
has l1 norm at most twice the sum of their absolute values, bounded
by C_G. The successive local circuits are independent by leading
coordinates and hence span the full real source-and-sum kernel.

For auxiliary alignment include all interior times from the first
selected start to the last. Require the common refinement to be available
there and at every shifted time used in the rows. Under divergence every
fixed refinement is available on a sufficiently late such finite bank.
The exact spatial recurrence of L4384 has
multiplier at most 3/2 and additive term at most 3^(D_s+1)/2.
Iterating for at most 2G steps bounds the error from the homogeneous
source by
3^(D_s+1)((3/2)^(2G)-1). The local relation cancels the homogeneous
part; multiplying that error bound by its l1 norm proves the row bound.
Auxiliary interior points have not replaced the final pd columns.

The modified-clock bounds used here come from
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358]],
whose refutation as stated leaves them standing.
Under divergence its sublinear spread estimate applies; it does not
bound a chosen sourceful representative merely from the row entries.

## Pd deletion has a genuine integer index

Recompute x_0=8^150-5 to its eventual 1,2 cycle. Its 67 original global
pd starts in [150,249] have depths one or two and gaps one or two.
The source difference numerators 3^Delta_k-2^gap lie in {-1,1,5}.
The exact index formula of L4384 gives 5^8=390625 on the pd-only
adjacent circuits; the full consecutive interval has index one.
An independent saturated-kernel determinant calculation in the entry
point checks this finite index.

Let C be the full consecutive integer basis furnished by L4384. The
map lambda -> lambda C is an integer isomorphism onto the complete
source-and-sum kernel. Impose the ordinary integer equations
(lambda C)_j=0 at every non-pd position. Their saturated integer
kernel maps isomorphically onto precisely the desired pd-supported
kernel. These mask equations have entries at most five; they neither
assume local pd saturation nor use an odd saturation shortcut. On the
specified example the repaired basis has index one, maximum l1 norm
28 and covering bound 432.

A full-rank nonsaturated sublattice may also be used for rounding once
an exact integer affine lift is known. Its index is a membership issue,
not automatically a lower bound for every rounding cost. Neither repair
proves an affordable representative after all innovation and next-parity
constraints are imposed. That selected coset is the remaining gap.
