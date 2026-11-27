---
name: research/spine_potential/g1_tower_kill_l527/proportional_gap/hp_descent
desc: "Neighboring HP cofactors have an exact normal form; three tested rational descent repairs leave the cofinal output bound open."
tags: []
sources: []
created: 2026-10-28T03:45:00Z
updated: 2026-10-28T03:45:00Z
---

# research/spine_potential/g1_tower_kill_l527/proportional_gap/hp_descent

***

[[theory/g1_tower/L3692_proportional_gap_hp_cofactor_normal_form/_index|L3692]] proves the cofactor duality, exact field value and complete
coordinate-height bound. Its syzygy and projection counterexample prevent
using an input dimension count or a least field term as a projected escape
argument. The following tests concern only explicit selected recipes.

All these tests form the five rational descent equations from the actual
F coefficients, solve by signed 5-by-5 cofactors, evaluate the original-bank
pair, clear its complete rational denominator and divide its full integer gcd.
No LLL or bank digits are used to select the input. Bank digits are used only
to certify the final value at precision greater than twice the full height.
None of the searches claims a shortest multiplier in the full lattice.

### Six sparse inputs

For U of degree at most five, use the 120 inputs t^e v^j, 0<=e<20, 0<=j<=5.
Test 205 specified six-column patterns (consecutive columns, the E support,
one exponent across all six j, and paired exponents across three j). Take
m=max(2h+5,floor(7h/2)+5). The best **certified lower-margin** patterns give:

| h | m | primitive H | certified K | exact V | V-H |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 12 | 537 | 156 | 157 | -380 |
| 3 | 15 | 1050 | 255 | 258 | -792 |
| 4 | 19 | 1740 | 451 | 451 | -1289 |
| 6 | 26 | 3342 | 816 | 817 | -2525 |
| 8 | 33 | 5416 | 1279 | 1280 | -4136 |

The script checks the five exact equations for every retained nonzero
cofactor. It also encounters zero outputs at h=1, confirming that contact
input nonvanishing cannot be substituted for output nonvanishing.

### Align the leading field phases

A second repair adds 20 patterns choosing e_j so the least monomial of each
A_(v^j) has the same field residue after multiplication by t^e_j. This uses
the exact monomial leading term rather than a generic coefficient box.
At h=3 it improves the selected actual margin to -727 (H=985,V=258).
It does not improve the best certified pattern at h=2,4,6,8. At h=12,m=47,
the best certified pattern has H=10965,K=V=2485, margin -8480.

### Six-window Casoratian

A third repair uses six different cutoffs m+j*step, j=0..5, each with U=1,
and divides each field pair by its explicit monomial H_0. This aligns the
leading A term to 1 before taking the five-equation cofactor. It is not just a
rational rescaling of the preceding selected six columns. Steps 1,2,10 test
local windows and the same phase of the period-ten recurrence. At a=3:

| h | initial m | step | exact V | primitive H | V-H |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 16 | 1 | 505 | 1753 | -1248 |
| 3 | 16 | 10 | 695 | 4947 | -4252 |
| 4 | 20 | 1 | 708 | 2594 | -1886 |
| 6 | 28 | 1 | 1203 | 4693 | -3490 |
| 8 | 36 | 1 | 1815 | 7339 | -5524 |
| 8 | 36 | 10 | 2005 | 12937 | -10932 |

All 12 choices, including step 2, give negative actual margins. Larger
contact alone does not pay the cofactor price in these tests.

These are exact finite failures of these selected recipes, not proofs of
negative cofinal rates or an exhaustive test of multiplier cosets. The full
quotient/covering problem is still unknown. The evidence reconstructs the precise integer inputs, primitive outputs and
every displayed finite margin from the defining parameters.

## Consequence and next link

The rational uniform slope-ten model is covered by the published
[[../library/vaananen_wallisser_1989_tschakaloff_independence/satz|Väänänen–Wallisser SATZ]]
with l=2, sigma=0, p=2, q=3^10/2^13 and points q,8q. Its parameter
gamma=1-13/(10 log2 3) is below (5-sqrt(17))/4; the points have ratio
8, not a power of q. This supplies no theorem for algebraic q or the
rational projection of the actual period-ten tape.

The surviving question is a small nonzero original-bank output, with its
complete content and norm paid. [[theory/g1_tower/L3688_proportional_gap_reverse_exact_value/_index|L3688]] supplies exact nonvanishing
for the standard reverse contact family; [[theory/g1_tower/L3690_proportional_gap_reverse_adjacent_pair/_index|L3690]] supplies adjacent
independent projected outputs. Their ordinary height or pair size remains
open. Scalar field normalization cannot identify integral minima for free.

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The exact replay]] rebuilds all selected cofactor inputs; it proves neither
a shortest-input claim nor a negative cofinal rate for unrestricted descent.
