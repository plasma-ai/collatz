---
name: theory/spine_potential/paid_excursion/L9009_digit_rank_potential_collisions/_proof
desc: "Proof of L9009."
tags: []
sources: []
created: 2026-10-28T07:13:00Z
updated: 2026-10-28T07:13:00Z
---

# theory/spine_potential/paid_excursion/L9009_digit_rank_potential_collisions/_proof

***

Exact witnesses, in the order of the three specifications, are

    (n,z,length,odd)=(1067071,1081631,19,12),
                     (1664203,1872229,3,2),
                     (3302235,3347291,19,12).

For each witness, native iteration determines the entire word. The
retained exact checker verifies every parity, endpoint, prefix guard,
digit length, boundary digit and overlapping count, as well as
5(z+1)<8(n+1). The 19-step coefficient is 3^12/2^19>1;
each nonempty proper prefix has larger coefficient. The three-step
word is 110 with coefficient 9/8. These facts can also be checked
directly from the displayed integers.

At a collision the h terms cancel. The remaining height increment
is strictly less than log_(8/5)(8/5)=1, disproving the required
one-edge inequality. Fourteen retained witnesses include smaller
feature specifications. No assertion is made about larger windows,
ordered digit histories or source-dependent nonlocal costs.
