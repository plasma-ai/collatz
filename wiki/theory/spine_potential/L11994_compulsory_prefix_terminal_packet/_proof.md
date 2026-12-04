---
name: theory/spine_potential/L11994_compulsory_prefix_terminal_packet/_proof
desc: "Complete author argument for L11994 at its stated scope."
tags: []
sources: []
created: 2026-10-29T15:01:32Z
updated: 2026-10-29T15:01:32Z
---

# theory/spine_potential/L11994_compulsory_prefix_terminal_packet/_proof

***

For singleton bounds write u_z=ell_z+v_z, with 0<=v_z<=U_z-ell_z.
Maximizing each c_z v_z independently gives the stated support formula.
For a group I, the variables v_z are nonnegative with sum at most
P_I-sum ell_z. Its support is that remaining capacity times
max(0,max c_z). The groups are disjoint sets of distinct terminal integers;
an original that coalesces with another does not create a second variable.

The coefficients and prefixes come from
[[theory/spine_potential/L11985_paid_terminal_comparison_criteria/_index|the shared affine terminal identity]],
with the guarded A_M,O_M,q_M of
[[theory/spine_potential/L11979_guarded_residual_interval_transfer/_index|the residual interval transfer]].
For an actual remaining clock s=m-h>=L, positivity gives u_z=H_s(z)>=H_L(z).
A paid upper bound U_z must cover that same clock. Clocks m<h+L are a
separate finite window; the formula never assumes the lower prefix when
s<L. In an ordinary-time induction for the source row, m=max(n-2,0),
so s=m-h<n whenever this terminal comparison is used.

For N=615,h=88,L=16 the evidence reconstructs every original pool,
prefix, endpoint and multiplier. It takes the exact rational allowances
in the statement, whose sum is 134387/100000<27/20. Every required finite
terminal Green upper price is computed by an actual trajectory to1 and
the full 1,2 cycle formula. For the prefix lower bounds it sums exactly
16 terms using rational fourth-root enclosures.

In the support check, the positive source coefficients and source prefix
are enclosed upward, while the comparator coefficients and prefix are
enclosed downward. If the resulting upper coefficient c_up is nonnegative,
use the full upper price U_up; otherwise use the prefix lower price ell_lo.
Because u>=0 and c<=c_up, this always bounds c u from above. Every exact
rational support upper bound is negative. Their approximate values for
M=1,...,8 are
-.03949,-.04570,-.21803,-.17300,-.38069,-.10131,-.21541,-1.02763.
The evidence also encloses the signed coefficients from both sides to
identify the positive nonbase support exactly.

The same integer recursion checks all clocks 1<=m<=103. Its maximum
certified upper bound for S_m is below1.331702. For m>=104, s=m-88>=16
and the translated-box certificate applies. Thus every clock is accounted
for, without a killed tail or a substituted original.

The only positive nonbase state is4616, in row M=1. The three exact even
steps 4616 ->2308 ->1154 ->577 connect its full price to the finite base.
This is a finite certificate; writing U_z=g(z) at an unresolved state in
a proposed uniform construction would assume a missing premise. No uniform
supplier or new conclusion about L529 follows from this packet alone.


**Verification record.** This is an author-recorded argument. The
[[research/spine_potential/late_source_green/terminal_prefixes/evidence/_index|exact evidence]]
checks the stated finite inputs; it does not supply independent verification
or prove an open uniform estimate.
