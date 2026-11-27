---
name: theory/g2_divergence/L4362_adaptive_inverse_admissibility/_proof
title: "Proof: Exact inverse admissibility of adaptive residues"
desc: "The normalized quotient, clock and digit sequence with its initial positive seed uniquely reconstructs the original Collatz orbit when the residue and level tests hold."
tags: []
sources: []
created: 2026-10-26T19:00:00Z
updated: 2026-10-26T19:00:00Z
---

# Proof: Exact inverse admissibility of adaptive residues

***

The parity of d_t equals that of u_t. Provided a_(t+1)>=0, the
numerator defining r_(t+1) is even: if epsilon_t=0 then u_t+r_t
is odd, and if epsilon_t=1 then u_t+r_t is even. Thus the recursion
is integral until it explicitly fails a range condition.

For z_t=3^a_t u_t+r_t, substitution into the two recurrences gives

```text
2z_(t+1)=3^epsilon_t z_t+1-epsilon_t.
```

Since 3^a_t is odd, epsilon_t is exactly `(z_t-1) mod 2`.
Consequently x_t=z_t-1 follows the shortcut Collatz rule; positivity
is preserved from x_0>=1. The separate w recursion is the actual
affine weight recursion of its parity tape. The normalization
inequality makes a_t its unique logarithmic floor, and the residue
range makes r_t the least residue of z_t modulo 3^a_t. This proves
one direction and uniqueness. Substituting any actual canonical
normalization into these formulas proves the converse.

The original depth is `v_2(3^a_t u_t+r_t)`. Hence the condition
`3v_2(z_(t+h))-2h<=3v_2(z_t)` for all h>=0, and cofinality of
its bounded-depth occurrences, are predicates on the reconstructed
data. Normalization does not erase these conditions.

For the specified ideal code, d starts (0,-1,0,0,1). At t=0 the
decoder gives epsilon_0=1 and a_1=r_1=0. At t=1 it gives
epsilon_1=0, so a_2=-1. The actual orbit from z_0=2 instead
begins 2,3,2. Even the ideal parameter identity
`(R-1)3^beta=z_0-1` is therefore insufficient for admissibility.

Controls sharing bounded quotient values, flat weights and a rotation
clock refute estimates under those common hypotheses. They do not
refute an estimate that additionally uses this exact decoder and the
original pd predicate. No general closure of the normalized method
follows from the common-property obstruction.
