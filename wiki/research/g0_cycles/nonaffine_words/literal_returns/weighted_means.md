---
name: research/g0_cycles/nonaffine_words/literal_returns/weighted_means
desc: "A source-selected multiplier-power mean cancels 186793 and changes primitive period 15 to 5, with controls and the open integer selector."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-28T00:00:56Z
---

# research/g0_cycles/nonaffine_words/literal_returns/weighted_means

***

The [[theory/g0_cycles/L2803_multiplier_power_returns/_index|integer-clearing
return theorem]] proves the map, inverse and finite weight bound. Its uniform
ordinary selection step remains open. The actual rational prime-removal
witness below demonstrates a mechanism outside the failed half-mean and
dyadic-pair classes.

## Normalization and dyadic weights

Native rounding by 1 at forcing d becomes rounding by 1/d after division by d.
Forcing 83 gives mean 402/83 in unit coordinates: unit offsets -1 and +1
return the original phases 319/83 and 485/83, whereas the successful native
seed 403 gives 403/83. These are different rules.

[[theory/g0_cycles/L2804_half_mean_conductor/_index|The half-mean law]] shows
that integer rounding cannot change the reduced odd denominator of a rational
pair mean. In particular it cannot remove 186793 from a (15,24) source of
denominator dividing 2428309 that retains that prime.

Arbitrary dyadic convex weights also fail on the particular source below.
Write its phases as N_i/b and N_j/b, and N_i-N_j=2^v u with u odd.
Every 2-adically integral convex dyadic mean is

    (N_j+t u)/b, 0<=t<=2^v.

Indeed, a weight c/2^h is integral at 2 exactly when v_2(c)+v>=h, and then
t=c*2^(v-h) is an integer in that interval; every displayed grid point is
attainable. Integer offsets change the numerator by a multiple of b. The
exact finite check of all 105 pairs, whose largest v is 12, finds no interior
grid point cancelling 186793. This covers all dyadic denominators on this
source, not every later source with different phase differences.

## Source-selected multiplier-power weight


For the retained source w=(1^12,2,3,7), put b=2428309=13p and
N_i=b X_i. For each pair and q=3^h, choose the least positive residue

    c = -q N_j (N_i-N_j)^(-1) modulo p,

when the inverse exists, and retain it only if c<q. This choice uses the
source and the prime being removed; no target word is supplied to the
selector. All possible such residues are absent for h<=8. There are 12,
41 and 104 candidates at h=9,10,11 respectively. Testing these literal
returns finds the following accepted candidate at h=11:

    i=12, j=14, q=177147, c=68746,
    X_12=2188171493/b, X_14=615954425/b,
    s=387591457/767637,  767637=13*3^10.

It has the ten transient phases

    387591457/767637, 48480917/255879, 24283105/85293,
    1519471/28431, 382237/9477, 96349/3159, 48701/1053,
    12263/351, 3095/117, 1567/39,

with exact exponents (3,1,4,2,2,1,2,2,1,2), followed by the cycle

    (395,599,905,341,259)/13,
    target word (1,1,3,2,1).

All five target phases are distinct, so this is a literal primitive period
change from 15 to 5. The target maximum is 905/13, below the source maximum
2188171493/b. Every transient also lies below that source maximum. Ten
transient states plus five cycle states equal K=15. The integer-output map
F uses eleven steps and lands at 599/13 in normalized coordinates; in the
native forcing-b coordinates it lands at the odd integer 599p, on the
entire integer target p*(395,599,905,341,259).

The denominator prime p is removed completely. The remaining factor 13
has not been removed, and no ordinary rational-to-integer target is claimed
for this rational source. The auxiliary factors of 3 vanish after ten
steps. This evades the half-mean and dyadic-pair controls through an actual
new denominator mechanism, not by treating a repeated word as smaller.

The source cut has (k,a,C_u)=(2,5,7), unequal to the complementary cut.
Its inverse simplifies to

    X_12=(5668704*s-758807)/3175481,
    3175481=17p.

Together with the listed transient inverse it recovers X_12 and the entire
source exactly. The factor p in the inverse denominator is intentional:
this is a source-conditioned inverse, not a map admitting arbitrary target
coordinates without a divisibility check. The native source and target
checks verify actual integer recovery, not just cancellation modulo p.

**Standing:** an explicit positive, literal, full-p-cancelling, primitive
rank-decreasing control construction is proved by exact rows. It establishes
a tested continuation outside the failed dyadic and half-mean classes.
It supplies no universal ordinary-source selection theorem.

## Controls and the ordinary selection gap

The minimal test h=1 with all interior weights c=1,...,m-1 was run on all
fourteen retained sources. Every accepted output has its full fixed-point
equation, primitive period, original rank and inverse checked. Examples are:

| Source | Exact outcome |
| --- | --- |
| 3x-1 through 5 and its negative unit reflection | No accepted output. The positive seeds 19/3 and 17/3 go respectively to 9, outside the maximum, and 1, trivial. |
| 3x-1 through 17 | Seed 71/3 gives 35,13,19,7,5,7; target period 2. The negative unit reflection gives the reflected return. |
| 5x+1 through 13 | Source pair 13,33 and weight 4/5 give seed 17, on the period-3 cycle (17,43,27), with smaller original maximum. |
| 5x+1 through 17 | No accepted output. |
| Forcing 5, larger period-3 control | Seed 23 lies on (23,37,29), with a smaller original maximum. The least control gives no accepted output. |
| Forcing 13, least nonconstant denominator-13 control | No h=1 accepted output. The excluded constant cycles remain explicit. |
| Forcing 59 | Same-period maximum reductions to cycles with maxima 571 and 559. |
| Forcing 83 | Seed 2875/3 gives 1479 then (565,889,1375,263,109,205,349), period 7. A second seed reaches the other retained period-7 cycle. |
| Forcing 295 | No h=1 accepted output within the maximum bound. |
| Native p source | Same-period maximum reductions at h=1; the displayed weighted witness gives the separate full-p cancellation and period reduction. |

The finite weight bound proved in L2803 was also used to finish the whole bounded
family on three least native controls, without an increasing cutoff.
For (5,7), and its negative reflection, every pair has v_3(delta)=0 and
K=2, so the bound permits no nonconstant K-state return at all. For the
5x+1 cycle (17,43,27), the bound gives 32 distinct reduced-weight candidates:
24 leave the maximum, 6 exceed K states, and 2 return trivially. For the
forcing-5 cycle (23,37,29), its 12 candidates split as 7,3,2 into those
same rejection classes. None is accepted. These are exact controls of this
bounded family, not barriers to other constructions or unbounded transients.

The uniform ordinary selection step was attacked through an initial-value
bound. Any nontrivial positive ordinary cycle has a phase x=1 modulo 4,
because otherwise every odd exponent is 1 and no positive cycle closes.
For any other phase y<=M, the h=1, c=1 candidate has integer image

    F=oddpart(x+2y+1) <= (3M+1)/4 < M.

Thus at least one strict first-image maximum contraction is guaranteed.
It does not give a nontrivial periodic return or bound its period. Even
within one actual ordinary integer trajectory, 53->5->1, the same rule
using x=53,y=5 gives seed 21 and then 1. Positivity, integer output and
initial contraction alone therefore fail to establish nontriviality. This
is not a counterexample with a nontrivial periodic source; using that full
source hypothesis is precisely what the missing step must accomplish.

Trying to force a chosen target word algebraically also leaves its
cancellation unsupplied. If h clearing steps with exponent word v end at
the target fixed point Y=C_f/D_f, then on an ordinary source

    2^sum(v) Y = c X_i+(3^h-c)X_j+C_v.

The right side is an integer, so D_f|C_f is already necessary, since
gcd(D_f,2)=1. This calculation gives exact acceptance equations, not a way
to deduce target cancellation or its word from D_source|C_source. It does
not rule out a simultaneous source-dependent choice of v,f,c.

The finite K-state selector is a sufficient possible supplier, whose uniform
ordinary coverage remains unknown. The
[[theory/g0_cycles/L2807_relaxed_return_cap/_index|18-state counterexample]]
shows that this cap omits a legitimate same-K maximum descent on the rational
control. The [[research/g0_cycles/nonaffine_words/literal_returns/word_inverse/weighted_controls|complete
prime-weight calculation]] specifies the scope of both families.

With arbitrary finite positive transients, the
[[theory/g0_cycles/L2805_weighted_inverse_range/_index|exact range theorem]]
constructs a weight and transient for every supplied positive ordinary odd
target. The missing source-dependent step is therefore to produce the
nontrivial lower-rank target itself, with its full ordinary cancellation, or
exclude the source. The modular p-selector supplies no analogous constraint
at denominator one. Neither range completeness nor integer clearing produces
a new target cycle.
