---
name: research/g0_cycles/shared_integer_values/cyclic_norms/failed_variants
desc: >-
  Exact witnesses separating positive matching, closure roots, nonvanishing, coefficient size and prime-power control.
tags: []
sources: []
created: 2026-10-27T12:01:00Z
updated: 2026-10-27T12:01:00Z
---

# research/g0_cycles/shared_integer_values/cyclic_norms/failed_variants

***

Each example blocks only the stated input. The whole positive
integer-cycle exclusion remains open.

| Proposed input | Exact failure | Consequence and tested repair |
| --- | --- | --- |
| Homogeneous zeros shorten a source value | They preserve its evaluation, including after the specified row and matching operations. | A new arithmetic inequality is needed; this is not a universal impossibility theorem about relations. |
| Clearing covariance prohibits every supplier | Slopes and zero supports persist but forcing and absolute gaps scale. | Unit-specific arithmetic remains available. [[theory/g0_cycles/L2484_finite_lap_denominator_equivalence/_index|L2484]] concerns unrestricted finite-lap existence, not a no-go theorem. |
| Unrestricted two-level choices avoid the denominator | (3,2,0) gives integer values (13,5,4), K=3,E=5; (3,1,1,3,0) gives (61,23,35,53,20). | Both have an invalid zero label. The component selector enforces positivity at every edge. |
| Norm divisibility identifies ideal membership | (3,2,1,2,2,1,1,1) has |Norm P|=D=1631 but N=47347=48 modulo D. | Its other-base norm is 69808240 and their gcd is one. Root identity is essential. |
| Two transversal residue conditions suffice | H=1+X^4+X^17 at K=3,E=5 has paired norm gcd five. | Its word (3,6,-4) has values (109,41,31/16); all-phase integrality and positive labels fail. |
| Rotating neutral norms adds odd information | Their odd parts are identical by homogeneous neutral transport. | The added binomial leaves an affine forcing term. |
| Primitivity makes the full neutral norm nonzero | The 36-state word in [[theory/g0_cycles/L2492_primitive_neutral_norm_nonvanishing/_index|L2492]] annihilates a primitive twelfth-root component. | [[theory/g0_cycles/L2487_cyclic_added_norm_consumer/_index|L2487]] is nonzero at every phase without selecting a component. |
| Each separate coprime pencil has exact content | Word (1,2,2,2,1) followed by eighteen twos has contents 11 and 121, true gcd 11. | Keep both anchors. |
| Changing bases removes all common ramification | Word (1,1,1,2,1,2,2,1,2,2,2,2,2,2,2) has both base contents 25, true gcd five. | Consecutive degrees give contents 25 and five, as [[theory/g0_cycles/L2486_consecutive_norm_pencil_content/_index|L2486]] proves generally. |
| A nonleading coefficient supplies a subunit odd core | The 17-state word in [[theory/g0_cycles/L2493_small_pencil_coefficient_supplier/_index|L2493]] has least nonleading odd coefficient 34406595953>D=5077565. | A controlled combination would need a new size argument; unrestricted Bezout only recovers the gcd. |
| Cyclic added norms equal the actual source gcd | The 19-state word in [[theory/g0_cycles/L2491_cyclic_norm_exact_gcd/_index|L2491]] has C_cyc=D/25 and true gcd D/125. | Its simple phase still has an extra factor five; derivative nonvanishing is weaker than valuation control. |
| A minimum condition is unnecessary | (1,3) has values (5/7,11/7), D=7 and odd norms 7,35. | It lies at E=2K and does not refute the minimum-three supplier. |

## Actual closure primes can still use different roots

Take

```text
(4,4,1,1,3,1,2,1,1,1,1,1,1,1,2,1,1,1,3,2,1,1).
K=22, E=35, D=2978678759, N=2306961138883,
gcd(D,N)=1, min y=70386708061/2978678759>3.
```

The two neutral resultants have gcd seven, although the simultaneous
root modulo seven is tau=5 and H(tau)=6. Their common factors with H
are X-2 for X^22-2 and X^4+5X^3+4X^2+6X+2 for X^35-3.
The roots are unrelated. Thus even gcd(D,R_2,R_3) need not equal
gcd(D,N). The smaller claim gcd(|R_2|,|R_3|)<D survives this example.
The added cyclic norm gcd is one on this same source.

## Complete adaptive-zero first tests

For each phase, take the shortest actual prefix whose value sum is
less than 2^(r-1). Enumerate subset values and keep one affine slope
representative per value. A collision contributes the difference from
that representative. Such differences generate all zero slopes; a
discarded representative differs by a recorded generator even after
later terms are added. The complete gcds are:

| Source | Prefix length at every phase | Zero-slope gcd |
| --- | ---: | ---: |
| (1,1,1,4) | 6 | 47 |
| 1^4 2^6 | 10 | 499 |
| Offset-five seventeen-state unit normalization | 13 | 5 |

These equal q in these three cases; no universal identity is inferred.
Some windows repeat phases, so this is not always an application of
L2187's r<=K formulation. Clearing the source preserves the zero
supports and slopes. It does not convert their normalized q into an
integer contradiction.

## Sparse coefficient repair and physical controls

A sparse alternative takes the gcd of the odd part of the first nonzero
coefficient in the original pencil and the odd constant term in the
added pencil. It avoids a zero original norm but loses cyclic transport.
On (1,2,1,2,3), D=269,N=319, its two numbers are 35 and 265, giving
an unrelated factor five. On the 36-state word the first nonzero
original coefficient is at index twelve. These examples are included
in the replay; the all-phase certificate is the live construction.

For physical integer rows m*y+c=2^e*y_next, form cP_j and
X^(K+1)-m*2^E. The physical cyclic gcds are:

| Actual source | D | Physical cyclic gcd |
| --- | ---: | ---: |
| 3x-1 through 5 | -1 | 1 |
| 3x-1 through 17 | -139 | 139 |
| 5x+1 through 13 | 3 | 3 |
| 5x+1 through 17 | 3 | 3 |
| Offset five, values 23,37,29 | 5 | 625 |
| Offset-five seventeen-cycle | 5077565 | 3873874664306640625 |
| Offset 59 through 217 | 295 | 12443257424095 |

Every displayed gcd is divisible by |D|. Signed sources have D<0;
changing the multiplier loses the literal three in the cover argument;
positive offsets scale P_j and its norm. The offset-47 clearing is
also checked, with physical values 65,121,205,331. The width-96,
modulus-12 same-value control remains in the affine transport evidence;
it supplies no new closed positive unit cycle for this construction.

The ordinary 27 transient has no return identity D*27=N for its open
prefix. The product-balanced label packet (2,1,1,2,1,1,2,3) has
D=1631,N=13015, whereas 65D=106015. Its actual rational closed source
starts at 13015/1631, so it cannot be joined at the proposed integer 65.
