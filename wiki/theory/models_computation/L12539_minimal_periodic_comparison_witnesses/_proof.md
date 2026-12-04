---
name: theory/models_computation/L12539_minimal_periodic_comparison_witnesses/_proof
desc: "Two complete D=13 sources have shortest comparisons of lengths 33 and 50, with explicit literal even residuals."
tags: []
sources: []
created: 2026-10-29T15:45:00Z
updated: 2026-10-29T15:45:00Z
---

# theory/models_computation/L12539_minimal_periodic_comparison_witnesses/_proof

***

[[theory/models_computation/L12538_periodic_comparison_inverse_transfer/_index|L12538 supplies the complete inverse catalogue and literal compiler]].

For w=(1,1,1,2,3), retain D=13 and
rho=(227,347,527,797,601). The comparison word is

    u=111001100100110101110110011010111.

It has n=33,k=20, D_u=5103150191, r_u=89108853337 and

    D_u*227-13*r_u=-24, c=3, R=-3/13.

The actual three-step row is 8x_3=27x_0+19. Taking the native unit
U=-3x_0+2x_1, the literal odd vector is

    (34053713764,-22277213320,0,-3,0),

with image -3/13 and mass 56330927087. Subtract it from U to obtain

    v=(-34053713767,22277213322,0,3,0),
    v.a=16/13,
    mass=56330927092, height=34053713767, support=3.

For w=(1,1,1,3,2), retain D=13 and
rho=(259,395,599,905,341). The comparison word is

    u=11110011011101001110100111001110011110010010111101.

It has n=50,k=31, D_u=508226510558677, r_u=10125435864207419 and

    D_u*259-13*r_u=896, c=7, R=7/13.

The actual full source row is 256x_0=243x_0+259. With the same-position
unit, an odd vector is

    (241285422681243,-158209935378334,0,0,0),

of image 7/13 and mass 399495358059577. Its unit complement is

    v=(-241285422681246,158209935378336,0,0,0),
    v.a=6/13,
    mass=399495358059582, height=241285422681246, support=2.

These are explicit finite costs, not optimality results. The short source
already has cheaper non-PPR residuals. They show that a bounded comparison search can miss certificates
from other length and weight classes.
## Minimality and replay

For each source, the retained exact inverse catalogue is empty at every
positive length below the displayed first length, across all five odd
rotations, all weights, and all reduced mismatch depths. The evidence
recomputes these complete finite exclusions without floating screening or
cached nonexistence output. Each source coordinate exceeds one, so an
all-zero comparison cannot be small. Any shorter nonreduced hit would
shorten by deleting source prefixes to a reduced hit, also excluded.
Short words whose agreement exceeds A are explicitly tested. This proves
the stated minimality from the finite exact catalogues.

The stored inputs contain complete source words, comparison bit strings,
original numerators and literal vectors. Independent rational affine
composition checks each comparison's entire periodic parity orbit and
first mismatch; literal evaluation checks parity, mass, height and support.
This is author checking, not independent mathematical verification.

The minimum native positive coordinate or maximal-block quotient and the
minimum binary-normalized pair difference on these sources are 15/13
and 17/13 respectively. Thus both restricted families fail on the same
sources where the longer comparisons succeed. These are finite results,
not uniform failures of all nonzero-certified constructions.

On w=(1,2,2), x_0=23/5 and x_2=29/5 give normalized pair difference
3/5. Using the other rotation's full comparison denominator multiplies
that value by five and gives 3. The pair and periodic-comparison
constructions differ. Further calibrations give -3/5 from comparison 1
on w=(1,1,3), and 1/5 from comparison 10 at rotation one on w=(1,2,2).
