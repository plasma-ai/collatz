---
name: theory/spine_potential/paid_excursion/L9021_native_gadget_inheritance_barrier/_proof
desc: "Author proof of L9021 with complete native admission and scope."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/paid_excursion/L9021_native_gadget_inheritance_barrier/_proof

***

Here A and B denote parity words; A(z) with an argument denotes the
ancestor count. Full affine composition gives

    F_ABA(x)=(81x+73)/32=F_111100(2x+1),
    F_AABB(x)=(729x+745)/256=F_111110010(2x+1).

Both alternative words have every proper suffix coefficient below one
and their total coefficient above one. Their endpoint cylinders admit
the same endpoints as the corresponding left words. Equivalently,
substituting each left input residue modulo 32 or 256 gives the exact
right input residue modulo 64 or 512. Thus these are literal positive
side parents, with full carries, not just identities on rational maps.

For r>=1 the states

    12*8^(r-j)*9^j-5,       0<=j<=r,

form a literal B^r path. Its endpoint n_r=12*9^r-5 is 7 modulo 32
and admits ABA. The path is strictly increasing and primitive at
each edge, so D(n_r)>=r and A(n_r)>=r+1. But

    J(n_r)=24*9^r-9=0 mod 3.

A positive multiple of three cannot have a primitive predecessor.
To see this directly, invert a prospective primitive word from its
endpoint. Any trailing even inverses keep the state divisible by
three; the first odd inverse requires state 2 modulo 3 and is
impossible. Every expanding word has an odd step. Hence A(J(n_r))=1.
This refutes the proposed uniform positive fraction for every c>0.

At r=1 the native paths are

    91 --B--> 103 --A--> 155 --B--> 175 --A--> 263,
    207 --111100--> 263.

The obstruction can also be seen in the affine maps: J commutes with
A but J F_B-F_B J=1/2. A general affine map a x+c commuting with
both letters must have c=a-1=5(a-1), hence must be the identity.
This last calculation restricts unchanged affine transport only.

The counterfamily has a long paid B repetition. It does not refute
an ancestry estimate conditional on small repetition and source-match
payments. The mixed supplier remains open, as does every assertion
here concerning full L529. Native five does not have these same
affine gadgets; native negative states do not have the positive
triangular ancestry graph used in the argument.
