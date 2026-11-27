---
name: theory/g1_tower/L12374_literal_zero_border_price/_proof
desc: One zero-letter literal border raises every nonzero coefficient norm above 2^37 while its value index grows only by four.
tags: []
sources: []
created: 2026-10-29T12:20:23Z
updated: 2026-10-29T12:20:23Z
---

# theory/g1_tower/L12374_literal_zero_border_price/_proof

***

The full positive shortcut orbit supplies every coefficient; no later bank
replaces C. Initially c0=1, c1=...=c14=0 and c15=2. Hence the pair
(z^16,z^16) has contact through order 31 and coefficient norm 2.
The source also has c31=0, but the coefficient of z31 in its contact
error is 2. For its rooted lift (3z-2)(z^16,z^16), that coefficient
is -4. The next contact equation sees the old c15 in a convolution.

The norm lower bound has an exact rational certificate in
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/_index|the retained full-lattice coefficient basis]].
The checker independently generates the entire integer kernel of the
contact matrix by a unimodular HNF transformation. It checks that the
retained three-row basis at grade 17 and contact 32 has the same HNF,
and that its low-product R coefficients and all contact rows are exact.

Orthogonalize those three rows over Q. Every squared Gram-Schmidt pivot
is at least 2^74. For any nonzero integer combination of the rows,
take the largest index with nonzero coefficient. Projection onto that
orthogonalized row has an integer coefficient of absolute value at least
one. Its Euclidean norm, hence its l1 norm, is at least 2^37.
This is an inequality for every nonzero contact, not an optimality claim
about an LLL basis row.

The checker independently evaluates phi_17 on a full basis before and
after the border. The gcds are 12884901888=3*2^32 and
51539607552=3*2^34. Equivalently the border's first-coordinate gcd is
2 and its complete two-row minor gcd is 103079215104. The value index
is exactly four, while the available norm-2 pair disappears and every
new nonzero contact has the displayed much larger norm.

These are finite, distinct-state prefixes of a convergent orbit, not an
infinite H1 source. The result refutes only the specified free-border
and index-only pricing shortcuts. A correction with additional value
precision and complete original-image content may still improve the
primitive price; the research construction explicitly does so.
