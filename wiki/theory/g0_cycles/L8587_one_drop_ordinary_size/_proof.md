---
name: theory/g0_cycles/L8587_one_drop_ordinary_size/_proof
desc: "Uniform ordinary size or a finite local constant exception for original forms."
tags: []
sources: []
created: "2026-10-28T04:30:00Z"
updated: 2026-10-28T04:37:06Z
---

# theory/g0_cycles/L8587_one_drop_ordinary_size/_proof

***

Use [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/conventions|the original family, actual normalizers and fixed-recipe event conventions]] and [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/conventions|the mixed source law]]. All deductions below have author standing. No external theorem is imported.

**Proved, author, deterministically on UOD and BOD for sufficiently large
minimum height.** There is an absolute c>0 such that every nonzero original
canonical triangle, ordinary pair or original bounded member, after its
actual primitive division, either is a member of a fixed finite local
formal-constant family or has

    |T| >= c*2^J,                                    (OS)

where J is its largest active height. Every nonzero constant exception is
an integer and has norm at least one. The constants and the onset need not
be small. This supplies ordinary size, not prime-carrier truncation for the
bounded family.

Proof for a genuine three-height triangle. Write its heights J, B=J-m,
B-d with m,d>=1, and orient the top coefficient positive. Its actual top
coefficient is

    A=2^m*(2^d-1)/(2^g-1),   g=gcd(m,d),
    T=A*(x_top-W_d).

If m>=3, W_d<2^(B+2)<=2^(J-1), so |T|>=A*2^(J-1). If m<=2, the top and
middle labels lie in a fixed temporal neighborhood. Their local multiplier
is not one. Finite local maps therefore give
x_top-x_middle>=c0*2^J once the minimum is large. The correction from Q_d
is at most C*2^(J-d), so it is negligible for sufficiently large d. The
remaining m,d are bounded and all three labels belong to a finite local
family. Its nonzero slopes give the same conclusion with a smaller c;
its zero slopes give the retained constant exceptions. Thus for genuine
nonconstant triangles one may keep the stronger bound c*A*2^J.

Equal-height fallback triangles, pair-reduced presentations and nearby
ordinary pairs are finite local families. Widely separated ordinary pairs
are handled directly by their real height separation. All affine constants
are retained in the finite-family inequalities.

For a bounded member qT+p(x_s-x_t) based on a genuine three-height triangle,
s is a new label: it has t's height and no other presentation label has that
height. The combined primitive divisor h divides p, so 1<=h<=3. Also
|x_s-x_t|<2^J. Since

    A >= 2^max(m,d) >= 2^((m+d)/2),

the stronger triangle bound dominates the perturbation when its width is
large, even after division by h. If A is bounded, both height gaps and the
temporal span of all four labels are bounded. That is another fixed finite
local family, with bounded coefficient vectors after the actual division.

When the base triangle reduces to an equal-height pair, its inactive third
presentation label remains a LEGAL anchor. An active anchor gives a single
local height band. An inactive anchor gives a sum of two equal-height pairs
at possibly different heights, with coefficients bounded by three. Each
pair has a nonzero local slope and real size at least c0*2^its_height. If
the two bands are far apart, the higher one dominates. If their height gap
is bounded, all labels are in a finite local family. Coalescing labels and
the actual combined division only leave finitely many extra bounded
vectors. The all-equal fallback is treated in the same local way. This
exhausts the original bounded family, including inactive anchors.

A finite local zero-slope expression has a value in Z[1/6]. Its literal
value is also in D^(-1)Z, so it is an integer. Nonzero integer norms are at
least one. This proves both parts of OS without a logarithmic-form theorem.

First test: `mixed_forms.py` samples 12000 actual canonical presentations
and 11993 nonzero-vector bounded presentations on the three BOD words,
including 104 inactive-anchor choices. It verifies the <=|p| combined
divisor bound for every genuine three-height sample and collapses the small
real values with their complete affine constants. The smallest observed
bounded ratio |T|/2^J is about 2^-6.823; no constant exception occurs in this
sample. That numerical minimum is NOT a proposed uniform c.
