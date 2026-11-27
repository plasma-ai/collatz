---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/leastness_controls
desc: "Exact leastness and normalized-integrality distinctions for the half-target supplier, with opposite-conductor and local-selection witnesses."
tags: []
sources: []
created: 2026-10-27T15:35:48Z
updated: 2026-10-27T15:35:48Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/leastness_controls

***

The original target retains the complete ordinary unit S and U of one
closed source. Replacing either by a weaker condition produces testable
stronger suppliers. Their failures do not prove that the original joint
construction is impossible.

## What ordinary U cannot be replaced by

At a unit sign crossing, L2683 gives an odd integer u with
3u+1<2^H. Thus u is at most the largest odd integer b(H) below or equal
to floor((2^H-2)/3). For H=3,4,5 these bounds are 1,3,9.
The ordinary-S denominator-1753 source has crossing u=6235/1753>3 at
H=4, and the forcing-209 source has u=335/209>1 at H=3. They do not
pass this strengthened size relaxation, even though they pass cruder
real inequalities. Neither establishes that every consequence of unit
integrality has been exhausted.

[[theory/g0_cycles/L2688_least_source_rounded_u_relaxation/_index|L2688 supplies a sharper counterexample]]:
the prime-forcing-14753 source passes these rounded inequalities and
all-phase size bounds and is least among all non-fixed ordinary cycles,
but has no half target. Its full unit U still has denominator 14753.
It therefore refutes exactly the relaxed supplier, not the complete one.

A smaller comparison source has f=M=6283 and word

```text
(1,1,1,1,1,1,1,5,1,2,3,2,2,2), (t,a)=(7,12), D=1909.
```

Its unit S is (85,9,15,12,19,31,51), its normalized minimum is
8821/6283>1, and min abs(U)=8945/6283>1. The only half crossing
has H=4 and u=11089/6283<3. Both its full half cell of 462 words and
its 214 legal strip words are empty. There is no shorter forcing-coprime
cell. The forcing is composite, 61*103, so this does not establish
leastness among all ordinary cycles; shorter scaled cycles are possible.
The stronger prime-14753 example avoids that distinction.

The same exact leastness checker distinguishes the older controls:

| Forcing | Least non-fixed forcing-coprime period | Least non-fixed ordinary period | Least forcing-coprime rank (A-K,m) |
|---|---|---|---|
| 59 | yes | yes | no |
| 209 | yes | no | yes |
| 1753 | yes | yes | yes |
| 2777 | yes | yes | no |

Here m counts exponents greater than one. The forcing-209 exception
includes the scaled period-two cycle 19 -> 133 -> 19. The prime-1753
rank assertion also excludes scaled unit competitors by a complete
period bound derived from 3^K<2^(K+E), with excess E<=8. Period
leastness and rank leastness are not interchangeable. The prime-14753
example is used only for period leastness, with no rank claim.

## What ordinary S cannot be replaced by

If full unit U is ordinary, the reduced physical denominator f divides
D, so a denominator-preserving half target would satisfy G|N(q),
where G=D/f. At f=1 this specializes to the original target.
[[theory/g0_cycles/L2113_forcing_covariant_half_cell_descent/_index|L2113 already refutes the unrestricted denominator-preserving supplier]]:
its forcing-125 and forcing-251 sources have full integer unit U and
normalized minima 899/125>7 and 1445/251>5, respectively, but empty
whole half cells. They are not least-period sources. These are failures
at their actual forcing, not merely at the unit target modulus.

[[theory/g0_cycles/L2689_least_full_u_denominator_supplier/_index|L2689 refutes imposing leastness alone]]
with forcing 191, primitive period 24, full unit U, and an empty
(12,23) half cell. Its normalized minimum 47/191 is below one.
The two kinds of counterexample do not refute the intersection:

> Full unit U, global least non-fixed ordinary period, and normalized
> minimum greater than one together imply a denominator-preserving target.

This stronger-than-needed supplier remains unproved here. Bounded orbit
searches have not furnished an admitted counterexample, but their lack
of an admitted source is not a construction, an exhaustive absence result
or evidence of a conditional distribution. The original source's ordinary
unit S remains the main available hypothesis to use, not a dispensable
normalization.

## An occupied crossing-local obstruction

Even where a full-U target exists, it need not pass near the source
crossing endpoints. At forcing f=83 take

```text
e=(1,1,1,2,1,1,2,1,1,3,3,4,1,2),
(t,a)=(7,12), D=1909, M=6283, G=23.
```

The full unit U is integral. At its only half crossing, phase six,
the actual source endpoints are 1112 and 1195. There are exactly two
strip targets:

| q | N(q) | Phase-six target value |
|---|---:|---:|
| (1,1,1,0,0,0,2) | 12742 | 628 |
| (2,2,2,0,0,1,1,2) | 14444 | 782 |

Both are outside the endpoint interval. The least distance to an endpoint
is 330, greater than one forcing unit 83. Thus interlacing and a
one-forcing-unit neighborhood rule fail on an occupied source. Full
legal-word enumeration and literal replay certify completeness of these
two targets. This does not rule out an unrestricted source-wide
construction using several crossings or the joint unit input gate.

## Evidence and the exact remaining scope

The shared evidence owner retains the literal words and reconstructs all
source phases. It proves leastness with exact minimum-phase bounds or
complete denominator-cell exclusions; it never promotes an observed
shortest orbit from a bounded search to a global minimum. The prime-14753
half cell is checked by both positive compositions and strip words;
the larger forcing-191 half cell uses its complete minimum bound.

These controls isolate which missing premise matters. Fractional unit U
is present in the ordinary-S examples, fractional unit S in the full-U
examples, and global leastness or unit size is missing where indicated.
Both coordinates must belong to one actual positive ordinary unit source.
The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/periodic_correction|periodic carry reduction]]
expresses this as N_B in D*Z and leaves its compatible legal selection
open. None of these changed-forcing examples is a refutation of that
source-conditioned implication.
