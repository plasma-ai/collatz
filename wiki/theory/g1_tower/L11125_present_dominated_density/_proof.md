---
name: theory/g1_tower/L11125_present_dominated_density/_proof
desc: Every positive native orbit has a fixed positive lower density of tie-inclusive present-dominated times; H1 forces an empirical atom at minus one.
tags: []
sources: []
created: 2026-10-29T05:00:00Z
updated: 2026-10-29T05:00:00Z
---

# theory/g1_tower/L11125_present_dominated_density/_proof

For native positive states, x_(t+1)+1<=(3/2)(x_t+1). Therefore

    sigma_t<=3log2(x_t+1)-2t<=C_0-kappa t.

The right side tends to minus infinity, so every future maximum is attained
and present-dominated times are cofinal. On an odd step d decreases by one;
on an even step d_t=0 and d_(t+1)>=0. Thus d_(t+1)>=d_t-1 and
sigma_(t+1)>=sigma_t-5. The first present-dominated time after t_j attains
the maximum of all scores strictly after t_j. It follows that

    0<=sigma_(t_j)-sigma_(t_(j+1))<=5.

If t_q is the first such time at least N, exactly q of them are below N,
and

    sigma_(t_0)-5q<=sigma_(t_q)<=C_0-kappa N.

This proves the count. Under the tending-depth hypothesis, each fixed
clopen cylinder x=-1 mod 2^D contains all but finitely many of these times.
Every empirical weak limit therefore gives each such cylinder mass at least
kappa/5. Continuity from above for probability measures gives the same
mass to their intersection {-1}.

All times concern the one original integer. The native sign enters through
kappa>0; the analogous quinary drift is not positive. This is a necessary
occupation statement, not an atom-exclusion theorem: invariant 2-adic
measures may contain the fixed atom at -1. In particular no contradiction
or H1 upper energy supplier follows from the density bound alone.

[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/residual_corrections/scope|The checkpoint scope analysis]]
retains the distinct exit-cut occupancy bound and an actual finite counterexample
to its endpoint-free reading. Those are not used in this all-cut proof.
