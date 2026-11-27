---
name: theory/g2_divergence/L4887_bounded_lag_formal_carry_controls/controls
title: "Original-source prices and finite preparation controls"
desc: "A post-bit valuation record, two actual unequal windows, and exact bounded preparation exclusions, with their ordinary and formal scopes separated."
tags: []
sources: []
created: 2026-10-28T05:50:00Z
updated: 2026-10-28T05:50:00Z
---

# Original-source prices and finite preparation controls

***

All assertions here have author standing. The finite controls do not
assert an ordinary divergent orbit, an H1 companion, or an eventual
bound for a least bad source. Pair clock t means X_t=T^(t+1)n and
Y_t=T^t((n-1)/2), with the carry convention of L4887.

## A valuation record after the last source bit

For the single ordinary source n=17023, h=8511, clock 23 has

    X=131041, Y=43685, a=1, c=-16,
    v2(c)=4, max_(t<23,c_t!=0) v2(c_t)=3,
    D_X(23)=4, D_Y(23)=31.

The original has 15 binary digits. Thus a new carry-valuation record
does not require a new nonzero source bit. At clock 27 the same source
has X=73711,Y=8191,a=2,c=-16; Y then takes thirteen consecutive
odd steps. Carry stays negative and nonzero through clock 40, where
(a,c)=(-2,-324). The displayed prefix has |a|<=3 and every
input value through that run is at least n.

Both complete ordinary futures reach the 1,2 cycle. The checker
computes full envelopes backwards with D(1)=3,D(2)=1. In particular
D_Y(23)=3*13-2*4 is a complete-future assertion, not a finite-window
proxy. This disproves the local fresh-bit charge from the displayed
data. It does not disprove an amortized estimate using the whole fixed
n together with additional divergent-H1 hypotheses.

## What a negative-band preparation must pay

For -5<=a<=-3 and c<0 put C=-c/3^(-a). The normalized recurrence
implies

    C_next <= (3/2)C+1/54,
    C_next+1/27 <= (3/2)(C+1/27).                 (1)

The only positive additive term for C is an output-even/input-odd
step, at most 3^a_next/2<=1/54. Reaching normalized height C_*
from C_0 therefore needs at least

    log_(3/2)((C_*+1/27)/(C_0+1/27))             (2)

clocks if the ratio exceeds one. This bound retains the entire entry
carry, including its odd unit. It depends on the starting carry;
it is not yet a finite resource attached to the original n.

Suppose Y has d odd steps, starting at a=-3, while X has exactly
two even steps in positions i<j. Direct composition gives

    2^d c_end/3^d
      =c_start+27[(2/3)^i+3(2/3)^j].             (3)

The starting carry must lie in the residue class

    c_start = -27[(2/3)^i+3(2/3)^j] mod 2^d,     (4)

where the odd rational denominator is inverted modulo 2^d. It
must also be strictly below the rational right side of (4) to keep
the final carry negative. These two conditions force the prescribed
intermediate parities. Nonnegative carry is forward invariant in this
negative band, so negative final carry then gives negativity throughout.
For one interruption starting at a, the term is 3^(-a)(2/3)^i.

Arbitrary integral entries still need not be reachable from the
original lock. After Y has taken an odd step, it is a ternary unit;
all subsequent halvings preserve that fact. At negative lag,

    c=-(Y+1) mod 3 in {0,1}.                    (5)

For example, minimizing |c_start| over the two-interruption residues
with each input odd run at most floor(d/2) gives 160,1216,492736
at d=12,18,24 before imposing (5). Their negatives are all 2 mod3
and cannot be actual post-odd entries. With (5), the minima become
176,1824,591872. These minima are finite enumeration results,
not an asymptotic height estimate or a reachability theorem.

At d=256 the unconstrained minimum has 245 binary digits and
v2(c)=128. Bound (2), from C_0=1000, requires more than 392
clocks to reach that height. This finite example shows why recording
only the entry valuation loses a substantial odd-unit cost; it implies
no uniform asymptotic preparation inequality.

## Two preparations and their original price

The output word

    00111111111111111101110

sends (1,0) to (-3,-176). Appending twelve ones reaches
(-5,-21870). The next output preparation

    001010111011110101010100

has length 24 and reaches (-3,-1824). Eighteen more ones reach
(-5,-2690010), and one further one reaches (-5,-4035015).
One common initial odd step leaves the initial lock fixed and pays
the displayed input floor. The least ordinary sources for the two
prefixes ending after twelve and eighteen odd steps are respectively

    n_12=74630299643,                         36 pair clocks,
    n_18=590938707794285061734395,            78 pair clocks.

Their full words are retained in the evidence assets. Their relation is

    n_18-n_12=4299644990491*2^37.                 (6)

The actual output from n_12 disagrees with the proposed second
preparation already at clock 36. Thus extending a controllable prefix
does not preserve its least ordinary original. On the other hand,
n_18 itself realizes both windows on one actual orbit; their
existence is not denied by the source price in (6).

## Exact finite preparation exclusions

Start instead at the post-eighteen state (-5,-2690010). Restrict
the entire preparation and ensuing Y-odd run to c<0 and
a in {-5,-4,-3}. Require each X-odd run within the target burst
to have length at most floor(d/2). This permits every possible
one- or two-interruption pattern in this band and every integer
lift of its entry residue. The exact searches give:

| Target length d | Preparation allowance | Forward states | Backward cylinders | Result |
| --- | --- | --- | --- | --- |
| 24 | 36 | 131353 through depth 30 | 154863 at depth 6 | none |
| 32 | 48 | 788060 through depth 41 | 839512 at depth 7 | none |

These are complete finite exclusions for this start state. They say
nothing about arbitrary starting carry heights or infinitely many
preparations on another source.

The finite abstraction covers all integer lifts as follows. A target
burst is a cylinder (a,r mod 2^d) with a strict upper threshold
theta on its integer carry, as in (4). Reverse a transition
c_next=(D c+J)/2, where D is 1 or 3. The predecessor cylinder is

    r_prev=(2r-J)D^(-1) mod 2^(d+1),
    theta_prev=(2theta-J)/D.                     (7)

The residue guarantees the needed parity. Among duplicate cylinders
keep the largest threshold, which represents the union of their
permitted integer entries. Formula (7) is monotone in that threshold,
so this dominance persists under further reversal. Exact forward
integer states are matched against these cylinders and thresholds.
Earliest visits suffice: deleting a repeated-state loop only shortens
a preparation. Paths shorter than the backward depth are checked
directly. A negative endpoint prevents any intermediate nonnegative
carry in the band. The checker fails if its state cap prevents full
coverage; neither exclusion uses a capped search.

The shorter target d=19, starting after the twelve-window at
(-5,-21870), has a preparation of length 24. This successful control
is also replayed. The failed d=24,32 preparations therefore cannot
be generalized to a blanket inability to rebuild depth.

## One actual source and a ternary-unit coefficient difference

The same n_18 has complete Y-odd runs of lengths 12 and 19 at
pair clocks 24 and 60. Their X-even positions are (4,9) and (5,14).
Both start at lag -3 and end at -5, with carry boundaries

    -176 -> -21870,       -1824 -> -4035015.

The input floor holds through clock 79. Both complete futures converge;
at clock 36, D_X=D_Y=9. These runs do not establish H1.

The complete original input odd counts at the entries are 17 and 42;
the companion counts are 20 and 45. The intervening 36 clocks
have 25 odd steps on each track. Thus

    lambda=3^25/2^36=847288609443/68719476736,
    c_60=lambda c_24+1486154355969/4294967296,
    c_60-c_24=-1648.                              (8)

Subtracting (3) for the two actual windows gives

    2^19*(-4035015)/3^19 - 2^12*(-21870)/3^12
      = -1648+226336/59049-1808/243
      = -97525760/59049 != 0.                     (9)

Although 2^19-2^12=520192 is a ternary unit, it removes none
of the unequal original-prefix multipliers or boundary terms.
These are odd-run windows; L4280 instead varies a screened zero
gap with fixed one counts. Equation (9) tests the shortcut of
discarding the boundary, not the actual two-gap hypothesis of L4280.

## Near-cycle and loop controls

For any ordinary segment, its plus-coordinate numerator satisfies

    Cplus(w)=2^S Z_end-3^s Z_start=3^s tau_start^(end).

The floor Z_end>=Z_start gives a lower bound
Cplus(w)>=(2^S-3^s)Z_start. It supplies no upper potential bound.
The evidence constructs finite words from tokens 110 and 10, choosing
110 at time t when P_t<max((64+t)^2/64^2,4/3), and 10 otherwise.
At horizons 256,512,1024,2048 it reconstructs positive ordinary
sources of bit lengths 256,512,1024,2047, checks the displayed floor,
distinct values, and exact numerator identity. The minimum finite
potential on [H/4,H/2) is respectively about 11.1178,19.8039,
34.4594,65.5820. These varying originals supply no infinite
ordinary source and do not refute a source-dependent eventual bound.

The output words A=000111010000 and B=1 return (1,0) to itself;
A forces input 010000000111 and stays within |a|<=2. The
prefix-free pair A,BA therefore yields uncountably many bounded-lag
2-adic words. They never reach (0,0). This exact loop argument
does not infer a numerical Hausdorff dimension from finite path counts
and does not give divergent ordinary orbits.

For the initial band |a|<=1, ones keep (1,0) fixed. The first
zero gives (1,-1); the next one reaches (0,0), while the next
zero reaches (2,-6). Thus the only infinite nonmerging path from
this initial lock remaining in that band is all ones. No assertion
about an eventually narrow tail from another state follows.

Native 3x-1 uses x-1, and its analogue of (5) is c=1-Y mod3
in {0,2}; the cycle 5,7,10 remains a control. The elementary unit
guard, the finite searches and the affine subtraction give no cycle
exclusion and no conclusion of convergence for 5x+1.
