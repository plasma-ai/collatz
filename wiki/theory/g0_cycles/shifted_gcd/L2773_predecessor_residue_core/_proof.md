---
name: theory/g0_cycles/shifted_gcd/L2773_predecessor_residue_core/_proof
title: "The predecessor residue core has infinite positive pasts"
desc: "Author-recorded proof of L2773."
tags: []
sources: []
created: "2026-10-27T23:55:44Z"
updated: 2026-10-28T00:02:01Z
---

# The predecessor residue core has infinite positive pasts

***

Solving one allowed row for its predecessor gives the minimal bases

    u=0 modulo 3: P(u)=2u/3,       exponent 1;
    u=2 modulo 3: P(u)=(16u-5)/3,  exponent 4.

There is no predecessor when u=1 modulo three. All other predecessors
are S^h(P(u)), h>=0, where S(v)=64v-15; the exponent increases by 6h.
This follows directly by solving the linear row and using
21S(v)-5=64(21v-5). The displayed bases are positive for their positive
ordinary input classes, and S preserves positivity.

Every image is 0 or 2 modulo three. Since S(v)=v modulo three, a cycle
value u must have its base P(u) also 0 or 2 modulo three. In the first
case this excludes u=6 modulo nine; in the second it excludes u=5 modulo
nine. Together with u!=1 modulo three this gives exactly A.

Conversely suppose u is in A and F(u)=w exists. The above characterization
of all predecessors of w shows that P(w)=u modulo three. Since u!=1
modulo three, w avoids both excluded residues, so w belongs to A. This
proves forward invariance without assuming u lies on a cycle.

Now let u belong to A. Its base P(u) is integral, positive and 0 or 2
modulo three. If P(u) is already in A, take it. Otherwise its residue
modulo nine is 6 or 5. Since S(v)=v+3 modulo nine, one sibling
enlargement moves these residues to 0 or 8, respectively. Thus u has a
positive allowed predecessor in A. The retained twelve-class modulo-27
cover verifies the affine inverse identity on every input class of A.

Further applications of S^3 preserve the residue modulo nine and make
the predecessor arbitrarily large, since S(v)>v for v>=1. Recursively
choose predecessors in A to obtain an infinite positive ordinary past.
The construction supplies no common upper bound. The relation
gcd(F(v),5)=gcd(v,5) also follows from the row modulo five, so coprimality
to five is preserved when imposed on these histories.

For a pair at S(5,8048), requiring both values in A forces u=8 modulo
nine; S(5,10472) forces u=2 modulo nine; S(5,11176) allows all four
residues. These conditions and the existence of positive pasts do not
force a cycle: the strengthened ordinary nonclosing witnesses of L2771
satisfy them throughout both finite paths.
