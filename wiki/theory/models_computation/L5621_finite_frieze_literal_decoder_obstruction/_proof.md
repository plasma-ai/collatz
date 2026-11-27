---
name: theory/models_computation/L5621_finite_frieze_literal_decoder_obstruction/_proof
desc: "Why a smaller cluster is not a smaller cycle."
tags: []
sources: []
created: 2026-10-27T09:20:01Z
updated: 2026-10-27T09:20:01Z
---

# theory/models_computation/L5621_finite_frieze_literal_decoder_obstruction/_proof

***

Use the complete variable list from
[[theory/models_computation/L5620_cyclic_arithmetic_lp_embedding/_index|L5620's finite-pattern theorem]].
Let M be the maximum odd label of a nonterminal positive integer cycle.
Its labels are at least 5: a cycle containing 1 is terminal, and a
multiple of 3 cannot be an odd successor of 3x+1. Each incoming divisor
therefore satisfies

    Y_i=(3x_(i-1)+1)/x_i <= (3M+1)/5 < M.

Leave a smallest original label unmutated and activate every other index.
The remaining original minimum is strictly below M: a constant integer
cycle would be a fixed point and hence terminal. This mixed cluster has
maximum below M. It gives no new orbit by itself.

The Y_i are even. Also D=2^E-3^n is odd and positive. For n>=2,
2^E>3^n implies E>=4, so D is 5 modulo 8 for odd n and 7 modulo 8
for even n. In particular D>1. The only odd cluster-variable values
available are the old x_i and D.

Any two cycles of a deterministic map sharing a label are the same
cycle. Thus a strictly smaller cycle cannot use any original label.
If its labels all belong to the complete cluster inventory, its only
possible label is D. A repeated one-label cycle is a fixed point; the
equation 3D+1=2^a D forces D to divide 1. This contradicts D>1.

This argument allows the decoder to use multiple clusters, permute labels,
and repeat labels. It does not exclude arithmetic functions of cluster
variables, enlarged exchange objects, or different periods whose labels
are outside this inventory. The natural terminal decoder, recovering
Y_k=(D+3^n)/product_(i!=k)Y_i and then X_i=C_i/D, returns the original
cycle exactly and hence cannot decrease its maximum.

**Verification record.** This is an author-recorded proof from the full
finite-pattern statement. Positivity of the source and ordinary integer
fixed-point divisibility are used explicitly. No independent audit is
asserted.
