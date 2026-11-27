---
name: theory/g1_tower/L12376_literal_filtered_quotient_witness/_proof
desc: A complete grade-20 quotient at the original seed 65534 attains the exact integer-margin ceiling after image content reduction.
tags: []
sources: []
created: 2026-10-29T12:20:23Z
updated: 2026-10-29T12:20:23Z
---

# theory/g1_tower/L12376_literal_filtered_quotient_witness/_proof

***

The exact Q,R coefficients, all five input root pairs and their combination
are retained in assets/literal_witnesses.json under the
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/_index|direct-quotient evidence owner]].
The fixture is the entry with start 65534, grade 20 and contact 37.
The checker regenerates the full original shortcut prefix, checks every
contact coefficient, the degree bounds, both polynomial gcds, every image
coefficient, and the stated combination coefficient by coefficient.

It independently reconstructs the entire grade-21 actual-root lattice
and checks equality with the retained root basis by HNF. Thus the input
space is fully specified. [[theory/g1_tower/L12373_useful_root_quotient/_index|L12373 identifies its exact integral divided kernel]];
the retained combination belongs to that kernel and its derivative
functional is nonzero. The two polynomial components divide exactly by
3z-2 and return the retained W.

Direct integer arithmetic gives

    1152950917712642919*65535 - 774666383730277529
      =75557863725914323419136=2^76.

The primitive coefficient height is between 2^60 and 2^61, so its bit
length is 61. Before dividing by the COMPLETE image gcd 12 the value
valuation is 78. Two binary bits are therefore debited, even though the
polynomial coefficient gcd is one. The resulting margin is 76-61=15.

For any nonzero integer value at C>=1, with primitive height H and
valuation v, one has 2^v<=|aC+b|<=C H<C*2^bit_length(H). Hence
v-bit_length(H)<log2 C. For C=65535, no such integer margin can exceed
15, which this witness attains. This is an output-image optimum only.

The source window has distinct positive odd states but is finite. The
same integer must supply every later prefix in an H1 argument; the
witness neither establishes that premise nor replaces it with a family
of finite realizers.
