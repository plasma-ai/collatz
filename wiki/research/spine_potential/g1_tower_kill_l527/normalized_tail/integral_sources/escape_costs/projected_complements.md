---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/projected_complements
desc: |
  Exact quotient reduction and integral rounding for primitive degree complements, with both transformation costs.
tags: []
sources: []
created: 2026-10-27T12:00:00Z
updated: 2026-10-27T12:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/projected_complements

***

## Primitive degree complements through a two-dimensional quotient

**Proved construction; no cofinal size estimate.** At fixed contact L,
Gamma(D-1,L) is primitive in Gamma(D,L), and its quotient has rank at
most two, since it injects into (A_D,B_D). Start with an actual short
integral basis of the old source and any full integral basis of the new
one. Complete the old basis integrally as in the retained construction.
In the COMPLETE original weighted coefficient graph, project the added
one or two rows orthogonally to the old real span. Reduce that quotient
by exact one-dimensional normalization or two-dimensional Gauss
reduction, then subtract integral old rows by nearest-plane rounding.

If p is a resulting projected row and z_1,...,z_r are the old
Gram-Schmidt vectors in that graph, the lifted complement obeys

    ||lift||_1 <= ||p||_1 + (1/2) sum_i ||z_i||_1.              (LIFT)

This follows by writing its remainder along the orthogonal vectors,
each with coefficient of absolute value at most 1/2. All operations on
the complete basis are unimodular. Both combined transformations and
their inverses are retained, along with the full original coefficient
prices and all subsequent contact restrictions. The full new source is
NOT reduced before the complements are constructed. This removes that
black box from a preliminary full-graph reduction without asserting that its cost was
free. The old basis is retained exactly until contact is raised.

`evidence/util/projected_update.py` performs every adjacent degree 8--80 on
the h=4 ramp, 8--64 on the nonperiodic persistent perturbation, and
8--48 on the seed-27 source with its entire original prefix. The seed-27 and all 432 shear controls are included. At h=4,D=80, old contact
151, the two new projected 1-norms have logs 121.199 and 127.674;
the rounding bound has log 142.165; the actual lifted costs have logs
139.167 and 139.600. Both new rows have a unit numerator character.
The complete change and inverse have norm bit lengths 289 and 1779.
Those large inverse costs have not disappeared. After the two contact
restrictions to 153, the smaller original pair margin is 44.889726.

At D=64 the persistent source's final pair margin is 32.401598. On the
actual seed-27 source the D=32 pair margin is -0.852657 and D=48 has
rank one with no character. No actual integer is excluded. The paired
finite bounds remain comparisons of constructed rows, not minima.

The missing input is now explicit in this operation: bounds on the
projected useful quotient directions and old rounding radius that
survive the new contacts at the same cofinal cuts. A crude bound
sum ||z_i||_1 <= r sqrt(graph_dimension) max ||old_i||_1, iterated
at every degree, loses superlinear logarithmic height. The construction
does not justify that crude product, and no sharper cofinal recurrence
has been established. This is still a height gap, not a rank census.
