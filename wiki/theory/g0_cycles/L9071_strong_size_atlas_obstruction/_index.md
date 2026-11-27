---
name: theory/g0_cycles/L9071_strong_size_atlas_obstruction
desc: "A complete rational source satisfies the strong quotient size bounds but defeats the specified finite atlases."
tags: []
sources: []
id: L9071
statement: |
  Let S=(112,1122,112222) and encode a source by macro digits0,1,2.
        The primitive source with macro word
        1212112121211212112121121211212121121211212112121121212210202
        has K=294,A=466,G=5 and reduced forcing delta=D/5>1.
        Its normalized run quotients obey16<min(T/delta)<17 and
        327<min(H/delta)<328, with both complete cyclic equations exact.
        It has no strict closed path in any of the finite atlases defined
        in the Conventions below, including prefix depths1,2,3.
        Nevertheless replacing22 by13 at zero-based exponent positions2,6
        gives a same-cell exact-G target with block count170 instead of172.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T03:02:47Z
---

# theory/g0_cycles/L9071_strong_size_atlas_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9071_strong_size_atlas_obstruction/_proof|_proof]]: A complete rational source satisfies the strong quotient size bounds but defeats the specified finite atlases.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
contains the argument at this standing. Exact computations are author evidence,
not independent verification or a proof of the arbitrary ordinary-source supplier.

**Conventions and scope.** S1=112,S2=1122,S4=112222. The depth-d atlas is generated
from every positive smooth scalar conjugacy for(S4,S1S4,S2S4) that has
a nonbinary edge, by the prefix-cut construction in the proof, with
1<=prefix length<=d. Smooth means coefficients in Z[1/6]. Run quotients
at a valley X with r following ones and n preceding twos are
T=(X-delta)/(2*3^n), H=(X+delta)/2^(r+1).

**Significance.** [[research/g0_cycles/recursive_denominator_targets/complete_source_carries/_index|The complete-source sketch]] explains
how this restricted result or obstruction bears on least-source descent and
which ordinary hypotheses remain unproved.

**How to verify.** Read the argument and run the full command in the
[[research/g0_cycles/recursive_denominator_targets/complete_source_carries/evidence/_index|shared exact evidence account]]. It states the
finite domains, required inputs and limits of the computation.

## Roadmap

The stated result is complete at author standing.
The [[research/g0_cycles/recursive_denominator_targets/complete_source_carries/_index|remaining binary and nonbinary ordinary selection gaps]]
are separate open questions.
