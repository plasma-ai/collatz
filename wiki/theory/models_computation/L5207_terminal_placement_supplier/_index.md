---
name: theory/models_computation/L5207_terminal_placement_supplier
title: "L5207: unit closure supplies an integral distributed terminal placement"
desc: "The open source-closure implication for J=01 insertions; the proved complete-height theorem makes this universal supplier equivalent to cycle exclusion."
tags: []
sources: []
id: L5207
statement: "For every displayed word w of a nonterminal positive integer shortcut 3x+1 cycle, there exists a nonzero vector r of nonnegative integers such that D_R divides N_2(r), where p=length(w), k=count_1(w), R=sum r_i, rho_i=sum_{j<=i}r_j, D_R=4^R 2^p-3^R 3^k and N_2(r)=sum_i (5e_i-2)2^i 3^(k_>i)3^(R-rho_i)4^rho_i."
status: open
depends_on: [L5203]
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T11:21:35Z
---

# L5207: unit closure supplies an integral distributed terminal placement

[[theory/models_computation/_index|..]]

***

**Standing.** Open. Source closure D=2^p-3^k dividing B does not yet
give a construction of r. No residue independence or counting argument
is asserted. The vector may depend on the complete source word and its
integer labels, and output words may repeat a shorter word.

**Dependency role.**
[[theory/models_computation/L5203_safe_terminal_placements/_index|L5203 converts this exact divisor into a positive nonterminal integer output with smaller maximum]].
If the assertion holds, choose a hypothetical nonterminal integer
source with least maximum; its output contradicts minimality.
Conversely, if every positive integer cycle is terminal, the assertion's
domain is empty. Thus this universal supplier is equivalent to the
target, not a proved strictly weaker intermediate claim.

## Verification and hard instances

There is no known nonterminal unit integer source to test directly.
The [[research/models_computation/finite_binary_carry_surgery/terminal_placements|exact offset and rational tests]]
separate local validity, complete height and denominator cancellation.
They are reproduced by

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/evidence/main.py

Passing those tests does not verify this open statement. The 5x+1
controls admit the analogous rational height descent but no tested
integer placement, showing why the height argument alone is insufficient.

## Roadmap

Attack the correlated divisor problem using full source closure.
A second construction permits safe clusters of both terminal orientations
and tries to force an output power u^q. Its displayed denominator then
has an explicit common factor, but the primitive condition D_u dividing
B_u remains open. This is a wider supplier than the pure-J statement
on this card and is not silently substituted for it.

The [[theory/models_computation/L5212_balanced_seam_supplier/_index|all-balanced integer graph supplier]]
permits deletion and arbitrary balanced lengths while enforcing full
integer height directly. Its offset repair escapes a complete pair-graph
failure. It does not establish the pure-J statement on this card.
