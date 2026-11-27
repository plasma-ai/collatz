---
name: theory/models_computation/L5214_cyclic_gap_lattice/_proof
title: "Proof of L5214"
desc: "Source-relative seam variables are an integer translation of one cyclic affine system, whose Smith quotient is the odd output divisor."
tags: []
sources: []
created: 2026-10-27T13:30:00Z
updated: 2026-10-27T13:30:00Z
---

# Proof of L5214

***

Put d_i=Q_i n_(i+1)-A_i n_i-B_i, with cyclic indices. Substitution
of g_i=n_i-x_i gives the claimed translation, with an integer inverse.
Let K have -A_i at (i,i) and Q_i at (i,i+1), with contributions added
when r=1. Its determinant has absolute value abs(D).

For r>=2, deleting the last row and respectively the last or first column
gives, up to sign, the minors product_(i<r-1) A_i and
product_(i<r-1) Q_i. One is a power of the odd m, the other a power of 2,
so they are coprime. The gcd of all (r-1)-minors is therefore 1. The
Smith factors before the last are all 1, and the determinant gives the
last. For r=1 the assertion is immediate. Since the output is nonempty,
D is odd.

Composing the gap recurrences gives

    D g_0=C,
    C=sum_i (product_(j>i) A_j)(product_(j<i) Q_j) d_i
     =D n_0-B_out.

This proves the closure criterion. If its first output phase is integer,
every other phase has denominator a power of 2 by forward substitution.
By rotating the cyclic affine formula, that denominator also divides
the odd D. Thus every phase is integer, and the equations with odd m,s
force the prescribed parity. No positivity or height assertion follows
from this argument; each must be checked separately.

For the replacement formula write the actual source cycle as PUS, with U
mapping u to v, and write the edited word PVS. Then

    F_edited(n)-n=(A_S/Q_S)(F_V(u)-v).

Multiplication by Q_P Q_V Q_S gives residual A_S Q_P r_V, where
r_V=A_V u+B_V-Q_V v. Solving the edited fixed-point equation gives
the stated input. A positive-excess source and balanced replacement
leave at least one odd letter in the edited word, so D_new is coprime
to 6. Thus its integrality is exactly D_new dividing r_V.

If r_V=0, V maps the integer u to the integer v. The final numerator
divisibility by 2^(length V) forces every prefix to be integral: its
numerator is multiplied by an odd suffix multiplier and all later
contributions have the appropriate power of 2. Hence V is the literal
source orbit from u to v. Its length differs from U by a whole number
of primitive source periods. Both blocks have weight zero, whereas
the source period has nonzero weight, so that number is zero. Their
words agree. A nontrivial integral replacement therefore has
abs(r_V)>=abs(D_new).

These identities retain the source endpoints u,v and all chosen words.
They do not say that source dependence is mediated only by a common
divisor of the source and output type denominators.
