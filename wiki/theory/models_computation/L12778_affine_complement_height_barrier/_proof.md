---
name: theory/models_computation/L12778_affine_complement_height_barrier/_proof
title: "Proof of L12778"
desc: "A one-piece complementary inverse traps every source boundary between output entries."
tags: []
sources: []
created: 2026-10-29T19:30:00Z
updated: 2026-10-29T19:30:00Z
---

# Proof of L12778

***

The positive word sigma in the statement of
[[theory/models_computation/L12778_affine_complement_height_barrier/_index|L12778]]
is an identity whenever the complete source composition is an identity.
This quantifies over arbitrary real intercepts, not just nonnegative ones.

Let n_i be its letter counts. Take zero-intercept maps with arbitrary
positive slopes having product one. Their sigma product must also have
slope one. Varying any two slopes inversely gives n_i=n_j for all i,j.
Since sigma is nonempty, this common count r is positive. Its slope at the
actual source is lambda^r, different from one, so its periodic realization
is unique and every piece occurs.

Fix a piece i. There is a unique increasing affine complementary inverse
g_i which, in place of f_i, makes the complete source composition the
identity. It is the inverse of the temporal product of all other pieces,
viewed from the boundary after i. Its slope is alpha_i/lambda. Since the
source boundaries are cyclic, g_i(x_i)=f_i(x_i)=x_(i+1). Therefore

    g_i(y)-f_i(y)=alpha_i*(1/lambda-1)*(y-x_i).             (1)

Replace every occurrence of f_i in sigma by g_i. By hypothesis this new
sigma is the identity. Suppose all original entries to i are below x_i.
If lambda<1, (1) is negative at every original entry. Start the original
and replacement walks at the same periodic label. At other letters strict
monotonicity preserves their order. At an i letter, if the replacement
state z is at most the original y, then

    g_i(z)<=g_i(y)<f_i(y).

Thus the replacement walk ends strictly below its start, a contradiction.
If lambda>1 the inequalities reverse: the replacement state is at least
the original one and becomes strictly greater at the first i. This also
contradicts the identity. Repeating the comparison with every original
entry above x_i gives the opposite impossibility. Hence

    min(entries to i)<=x_i<=max(entries to i).

For each piece some output entry is at least its source entry. Every
literal internal prefix is increasing, so the corresponding occurrence
has all those prefix values at least their source values. In particular,
the piece containing a source maximum supplies an output value at least
that maximum. No assumption on integrality, the sign of a label, the least
period, or an intermediate formal edit is used.

The complementary map may have a negative intercept. It is a comparison
map, not a purported admissible insertion. The conclusion consequently
applies to the native 3x-1 and 5x+1 controls as a barrier to this method;
it does not exclude their cycles. A circuit whose old-divisor payment
holds only at the actual source modulus need not satisfy the universal
identity hypothesis and lies outside this theorem.
