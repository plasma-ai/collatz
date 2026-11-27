---
name: theory/g0_cycles/L2555_ordinary_block_spread/_proof
desc: "A nonidentity permutation of distinct odd block boundaries reverses an ordered pair."
tags: []
sources: []
created: 2026-10-28T01:13:25Z
updated: 2026-10-28T01:13:25Z
---

# theory/g0_cycles/L2555_ordinary_block_spread/_proof

***

Put R=2^a and P=m^k. The distinct actual block boundaries X_s satisfy
R*X_(s+1)=P*X_s+b*C_s. Primitivity makes the boundaries distinct,
and their successor operation is a nonidentity cyclic permutation.
An increasing permutation of a finite ordered set is the identity.
Thus some X_i<X_j have X_(i+1)>X_(j+1).

Ordinary odd integers differ by at least two. Subtract the two block rows:

    b*(C_i-C_j)
      =R*(X_(i+1)-X_(j+1))+P*(X_j-X_i)
      >=2*(R+P).

The absolute spread bounds the left side from above, proving the
ordinary claim. For reduced denominator q, the phases have odd
numerators on the common grid q^(-1)Z, so each positive difference is
at least 2/q. This proves the rational version, including negative cycles.
The argument uses the permutation of one actual cycle; unrelated endpoints
or 2-adic data do not supply the ordered pair or its grid spacing.

At counts (3,5), the six positive words are 113,122,131,212,221,311.
Their numerators for m=3 are respectively 19,23,31,29,37,49.
Their entire spread is 30, whereas 2*(32+27)=118. Hence no primitive
ordinary unit-forcing cycle can concatenate d>=2 such blocks.

The ordinary offset-59 cycle with word 121|213 has block boundaries
(355,353) and numerators (29,31). It attains equality:
59*(31-29)=118. Thus a conclusion uniform in the forcing would be
false. The factor q likewise prevents treating the rational examples
as ordinary exclusions. The lemma also applies to 3x-1 and 5x+1
under their own m,b; it does not exclude their unrestricted cycles.
