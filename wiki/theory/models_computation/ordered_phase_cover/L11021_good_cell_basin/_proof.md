---
name: theory/models_computation/ordered_phase_cover/L11021_good_cell_basin/_proof
desc: "Bounded native dynamics from unbounded precision, followed by fixed-order and full-word recovery."
tags: []
sources: []
created: 2026-10-29T10:52:00Z
updated: 2026-10-29T10:52:00Z
---

# theory/models_computation/ordered_phase_cover/L11021_good_cell_basin/_proof

***

Assume gcd(r,A)=1, 1<A/r<2, and
0<delta=A-rlog_2(3)<1/r. Use the forward cubes of [[theory/models_computation/ordered_phase_cover/L11020_native_two_end_cover/_index|L11020]], allowing either initial level
s_0 and retaining eligibility at every later position. Repeated rank labels
may be independent in this relaxation. Write R_M for their union modulo 2^M.
Here t=A-r and p_i=floor((q+iA)/r), with eligibility
0<(q+iA mod r)<t.

LEMMA. If a positive odd integer x lies in these cubes for arbitrarily
large M, its ordinary orbit eventually enters an ordinary common-J band
cycle of primitive period r and exponent sum A. Conversely every phase
of such a cycle survives every sufficiently large modulus.

PROOF. Of the finitely many starting ranks q and labels s_0, one survives
arbitrarily deep. Each congruence uniquely forces the native exponents
before its precision ends, because the first remaining term has strictly
smaller two-adic valuation than the tail. These are prefixes of the SAME
ordinary orbit. Its labels are uniquely s_i=p_i+s_0-S_i, hence binary
and eligible for every i>0. All native exponents are between one and
three, and S_i=iA/r+O(1).

Let b_i=p_(i+1)-p_i and let v be the positive r-periodic unit profile
of the unlifted mechanical word. Set u_i=x_i/2^s_i. Then

    2^b_i u_(i+1)=3u_i+2^(-s_i),
    2^b_i v_(i+1)=3v_i+1.

Forcing lies in [1/2,1], and the homogeneous product over a period is
rho=3^r/2^A<1. Comparison with v and v/2 bounds u, hence the positive
integer orbit x. Explicitly a homogeneous prefix product is below two,
so u_n<=v_n+2x_0, x_n<=2max(v)+4x_0. Bounded deterministic integer orbits
eventually cycle. Keep augmented state (x_i,i mod r). On an eventual
period common to the native cycle and b, the label difference at successive
copies is constant and bounded, therefore zero. Comparison on that
periodic part gives v_i/2<=u_i<=v_i exactly.

For the unlifted mechanical profile, denote its rank-q phase by v_[q].
The good-cell logarithmic error identity gives at nonzero rank q
log_2(v_[q]/v_[0])=q/r+E_q, |E_q|<delta<1/r. Thus v_[0] is the minimum and
max(v)<2min(v). Consequently the eventual actual cycle has spread below
eight, since x_i lies between v_i/2 and 2v_i.

Here the fixed-order argument is load-bearing: for
odd phases at dyadic level difference d<=2, the normalized image
difference has sign controlled by 3e+1-2^d, with e nonzero odd. Negative
e gives negative sign. Positive e gives positive sign except d=2,e=1,
which would merge two successors and is impossible in a cycle. Hence
the normalized successor is a fixed cyclic rank shift. If p is primitive
period and B its exponent sum, gcd(p,B)=1. B/p equals the limiting mean
A/r, so reduced fractions imply p=r and B=A. This excludes the terminal
cycle as a limit, since its mean is two.

Now b and native exponents have period r, so s_(i+r)-s_i is constant
in i and bounded along repetitions, hence zero. One common periodic
subset J of ranks 1,...,t-1 results. This is its actual ordinary unit
profile: full D divides C_0. The good-cell error identity gives the
intended levels and order, rank-zero minimum h, and unlifted rank-t
phase (3h+1)/2. Every lifted rank is below rank t, so maximum<3h+1.
The converse is the original residue formula. QED.

The rational mechanical v is an auxiliary comparison, never a new
integer cycle. D>0 and positive forcing give contraction. Native minus
and five controls do not meet all of these hypotheses.

Finite comparisons: v/2<=u<=v and full C_i hold for every J at (3,5),(5,8),
and empty, singleton, full, alternating J at (41,65). Mechanical spreads
are 37/23,557/319,717092404687534171069/364625035073295549935, all below two.
The separate native decoder checks the finite-code interface. Standing: author-recorded, without independent verification.

CONSEQUENCE. If a good cell has no band cycle, each integer in any fixed
finite interval eventually leaves its relaxed cubes. A common finite
depth empties that interval. Thus band exclusion itself implies the
existential-M conclusion of an unspecified-depth window estimate, even with zero count. Allowing an
unspecified arbitrarily deep modulus gives no separate quantitative
saving. A rough conditional bound is explicit: for starts<=H put
B=ceil(2max(v)+4H). More than 2r(B+1) admissible native steps repeat
the complete augmented state (x_i,i mod r,s_i), so its deterministic
continuation has periodic admissible labels and produces the cycle above.
M>6r(B+1) supplies enough
precision. This O(r(H+max(v))) scale still assumes cycle absence; it does not
prove it. A bound around log H is a much stronger arithmetic problem.

The fixed-order implication consumes
[[theory/models_computation/ordered_phase_cover/L10995_dyadic_successor_cover/_index|L10995's strict eight-spread case]],
and the final common-J profile uses
[[theory/models_computation/ordered_phase_cover/L10996_band_three_lift_sets/_index|L10996's good-cell representation]].
The necessary distinction between existential depth and a fixed logarithmic
depth is retained in the
[[research/models_computation/ordered_phase_cover/residue_windows|window-count argument]].
