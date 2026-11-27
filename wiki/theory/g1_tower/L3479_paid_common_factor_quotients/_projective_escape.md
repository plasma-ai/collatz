---
name: theory/g1_tower/L3479_paid_common_factor_quotients/_projective_escape
desc: Independent integral-image precision and full bank content reduce the binary integer-bank contradiction to a projected unit-class bound; exact finite witnesses pay every clearing.
tags: []
sources: []
created: 2026-10-28T10:21:22Z
updated: 2026-10-28T10:21:22Z
---

# theory/g1_tower/L3479_paid_common_factor_quotients/_projective_escape

***

Author derivation, not independent review. This applies the
[[theory/g1_tower/L3461_projective_source_quotient/_index|independent-precision and full-content bridge of L3461]]
to the exact binary source. It is a bypass of an unnecessarily strong
integral-coefficient lift requirement, not a proof of that requirement.

## 1. Keep the precision of the actual integral image

Use S_t, E_t and I_t=ev(S_t) from [whole-prefix saturation](_prefix_saturation.md). Every v=(q,p) in
I_t has an integral coefficient lift, so

    v_2(q H_2(1)-p)>=E_t.                              (WARRANT)

This is a statement about the same source and the same two evaluated
integers. It does not depend on which coefficient lift subsequently
represents them. No actual bank value or source residue is invented.

Let U=(Q,P) be any rational contact lift of v in the rational span of
S_t, and set S(U)=||Q||_1+||P||_1. Choose a positive integer mu clearing
its coordinates in an integral S_t basis. Then mu U belongs to S_t,
including every original prefix coefficient. At H_2(1)=-3rho the cleared
bank polynomial is

    F_mu(Z)=mu (3q Z+p).

The warranted valuation of its value at rho is E_t+v_2(mu), from
(WARRANT). It is not inferred merely from the generic coefficient
precision of mu U. Write d=gcd(3q,p)>0. The full coefficient content of
this bank polynomial is exactly g=mu d. After removing it,

    F_prim(Z)=(3q Z+p)/d,
    warranted precision = E_t-v_2(d),
    paid full coefficient norm = S(U)/d.

The exact precision-to-cost ratio is

    2^E_t odd(d)/S(U).                                (PAID)

In particular the clearing, including its even part, introduces no loss
relative to the base ratio 2^E_t/S(U). This does not identify U/d with an
integral polynomial pair. Only the primitive BANK polynomial is integral,
and its source precision is supplied independently by the original v.
The original full coefficient norm of mu U is mu S(U); that entire norm
and the full content mu d are both charged in (PAID).

If membership in the original termwise lattice L_t^* is desired, take
nu=3^max(g_j). Since mu U belongs to S_t, nu mu U belongs to L_t^*:
its dyadic weights were already present and nu restores every old
three-weight. Its full norm and bank content are nu mu S(U) and nu mu d.
Both are charged and nu is odd, so (PAID) and the primitive precision
are unchanged. The actual finite certificates verify these original
coefficient divisibilities too. Thus this projective consumer can be
realized by integral pairs in the original termwise lattice; it does
not require their unnormalized coefficients to be small.

This is exactly why the fixed integral-fiber dual obstructions and the
upper-tail condition TAIL do not exhaust usable coefficient families.
They remain valid statements about their original integer lifts.

## 2. A rational lift with a completely paid norm

Let B be an integral Q-row basis of S_t, V its evaluated row matrix,
G=BB^T and N=V^T G^(-1)V. When the evaluated image has rank two, the
rational coefficient row

    lambda = v N^(-1) V^T G^(-1)

gives Q=lambda B and P equal to the same linear combination of complete
prefixes. Its evaluation is v. Direct multiplication gives

    ||Q||_2^2 = v N^(-1) v^T,
    S(U) <= (5/4) sqrt(d_Q+1) sqrt(v N^(-1) v^T),

where d_Q=2n-t. The first identity is also the least Euclidean Q norm:
the displayed lift is orthogonal to the evaluation kernel, so adding a
kernel vector adds its squared norm. This proof uses rational matrix
identities, not an assumed integral closest-vector estimate.

All high-dimensional phase costs have thus been eliminated for the
full-content family. The remaining metric is the exact rank-two
projected metric in the [projected-lift argument](_projected_lifts.md). Its center is N_12/N_11,
not an unproved replacement by H_R(1).

## 3. The integer bank needs one prime-to-three class

The new exact image calculation proves that I_t contains a vector with
p not divisible by three, for r=n+1-2t>=2. This is a useful escape class:

    p not divisible by 3  =>  3q rho+p !=0

for every integer rho, before any size comparison. Its primitive bank
polynomial has the same property since d is then prime to three.

Let sigma_3(n,t) be the minimum of sqrt(v N^(-1) v^T) over v=(q,p) in
I_t with p not divisible by three. This is an actual-image minimum,
with the complete source and its original evaluations fixed.

It is computed exactly by the first two rows of a Gauss-reduced image
basis. If the first row has p a unit, it is the global shortest vector.
Otherwise the second row must have p a unit: both cannot be divisible
by three since I_t has a unit p. Every vector shorter than the second
successive minimum lies on the first row's line. The first row is a
primitive lattice vector, so all image vectors on that line are integer
multiples and have p divisible by three. Therefore the second row is
the shortest permitted vector in this case. Taking its negative exchanges
the two nonzero residues if a single residue is wanted.

A sufficient cofinal supplier for the original integer bank is now

    (5/4) sqrt(2n-t+1) sigma_3(n,t)
          <= 2^(E_t-omega_n),   omega_n -> infinity.    (IMAGE-ESCAPE)

Use the exact rational lift, its independently warranted precision, full
clearing and content, and the integer norm bound. The remaining factor
3rho+1 is fixed for the same original positive bank. Thus (IMAGE-ESCAPE)
would contradict that bank for sufficiently large n.

Two independent projected directions with this price are still sufficient
for any fixed rational bank. IMAGE-ESCAPE asks for only one direction,
with an integer-root exclusion already proved modulo three.

IMAGE-ESCAPE is sufficient, not necessary. It does not optimize the
[[theory/g1_tower/L3465_full_content_residue_minimum/_index|full-content layers of L3465]]. A row with raw p divisible by
three can also acquire a unit constant after its full bank content is
removed; the raw-unit minimum here is an explicitly defined subfamily.
Likewise the factor odd(d) in (PAID) is a possible additional gain, not
part of the conservative base bound in IMAGE-ESCAPE.

## 4. The first test includes every clearing and content cost

At n=10,t=2 on both retained tapes, the first Gauss image row has p=0
modulo three and the second is a unit. The second is therefore the exact
minimum sigma_3, not an arbitrary short candidate.

| Tape | p mod 3 | Rational full-norm upper exponent | Clearing bit length | v_2(clearing) | Primitive precision | Paid-norm upper exponent | Gain |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| zero | 2 | 27591 | 268766 | 7221 | 40646 | 27530 | 13116 |
| central | 1 | 27120 | 277959 | 7206 | 40658 | 27069 | 13589 |

The full bank contents have bit lengths 268827 and 278010. The smaller
base gains, not using the extra odd part of d, are 13112 and 13589.
Returning these pairs to the original termwise lattice uses further
odd clearings of bit lengths 34147 and 34179. The resulting original
full norm/content bit lengths are 330503/302973 and 339257/312188.
The paid ratios and primitive precisions are exactly unchanged.
All rows are reconstructed from the actual source. The code certifies
the original integral image witness, exact rational least-norm identity,
complete rational prefix, integral cleared coefficient combination,
evaluation identity, full content, precision loss and final paid ratio.

This is not a claim that those cleared integer coefficient pairs have
small unnormalized coefficients. Their very large clearing sizes are
explicitly retained. Nor is the displayed primitive precision inferred
from a finite tail sample: it follows from (WARRANT) for the same image
and the exact clearing identity.

## 5. The remaining gap and attempted completion

PROVED at author standing: the projective transfer, the unit-class
consumer, the exact two-row characterization of sigma_3, and the paid
finite witnesses. The retained L3461 mechanism has been applied rather
than silently assuming integral lift cost equals projected cost.

OPEN: a cofinal bound (IMAGE-ESCAPE), uniformly over the binary tape, for
t=floor(n/5) or a justified cofinal choice of t. Neither all-tape access
to the unit class nor its exact index supplies this price.

The obvious volume-plus-global-real-measure completion still fails.
The common source precision implies that the index of I_t is divisible
by 2^E_t. The new exact calculation gives its three-valuation as
b(n+2t-1). Hence

    det I_t >= 2^E_t 3^b(n+2t-1).

With projected covolume Delta=det(I_t)/(N_Q tau), proposed radius
R=2^(E_t-omega) and Y=Delta/R, necessarily

    tau Y >= 2^omega 3^b(n+2t-1)/sqrt(2n-t+1).

It again asks a fixed global irrationality measure to rule out an error
window growing exponentially in n^2. As proved in the [projected-lift argument](_projected_lifts.md), such a measure
does not supply the requisite lower bound; a constant with exponent
kappa<1 is contradicted by nearest-integer approximation. This is a
failure of that completion mechanism, not a rationality claim about H_R.

An image-restricted arithmetic estimate is therefore still required.
The exact three-primary part is now known. The remaining tasks concern
the other factors of the actual evaluated image and the position of its
short directions relative to the unit-p class. The positive-part kernel
bound TAIL remains an alternative sufficient condition for small integral
pairs, but is no longer a necessary intermediate input to this consumer.

The complete-plateau supplier and the selector for arbitrary actual H1
sources remain open and separate. The cyclic controls admit no spurious
escape: their image rank and bank relation are unchanged, and every
genuinely short primitive bank polynomial still vanishes at its bank.

The uniform actual-image estimate is an open mathematical input.
A larger finite census does not supply it. The mechanism could be completed
by an image-restricted estimate controlling the other primary factors and
the location of the shortest unit-p direction; no such estimate is proved.

Run the owning `evidence/main.py`. Its `util/projective_transfer.py` leg
reconstructs both sources, their integral image witnesses, rational lifts,
full clearings and bank contents. Cached reports are never inputs.
