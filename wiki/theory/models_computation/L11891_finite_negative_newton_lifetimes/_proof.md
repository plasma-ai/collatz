---
name: theory/models_computation/L11891_finite_negative_newton_lifetimes/_proof
desc: "Negative Newton differences through order twenty have fully covered finite native lifetimes."
tags: []
sources: []
created: 2026-10-29T22:46:01Z
updated: 2026-10-29T22:46:01Z
---

# theory/models_computation/L11891_finite_negative_newton_lifetimes/_proof

***

For 0<=k<=4 the negative source set is empty by L11887. The following finite cover handles the remaining stated orders.

For one (k+1)-digit cylinder let a be its least positive source and
v=Delta^k f_0 at a. Every positive source of that cylinder is

    g_0=a+8^(k+1)t,  t>=0,
    Delta^k f_0=v+t.

Thus every negative source is exhausted by 0<=t<-v. The complete counts for
orders 5,...,11 are 12,66,297,1267,5115,20612,81012. Every one was continued
at its own unchanged root to the first failed native guard. Their maximum
lifetimes are 9,10,14,13,18,17,22, respectively. No sampled lift or presumed
constant tail is used in this enumeration.

A complete prefix-cylinder cover handles every order 4 through 20 by pruning against a finite source box. The coarser bound used by that implementation is

    G_k=floor((8^(k+1)(2^k-9)-1)/9).

For completeness this bound follows without (NS). For N digits set
alpha=g_N/r^N and t_j=alpha r^j-g_j in [0,1). Then

    f_j=alpha r^j/8+(e_j-t_(j+1))/9.

After k differences the error is strictly greater than -2^k/9. If the
integer Delta^k f_0<=-1, then g_0<8^(k+1)(2^k/9-1), yielding G_k. The
sharper (NEG) only reduces this box.

The prefix state is (d,a,b), where a is the least nonnegative source residue
modulo 8^d and b its endpoint after d digits. For a prospective digit e,
the unique lift is

    u=(-b-e) mod 8,
    a'=a+8^d u,
    b'=[9b+e+9^(d+1)u]/8.

All later lifts have source at least a', so a'>G_k prunes the cylinder.
Once 8^d>G_k, at most one positive original remains; it is continued
deterministically through 2k+1 digits. This proves the cover is complete.
The zero residue is retained until its positive lift either exceeds the box
or appears on a later branch; it is never mistaken for a positive source.

At orders 4,...,20, the only survivors in these coarse boxes are two at
k=6 and three at k=8. Their kth differences are respectively (0,4) and
(15,0,15). All other boxes contain no survivor through 2k+1 digits. An
independent Python whole-word CRT enumeration, which uses no prefix update,
reproduces the complete survivor sets at k=4,...,8; every later retained
survivor is also replayed directly. The C++ arithmetic is signed 128-bit;
the executable rejects orders above 22. At that bound, even the conservative
intermediate estimate 2^(4k+3) r^(2k+1) 2^k is below 2^127. The prefix
recursion stops immediately after 8^d exceeds the box, with d<=31; its
endpoint numerator is below 81*9^31<2^106. Thus no integer operation
approaches signed-128 overflow.

This is a finite, author-level all-source certificate for the stated orders,
using an analytic source bound plus an exact finite cover. It proves no
uniform statement in k. It cannot select one infinite original from the
different finite cylinders.
