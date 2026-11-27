---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/residue_join
desc: "A complete finite legal-height residue join preserves the target seam and leaves source-conditioned nonemptiness explicit."
tags: []
sources: []
created: 2026-10-27T09:28:50Z
updated: 2026-10-27T09:28:50Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/residue_join

***

Use the [source notation](_index.md) and put m=D/gcd(D,d). The exact target
condition is m|N(q). Rotate to a cut with small H_0 and fix q_0. For a split
j, enumerate legal prefixes q_0,...,q_(j-1) and keep one representative for
each pair

```text
(q_(j-1), sum_(i<j)c_i*2^q_i mod m).
```

Enumerate every legal suffix q_j,...,q_(t-1). Join a prefix to a suffix
only when their residues sum to zero modulo m, the edge across the split
is legal, and alpha_(t-1)+q_0-q_(t-1)>=1. Iterate every q_0 in [0,H_0].

**Completeness argument.** Every legal full q gives one enumerated prefix
and suffix. Discarded prefixes have the same final height and residue as
the retained representative, and their initial height q_0 was fixed.
Suffix compatibility depends only on those data. Thus replacing a prefix
loses no possible completion. Conversely every joined pair satisfies all
height bounds, every internal edge, the split edge, the periodic edge and
the one simultaneous target congruence. No separate-prime selection is used.

For an accepted word, N(q)=2^q_0*rho(v), where
v_i=alpha_i+q_(i+1)-q_i. Since rho(v), d and D are odd, integrality makes
the target's normalized value R_0=d*N(q)/D have exact valuation q_0. The
same argument at rotations gives every ordinary phase. The implementation
additionally replays the literal map and verifies closure and all q_i.

This proves the finite algorithm's specification by exhaustive decomposition.
Its prefix cap returns `resource_cap`, never `empty`. A completed empty run
decides only the supplied strip. The W2337 unit control, with modulus
43295774645, finishes using 1896 prefix states and 5043 suffix paths after
rotation to a zero-height cut. The state structure avoids scanning that
modulus. The modulus-13 counterexample of L2680 is occupied; one join at
cut 8 gives q=(0,0,0,0,0,0,0,0,0,1), N=130013 and R_0=1245974585 at its
actual forcing.

**Open implication.** The actual ordinary source supplies paths on an
antiperiodic sign seam. The target join requires a periodic height seam.
Neither the proof of completeness nor the program derives an accepting
state from the source's M-integrality. A theorem coupling that entire
ordinary lattice to a zero target residue at d=1 is still required. This
is the same target-selection problem, with a concrete finite state space
on which a new selection or separating argument can act.
