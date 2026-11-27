---
name: theory/g0_cycles/L2984_cyclic_gap_graph_phase_anchor/_proof
desc: "A finite graph classifies closed equal-total block words with integral boundary gaps while retaining the absolute ordinary phase."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2984_cyclic_gap_graph_phase_anchor/_proof

***

**Standing: the finite graph construction is proved. Integral gaps alone
are insufficient, with a retained positive unit rational counterexample.**

Fix an alphabet of actual odd words with common totals (a,k), with
b=2^a, u=3^k, d=b-u>0, and numerator digits S. For a cyclic sequence of
these blocks let x_i be its actual boundary phases and

    z_i = x_(i+1)-x_i.

The block equations imply

    d*x_i + b*z_i = S_i,
    b*z_(i+1) = u*z_i + S_(i+1)-S_i.                  (P2)

All boundary phases lie between S_min/d and S_max/d. This follows by
unrolling the closed contracting affine maps: the weights on their fixed
points are positive and sum to one. If the gaps are integers, put
G=floor((S_max-S_min)/d). A state is (S,z), |z|<=G, for which

    x=(S-b*z)/d,  x+z

both lie in that positive interval. The next state (T,z') must satisfy
b*z'=u*z+T-S. It then has x'=x+z exactly, so consecutive blocks overlap
at their actual phase. This is not an independently chosen residue at
each edge. The anchor

    chi = (S-b*z) mod d                               (P3)

is constant along every edge. A closed component is ordinary exactly when
chi=0: S is odd and b is even, so an integral x is automatically odd.
The affine endpoint equation then forces every intermediate parity and
row division of the declared block. Positive phases and the closing seam
are retained. Thus the finite graph treats arbitrarily many alphabet
blocks, rather than imposing a bound on their number.

Apply this to the following two words

    P=(3,3,1,1,1,1,2),  S_P=16177,
    Q=(1,1,1,3,2,1,3),  S_Q=3611.

Here (a,k)=(12,7), d=1909 and G=6. There are eight admissible states and
four edges. Its only cyclic components are the two constant-word loops
and the two-state alternating component. Their anchors are respectively
905, 1702 and 349. None is ordinary. The alternating component is exactly

    x=7985/1909, y=11803/1909, y-x=2.

It explains why an integral gap cannot replace an ordinary source. With
literal forcing c=1909, the same component has x=7985, y=11803, gap 3818
and anchor zero. The forcing multiplies the digit term in (P2) and (P3);
it is not dropped.

The same graph first test covers arbitrary concatenations of the thirty
ballot 12/7 blocks and the seven ballot 8/5 blocks. Both have only
nonordinary constant-word components. These are scoped all-length
results, not a whole-source cover. In particular, a decomposition into
more than one equal-total block requires noncoprime full totals; it cannot
by itself cover the 485/306 controls. `wiki/research/g0_cycles/cyclic_lag_minors/contextual_heights/evidence/util/gap_automaton.py` also keeps all
thirty-one native or literally cleared controls, with their zero anchors.
