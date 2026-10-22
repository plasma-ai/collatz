---
name: research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/lacunary_carry_attempt
title: Why truncating a lacunary carry moves the source
desc: |
  A direct attempt on the run-dominated free face. Absorbing any prefix
  of the ordered carry terms gives exactly the actual intermediate
  bank. The remaining relative error is bounded uniformly in the
  window length by the new source bank and depth. Small relative
  tails give neither an exact few-term equation nor an original-seed
  demand; signed cancellation and family estimates remain open.
tags: []
sources: []
created: 2026-10-21T05:24:12Z
updated: 2026-10-21T05:24:12Z
---

# Why truncating a lacunary carry moves the source

***

The growing-dimension equation in the
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/merged_return_map|threading
proof map]] retains the order of its carry terms. On a gap-one tail with
depths tending to infinity, their successive real ratios tend to zero.
The attempted closing step is to use that lacunarity to replace a long
merged equation by a fixed number of terms with a controlled error,
while retaining the original positive source. Such a step, with a
uniform arithmetic exclusion at the margins supplied by L914, could
address the run-dominated part of G_H. It would still owe general-window
coverage and a TENDING-specific composition.

The construction below settles this particular truncation attempt.
Its identities are elementary and author-recorded, due to Plasma AI.
They use the actual hop identity of
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]], also proved
in L577(D). No Diophantine estimate, L578, L580 or new external premise
is consumed. This is not an exclusion of all methods using ordered
carries.

## Constructing the proposed approximation

Let `r_0,...,r_h` be consecutive canonical anchors on a positive
integer orbit, joined by gap-one hops. Write their depths and odd
positive banks as `d_i,m_i`, and put

    A_i=sum_(1<=j<=i)(d_j+1),  D_i=sum_(0<=j<i)d_j,
    U_i=2^A_i 3^(D_h-D_(i+1))       (0<=i<h).

The merged identity is

    2^A_h m_h=3^D_h m_0+sum_(i<h)U_i.                    (1)

For each cut `0<=l<=h`, the proposed leading part is exactly

    3^D_h m_0+sum_(i<l)U_i
       =2^A_l 3^(D_h-D_l) m_l.                          (2)

Indeed the hop identities through anchor `l` give
`2^A_l m_l=3^D_l m_0+sum_(i<l)2^A_i 3^(D_l-D_(i+1))`.
Multiply by `3^(D_h-D_l)`. Thus absorbing the first `l` carries
produces the actual intermediate bank, including its entire non-unit
part. It does not produce a coefficient of uniformly bounded height.

For `l<h`, divide (1) by (2) and write the exact relative error as

    2^(A_h-A_l) m_h / (3^(D_h-D_l) m_l)=1+theta_(l,h),
    theta_(l,h)=sum_(l<=i<h)U_i /
                       (2^A_l 3^(D_h-D_l) m_l).          (3)

If `d_i>=D>=2` on this segment and `rho_D=2(2/3)^D<1`, then

    1/(3^d_l m_l) <= theta_(l,h)
       < 1/((1-rho_D)3^d_l m_l) <= 1.                  (4)

For a one-term tail the first inequality is an equality. To prove the
upper bound, the first summand in (3) is `1/(3^d_l m_l)`, and

    U_(i+1)/U_i=2(2/3)^d_(i+1) <= rho_D.

Bound the finite geometric sum by its infinite sum. The last bound
in (4) follows from `3^D-2^(D+1)>=1` for `D>=2`.

The logarithmic form therefore obeys an explicit two-sided estimate.
With natural logarithm `Lambda_(l,h)=ln(1+theta_(l,h))` and
`alpha=log2(3)`, use `theta/2<=ln(1+theta)<=theta` on `[0,1]` to get

    alpha d_l+log2 m_l+log2(1-rho_D)
      < -log2 Lambda_(l,h)
      <= alpha d_l+log2 m_l+1.                           (5)

In particular the available smallness is bounded above by
`alpha log2(x_(r_l)+1)+1`, uniformly in the distant endpoint `h`.
Making the window longer does not add smallness at a fixed cut. Moving
the cut can make the error smaller, but the source in (5) has then
changed to `m_l`.

## Why the attempted reduction does not close the link

An absolute integer remainder cannot be discarded. Before rescaling,
every proper truncation of (1) leaves a positive integer remainder at
least `U_(h-1)=2^A_(h-1)`. After the rescaling that gives the actual
window from `r_l` to `r_h`, that remainder is at least
`2^(A_(h-1)-A_l)>=1`. A small relative error in (4) is not a small
integer error.

Nor does (2) bound the arithmetic coefficient used by a few-term
theorem: it is exactly `m_l`. On a hypothetical polynomial gap-one
realizer, the
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/merged_return_map|bank
telescope and span formula]] give, for `d_l=c l^beta(1+o(1))`,

    log2 m_l=(alpha-1)c l^(beta+1)/(beta+1)+o(l^(beta+1)).

Thus (5)'s precision and the logarithmic height of its actual bank
are of the same order. It supplies no new bound on that bank, no
cheap original-source certificate, and no growing collection of
fixed-dimensional margin solutions. Using (2) to rename the bank
would erase exactly the contribution the approximation has to pay.

This is the explicit failure point of the proposed use of lacunarity.
It is not a theorem that every linear-form estimate must fail: a new
theorem about the jointly realized banks could add information not
present in (2)-(5). Likewise, signed cancellation between distinct
histories is not a positive prefix truncation and is outside this
calculation. The
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/growing_shift_attempt|moment
and determinant attempts]] test two such possible replacements, but
neither supplies the required primitive height estimate on irregular
histories.

## Controls, contribution interface and disposition

Leg 12 of the
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/evidence/_index|route
evidence]] constructs positive integer realizers of four finite
gap-one depth lists, with the last bank forced odd. It checks the
literal shortcut steps, every prefix endpoint and every cut in (2),
the ordered carry ratios, both bounds in (4), and nonzero integer
remainders. The lists include linear and irregular growing depths, a
near-critical staircase, and the actual `(4,2,6)` passage from 111.
No infinite positive realization is asserted by these finite lifts.

No part of (1)-(5) consumes TENDING. The four mandatory schedules
therefore retain their earlier dispositions: backward separation
fails H1; forward separation need not lie on the gap-one face; escape
has the large banks displayed above; and finite near-critical
staircases remain admissible. The identities also apply on any
eligible finite segment of an H2 orbit. They supply no local toll on
the saturated coset and no additional freedom beyond autonomous hops.

The closing implication would need an arithmetic inequality that
controls the same fixed original seed across the successive cuts,
or a theorem using all the ordered carries at growing length. None
is obtained here. In particular there is no Psi with both the
every-positive-realizer bound and unboundedness on the residual cell,
so no binding time before `n*(K)` is claimed. There is also no payment
to compose with L578 and L579(vi).

The truncation supplier is rejected at (2), not continued by increasing
its number of retained terms. Reopening requires an additional
bank-height or signed-cancellation theorem with the full coefficient
costs included. The commissioned demand link remains open, and this
calculation supplies no such theorem.
