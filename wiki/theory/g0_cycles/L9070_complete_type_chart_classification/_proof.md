---
name: theory/g0_cycles/L9070_complete_type_chart_classification/_proof
desc: "Two complete current-type graph models admit only source cuts without an extra modulo-five condition."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L9070_complete_type_chart_classification/_proof

***

Write phi_i(x)=alpha_i*x+beta_i. Zero count difference around every
closed walk gives integer potentials k_i,a_i, normalized at state0.
Put e_i=a_i-k_i. On edge i->j,

    K_ij=K_i+k_j-k_i, A_ij=A_i+a_j-a_i,
    alpha_i=alpha*3^k_i/2^a_i.

Nonnegative K_ij and excess give finite bounds on all potentials;
zero K must also have zero A. Self-loops fix y_i=phi_i(x_i) to
the finite same-cell target fixed points, where x_i=N_i/D_i.
A single edge with x_i!=x_j then determines alpha exactly from its
literal numerator. Every other edge is checked by both coefficients.
This proves that enumeration has no coefficient cutoff.

For(12,112,122), the bounds are k_1,k_2 in[-2,3], e_1 in[-1,1],
e_2 in[-1,2]. There are170 valid charge patterns and4351 positive
smooth candidates, of which108 pass all nine edges. Each resulting
chart is explicitly matched to a source cut from offset-1 (inverse
of the preceding final2) through the current type and the next
common initial1. The checker verifies the potential differences
and that every literal target is exactly the intervening source
segment. Thus all closed targets are source rotations, of any length.

For(112,112222,1122), the bounds are k_1 in[-3,6],e_1 in[-1,4],
k_2 in[-3,4],e_2 in[-1,2]. Joining the short pair first yields108
base charts and550 charged variants, and extension to the third
state gives1308 full dictionaries. All412 smooth cases are matched
to source cuts from offset-1 through the current block and the
following common112 prefix, with every edge checked literally.
For each of the remaining896 cases, remove factors2 and3 from
coefficient denominators and test all five residue classes. The
remaining denominator is1 or5 and the only admitted class is1;
552 of these dictionaries have a nonbinary edge.

These are complete finite proof obligations in util/finite_models.py
and util/boundary_charts.py. Empty target edges are included. A
calibration of all2031 positive binary presentations through length12
has51 in the first language; all108 maps give only rotations.
The other1980 lie outside that model and are not supplier failures.
Longer context, other transition graphs and complete-source maps
remain outside both classification statements.
