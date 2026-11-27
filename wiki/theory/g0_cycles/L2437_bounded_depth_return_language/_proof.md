---
name: theory/g0_cycles/L2437_bounded_depth_return_language/_proof
desc: "A shifted pure rotation realizes the perturbed floor word; disjoint forbidden pairs count all eligible reset masks."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T09:30:06Z
---

# theory/g0_cycles/L2437_bounded_depth_return_language/_proof

Use v_i-1=2^(q_i)ell_i, ell_i+1=2^(s_i)t_i and
v_(i+1)=3^(s_i)t_i from
[[theory/g0_cycles/L2917_local_maximum_carry_graph/_index|the complete
descent representation]]. A block (q_i+1,1^(s_i-1)) has q_i>=1,
s_i>=1 and a reset from v_i to v_i+2^(q_i)-1.

Put B=min v_i. Every reset ratio is at most exp(Lambda), because
their product is exp(Lambda) and each is greater than one. Thus every
raw reset is below 2^D exp(Lambda)B<2B. All peaks are in [B,2B)
and have zero normalization clock. Between resets the s_i homogeneous
rows divide by two or four, have total denominator exponent q_i+s_i,
and exactly q_i of them divide by four. Their representatives stay
integral: the physical intermediate coordinate increases from below
its terminal peak, so normalization into [B,2B) uses no negative power
of two. No reset crosses the cut.

## Perturbed floor words

The bulk phase lifts on a window are theta+j alpha+e_j, with
nondecreasing e_j of range at most epsilon. The hypothesis
epsilon<min_(1<=j<=N)||j alpha|| means that at most one of the
floor thresholds of these N+1 lifts can fall in an interval of width
epsilon. If none does, their floors are already constant across
that interval. If one does, choosing the appropriate side of that
threshold gives theta' with |theta'-theta|<=epsilon whose pure
rotation has the same whole floor vector. Equality at a threshold
uses its half-open convention. Thus the complete bulk word is a
factor of the pure rotation, although the original starting phase
need not itself give that factor.

A true peak has phase in [0,D]. Accounting for its reset and the
accumulated error places its pure counterpart in the circle interval
J=[-2epsilon,D+2epsilon], of length D+4epsilon<1.

Call a division by two U and a division by four F. Since alpha>1/2,
there is no UU in the mechanical word. The U edges between time
positions are therefore disjoint pairs. Adjacent reset marks cannot
straddle U, since their completed block would have q=0. They may
straddle F: s=1 is legal and must remain in the count.

If e positions are eligible and b disjoint U pairs have both ends
eligible, the number of allowable subsets is exactly

\[
 2^{e-2b}3^b.                                      \tag{1}
\]

For an upper bound, it suffices to impose only those U pairs whose
starting phase is in [0,max(D-alpha,0)); both endpoints are then
in [0,D], hence in J. Uniform interval discrepancy gives

\[
 e\le N(D+4\epsilon)+E_N,\qquad
 b\ge N\max(D-\alpha,0)-1-E_N.
\]

Substitution in (1), noting log(3/4)<0, bounds the mask count by

\[
 \frac43\exp\bigl(N[h(D)+4\epsilon\log2]
                         +E_N\log(8/3)\bigr).     \tag{2}
\]

There are fewer than 3(N+1) distinct starting-phase thresholds from
the homogeneous rows and the two endpoints of J. Count both the open
arcs and the patterns at their endpoints, including coincident
thresholds. This gives fewer than 6(N+1) joint row/eligibility factors.
Between
successive visible marks, q is exactly the intervening F count.
Only the last marked q needs its full free label, at cost Q. A window
with no mark gives the all-one physical word. Taking N=l+1 retains
both boundary runs. Multiplying (2) by the phase and last-label counts
gives a coefficient below eight, and in particular the stated safe
constant twelve. The count is for complete physical
exponents, not just marked positions. Ordinary integrality also gives
Q<=floor(log_2(V-1)), V=max v_i.

## Discrepancy and scope

For a coprime a/q with |alpha-a/q|<1/q^2, compare a block of q
rotation points with the equally spaced q-grid. Their displacements
have one sign and magnitude less than 1/q. Moving an interval's
endpoints to cover these displacements, together with the grid
rounding error, bounds its counting discrepancy by three. Splitting
any length at most N into q-blocks and a shorter remainder gives
3floor(N/q)+q. The trivial bound N proves the displayed E_N.
Arbitrarily large approximating denominators imply E_N=o(N), without
an effective irrationality exponent for that qualitative statement.

For the abstract unperturbed mask language, interval frequencies in
(1) give limiting rate h(D). This is not an ordinary-source lower
bound. In particular the rate tends to log(3/2)+alpha log(4/3) as
D increases to one; failure of an upper-count consumer near that
depth does not refute every source-specific restriction.

Reset perturbations do not give a naive monotone inclusion between
fixed-band languages. The ordinary block v=15 to 27 has q=1,s=3;
its homogeneous endpoint 405/16 fits [15,405/16] while its actual
endpoint does not. Conversely v=3 to 3 fits a point band and its
homogeneous endpoint 9/4 does not. The enlarged eligibility interval
and the phase-separation hypothesis above supply the needed repair.
