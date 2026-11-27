---
name: research/spine_potential/paid_excursion/overlapping_relations/square_wide
title: "What widening changes at the same original"
desc: "Complete source-image and projection factors explain the finite height reduction without claiming an asymptotic rate."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# What widening changes at the same original

***

The [[theory/spine_potential/paid_excursion/L12938_original_source_lattice_quotient/_index|lattice quotient identities]] compare the complete square and wider matrices on one original.
Write D0=d_h(A(h,h)), Dr=d_h(A(h,K)), Nr for the wider original-source
image generator, and N0 for the square generator. The exact examples include:

| original m | h,K | D0 | Dr | last-coordinate index | N0/16^h | Nr/16^h | square primitive height | wider witness height |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 27 | 5,8 | 9 | 3 | 3 | 5514 | 1 | 323385519 | 1059 |
| 27 | 6,9 | 27 | 9 | 3 | 276467 | 1 | 28252201173 | 17697 |
| 31 | 5,6 | 8 | 4 | 6 | 14 | 2 | 13798230 | 13635 |
| 31 | 5,9 | 8 | 1 | 72 | 14 | 1 | 13798230 | 1202 |
| 2^55-1 | 1,2 | 1 | 1 | 1 | 9147936743096320 | 571746046443520 | 1 | 1 |
| 2^55-1 | 12,13 | 8589934592 | 67108864 | 8320 | 520 | 2 | 1 | 1 |

All heights are exact integer infinity norms. The square height is the
primitive rank-one minimum. The wider numbers are checked upper witnesses;
neither a minimum nor exact attainment of a Euclidean lower bound is asserted.
The previously retained height-1082 vector at m27,h5,K8 remains a valid
witness. The height-1059 vector is a different retained finite combination.

The ratio of the two Euclidean source floors is exactly

    (N0/||pi0 X||)/(Nr/||pir X||)
      =(N0/Nr)*(||pir X||/||pi0 X||).

At m27,h5,K8 the source-image factor is 5514. It is not a discarded
coefficient content: the complete augmented determinant divisors are
16^5*5514*9 and 16^5*3, and division by their respective row determinant
divisors gives the two image generators. The projection factor is a separate
real geometric quantity. The covering radius controls how close a lattice
witness can get to the wider floor. One may not equate a displayed infinity
norm with this Euclidean floor or infer generic coprimality from these cases.

The same-source next square window has the image factor 276467 at h6,K9.
Its endpoint is shortcut time 4(h+K)=60, beyond the first coefficient dip
sigma(27)=59. The exact lattice identities remain valid there; this example
is not asserted to be a live survivor prefix. At h5,K8 the complete endpoint
is time 52. The long-source weighted continuation has endpoint time 352 at
h40,K48, below sigma(63728127)=376. Every use of a finite window must respect
this distinction; extending a relation beyond its original live horizon
does not support an asymptotic survivor claim.

The all-odd original retains its normal-index gap from leading Hankel size 2
to size 13. Its height-one directions still pay a large original source or
image quotient. The complete source-image, content, projection, normal-index
and endpoint checks are in
[[research/spine_potential/paid_excursion/overlapping_relations/evidence/_index|the retained finite arithmetic entry point]].
