---
name: theory/g0_cycles/L11653_native_residue_descent_cell/_proof
desc: "Exact argument and scope of L11653."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11653_native_residue_descent_cell/_proof

***

Every word in the cell is primitive: a proper repeat count would divide
both 20 and the number of 5s, which is three. There are
binomial(20,3)/20=57 rotation classes. The evidence enumerates every
three-element subset of the twenty positions, canonicalizes by minimum
rotation, and compares the resulting list with the retained certificate
words. Equality of the two lists proves that no class is omitted or
duplicated.

For each class compute the native forcing d=D/gcd(D,C(w)) and all
rotated source values d C(rotation(w))/D. The replay verifies that they
are positive odd integers, that min X>1, and that every literal edge
3X_j+d=2^w_j X_(j+1) holds. Thus there is no family of symbolic words
standing in for the actual source cycles.

For 42 classes the certificate gives a lag t and interpolation r.
L11649 constructs the target, verifies the full source-residue condition,
all literal edges and the decorated inverse, and strictly reduces the
maximum. The primitive target period is at most twenty and its minimum
is above min X>1, so the original rank decreases.

For the other fifteen classes every eligible two-clock lag is replayed
and fails integer admission. Their certificates instead give carries for
f=(3,1,1,3,1,1,3,1,1,1)^2. The exact rational prefix matrix is inverted,
and the resulting coefficient vector is checked against every row, the
permutation of target labels, and coprimality of every coefficient
denominator with the full D. Fourteen vectors are nonnegative; the final
one has negative entries. L11651 gives whole literal transport in both
cases. Direct computation checks every target edge and the finite crossing
identity, including the signed case. The target has actual primitive
period ten, and its native minimum is greater than 1. Period therefore
pays rank on all fifteen classes.

The rational coefficients need not be stored as large tables: the retained
integer source word, target and carries determine them uniquely, and the
replay solves and checks them exactly. The certificate inputs are
`evidence/assets/cell_certificates.json` under the linked research owner.
The proof's finite premises are verified by `evidence/main.py`, with no
floating-point search or cached output needed for this cell.

Rotating any certified source rotates the literal cycle and preserves its
native forcing and original rank. The claim therefore covers every word
in the cell, not only its chosen anchors. All forcings here are native,
not unit forcing. No inference of ordinary coverage is made.
