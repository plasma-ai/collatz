---
name: research/g0_cycles/nonaffine_words/source_constraints/seed_repairs
desc: "Exact centered-map failures, a long-return gap descent, and a full-conductor carry-surgery repair with its ordinary obstruction."
tags: []
sources: []
created: 2026-10-28T23:34:10Z
updated: 2026-10-28T23:34:10Z
---

# research/g0_cycles/nonaffine_words/source_constraints/seed_repairs

***

## Centered odd-part rows and actual returns

### Distance from one — exact rows, false direct closure

For an ordinary odd x>1 write x=1+2^h z with z odd and set F(x)=z.
This is positive, integral and strictly smaller than x; the decorated
inverse is x=1+2^h z. For the actual next odd phase y:

| State | Exact relation |
|---|---|
| h=1 | F(y)=oddpart(3z+1) |
| h>=3 | y=1+3*2^(h-2)z, hence F(y)=3z |
| h=2 | y=oddpart(3z+1), hence F(y)=F(oddpart(3z+1)) |

Substitution proves the rows, checked on every odd x from 3 through
19999, using the diagnostic extension F(1)=0 outside a nontrivial
cycle. They are not all ordinary target edges. At the ordinary edge
13->5 the images are 3 and 1, but 3->5. At 9->7 the images are
1 and 3, whereas 1 stays fixed. Direct target closure is therefore
false. For h=2 the smaller seed merely coalesces with the original
cycle after one step; its eventual actual cycle rank does not fall.

Grouping the homogeneous rows does not restore unit forcing. From
h=2r+1, r exponent-2 source steps and one exponent-1 step give
the grouped numerator 3^(r+1)z+1. Replacing it with r+1 ordinary
target steps needs their positive carry, which is not 1 for r>=1.
No such carry repair was supplied.

### Offset repair — exact finite failure

Test oddpart(x-c), c in {-1,1,3,5,21}, at every eligible phase, then
follow the literal target orbit. On native numerator n and forcing q
the seed is oddpart(n-cq), retaining the entire denominator q.

On the original prime source all 72 eligible seeds close within 5000
steps; 32 give rank descents. On the old four-anchor terminal f0 all
73 seeds close and none lowers the rank. The 3x+5 control has 11
eligible seeds, all closing without an accepted nonconstant rank drop.
These are exact closed-return results in the shared checker's `literal_seed_repairs`, not mere
failure to return by a cap. Negative unit, positive 3x-1 and 5x+1
controls are literal tests there too: image sets either fail closure or
can collapse to a constant. No exclusion transfers unchanged to them.

### Gap repair — a new descent, followed through its new terminal

Use every positive phase difference, stripping powers of 2 and 3:

    G_ij=abs(x_i-x_j)/(2^v2(x_i-x_j) 3^v3(x_i-x_j)).

For ordinary integer phases this is a positive odd integer below the
source maximum. That still does not guarantee closure. The exact
native controls are followed in `evidence/util/smooth_gaps.py`.

For f0=(1,1,1,1,1,3,2,1,2,1,2,1,2,1,4), q0=2428309, the seed

    (x_8-x_0)/2 = 34788641/q0

has an 817-step transient and then a primitive period-15 cycle of
maximum 192151025/q0, below 224001521/q0. The winning seed has
v3=0: the gain is from admitting its actual long return, not from
division by 3. Neither the period nor the factor p=186793 changes;
L2392 is respected.

The new canonical word is

    f1=(1,1,1,1,3,2,1,2,1,2,1,2,1,2,3).

`evidence/util/gap_chain.py` continues from f0 to f1 and tests all 105 gap seeds
again. All close within 5000 steps; none reaches a nonconstant target
below f1 in the original rank. Alpha's 45 and native-5's three gap
seeds likewise all close without an accepted rank decrease.

This terminal is not globally least at its forcing. The primitive word

    (2,1,1,2,2,1,2,1,2,2,1,2,1,2,2)

has the same full conductor q0 and smaller maximum 110335157/q0.
Its complete literal verification is in the shared checker's `literal_seed_repairs`.
Thus selection by the tested seeds fails even though a lower native
target exists. Longer waiting on those particular 105 seeds cannot
help: their eventual cycles are all known.


## Carry surgery passes the gap terminal

At forcing q0=2428309, start from f1 and transfer one clock unit
between two exponent positions, checking the entire resulting fixed
point at the same forcing. The determinant in this count cell equals q0,
so g=D/gcd(D,q0)=1 and every candidate has full native admission.
Choosing the least resulting original rank gives the exact chain of
integer maxima

    192151025 -> 130479893 -> 115324085 -> 109352117 -> 104043701.

The first four actual periods are 15 and the last is 5. The final word
is (1,2,1,2,2), with full native conductor 13 and normalized maximum
557/13. The length-15 presentation is three repeats; the checker uses
the actual period 5. The full factor 186793 cancels. The recorded donor
and recipient positions reverse each word edit, and all phases are
reconstructed from the fixed-point formula. This operation lies outside
[[theory/g0_cycles/L2392_dyadic_pair_conductor_obstruction/_index|L2392's bounded dyadic-pair class]].

The native success is not an ordinary constructor. Under the explicit
logarithmic input, [[theory/g0_cycles/L2823_ordinary_transfer_isolation/_index|L2823]]
excludes every such two-position transfer on a hypothetical ordinary
nontrivial source. Its forcing-125 control has no admitted transfer of
any allowed size, no matching pair in the specified class of disjoint
intervals with unit shifts, and no different target anywhere in its complete
(74,118) count cell. A change of counts is necessary for that source.

The 5x+1 cycle through 13 has no admitted single-unit transfer but
does admit (1,1,5)->(1,3,3), transferring two units and decreasing
maximum 83 to 43. The retained forcing-4759 control has g=329 and an
admitted one-unit transfer decreasing 71219 to 49835. Positive 3x-1,
negative unit and changed-forcing cycles remain literal controls; none
is excluded by an assertion of universal noncollapse or closure.

These finite terminals are fully followed to their eventual cycles;
waiting longer on those same seeds cannot change the classification.
Unknown ordinary coverage requires a different source-conditioned
selection rule or an exclusion using full ordinary admission.
