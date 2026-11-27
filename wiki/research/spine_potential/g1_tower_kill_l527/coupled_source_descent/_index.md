---
name: research/spine_potential/g1_tower_kill_l527/coupled_source_descent
desc: Whole-source descent through coupled parity words, exact same-clock minima, an integral different-clock family, and the remaining source-selection gap.
tags: []
sources: []
created: 2026-10-27T14:40:00Z
updated: 2026-10-28T09:37:48Z
---

# research/spine_potential/g1_tower_kill_l527/coupled_source_descent

[[research/spine_potential/g1_tower_kill_l527/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/evidence/_index|evidence/]]: Exact original-source words, complete inverse fibers, finite different-clock controls and rational-conductor transport tests.

[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/_index|multiwindow_transport/]]: Complete original-head and rational-bank transport retain the conductor, offset and ordinary price; the cofinal H1 head supplier remains open.

[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/_index|occupied_source/]]: Deferred rational references, checkpoint pins and full source-margin tests retain the pointwise H1 admission gap.

***

## The whole-source descent argument

The target is the exclusion in
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]]: no divergent
positive shortcut-T orbit has depths v2(x_t+1) tending to infinity
along all sufficiently late present-dominated times. Here t is
present-dominated when `3d_t-2t=max_(u>=t)(3d_u-2u)`, with an
attained maximum. Tending is not replaced by unboundedness.

Assume such sources exist and choose the least positive integer n.
Any smaller positive integer sharing any future state with n also has
the property: deleting finite prefixes and shifting time changes every
remaining score by the same constant. Thus the complete descent sketch is:

1. Fix the least original positive integer source n.
2. Construct a legal competing integer parity word at some future state
   of n, with positive source u<n. [GAP 1]
3. The shared tail transfers divergence and the entire tending-pd
   property to u, contradicting minimality.

The complete step 2 on hypothetical H1 sources is equivalent to L527
by this contradiction and converse vacuity. No strictly weaker keystone
is claimed. The proposed tool is a growing, completely integral
changed-clock parity-word construction, retaining its original source.

The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/_index|occupied-source continuation]]
keeps all bank types and rational references while the actual inverse
head stays integral. It records exact fixed-bank and padding losses,
the deferred denominator formula, the full source-margin block repair,
and the limits of checkpoint pins and logarithmic height estimates.
The pointwise H1 source supplier remains open.

## Original-prefix payment and local repairs

In y=x+1 coordinates a word w of length t and odd count s has row
`2^t y_t=3^s Y+C(w)`: an odd letter multiplies C by three and
an even at position j adds 2^j. A word w' of length t' and odd
count s' reaches the same endpoint if

```text
Y'=[2^(t'-t)*(3^s Y+C(w))-C(w')]/3^s'.
```

An integer Y'>=2 with that endpoint satisfies the word's unique
parity congruence; its successive states are then actual positive
integers. Rational row solutions alone are insufficient.

Two distinct original integer sources n,u first differ in parity at
`v2(n-u)`. Before that clock their state difference is their source
difference times a power of three divided by a power of two. Thus any
descent 0<u<n must change a letter before an unchanged prefix of
length L with 2^L>=n. A modification at a late bank is not enough.
Similarly, backwards from a reduced denominator 3^r, r>0, the two
inverse maps 2x and (2x-1)/3 have denominators 3^r and 3^(r+1).
Earlier letters cannot repair a ternary denominator already introduced
by an illegal reverse step; the word must change before that step.

There is a successful completely paid adjacent surgery. For odd n>1,
write n=2^d m-1 with m odd and x=3^d m-1. If 4 divides x,
then n has word 1^d00 and n-1 has word 0 1^(d-1)01. After
d steps n-1 is at `(x-2)/3`, which is two modulo four; both
words reach x/4 at clock d+2. A least positive H1 source must
therefore be odd and its first maximal odd run must be followed by
exactly one even step. Applying this surgery to a later state need
not descend the original n.

For an initial 1^d0 1^e, the source n-1 instead reaches the second
odd bank M at clock d+1+e, while n reaches 3^e M-1. The
[[theory/g1_tower/L3880_two_run_inverse_minimum/_proof|three-companion
calculation]] pays all words and clocks. At d>=3,e>=2 it proves
[[theory/g1_tower/L3880_two_run_inverse_minimum/_index|the entire
same-clock inverse fiber has minimum n]] at the next endpoint. Thus
more complicated prefix changes at that same endpoint and clock cannot
repair this case.

Different clocks escape the restriction on an explicit family:
[[theory/g1_tower/L3881_asynchronous_source_contraction/_index|L3881]]
gives `n_R=159+2^12*3^23 R`, `u_R=27+2^46 R`, a common
future at clocks 12 and 46, and u_R<n_R although u_R is not a
predecessor of n_R. Its single source congruence class and fixed
depths five and five do not supply the missing whole-H1 selection.

Nor can one infer an automatic different-clock descent from every local
two-run block. Source 871 has word `11101111110`, d=3,e=6,
and endpoint 8383 at clock eleven. The
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/evidence/_index|finite
complete trajectory check]] iterates every source 1 through 870 to
its first repeated state; all reach {1,2}, none reaches 8383.
This is an exact finite obstruction at that endpoint, not a statement
about later endpoints or an H1 counterexample. Source 27 similarly
reaches 242 at clock eight while source 26 reaches the bank one.

## Rational-conductor repair and its failed single-window condition

For the strict one-even bank recurrence `3^d M=2^(e+1)N-1`,
the integer M shares e+1 parities with -1/3^d. If ell_d is
the first integral time of that rational orbit, and its integer is b_d,
[[theory/g1_tower/L3882_rational_bank_conductor/_index|the exact
conductor law]] gives, only when ell_d<=e+1,

```text
T^ell_d(M)=b_d+2^(e+1-ell_d)N.
```

For d>=2 its offset b_d is positive. For every odd d>=3,
ell_d>d+2. Consequently neither clearance nor removal of the
offset can be silently assumed.

A formal control has successive odd depths d_j=j+3, j>=0, with
every even gap one. At consecutive anchors c_j the score increments
are `3-2(d_j+1)<0`. Later anchor scores tend to minus infinity,
so future score maxima are attained. Within run j, a remaining depth
h is pd exactly when `5h>=3d_(j+1)-2`: the next anchor has the
largest later competing score. Hence all sufficiently late pd depths
tend to infinity. Any fixed number of depths is o(total time), and
individual windows are short. But e=d+1 makes the available precision
d+2, which is less than ell_d at every odd d. No positive integer
realizer of this infinite word is asserted.

The exact examples `(d,ell_d,b_d)=(3,6,1),(5,14,1),(7,11,6),
(9,19,3),(21,43,3),(51,110,10)` illustrate both the delay and
the surviving offset. Even a sufficiently long individual window
does not remove the offset or supply an H1-preserving smaller source.

## Controls, standing and remaining gap

All all-order results are author-recorded. The finite evidence supplies
only its declared integer examples and exhaustive finite source ranges;
it does not prove any infinite H1 realization. Neither this sketch nor
its intermediate claims has an independent review tier.

The adjacent-source surgery uses the positive additive carry. Its
3x-1 mirror increases a positive source: T_-^5(9)=T_-^5(10)=7.
For the 5x+1 shortcut map, T_5^3(3)=2 but T_5^3(2)=8, so
the proposed adjacency identity fails. The cycle through 5 for 3x-1
and the cycle through 1 for 5x+1 remain intact. The original seed-seven
root check is still `Delta(u)=9(u-7)/4096`, zero at u=7; no
source surgery substitutes for an auxiliary's actual-root guard.

The local two-run repair has an exact same-clock failure and an exact
finite different-clock failure. A legal different-clock contraction
exists beyond the fixed predecessor class, but no construction selects
its original congruence and height from H1. The rational-bank repair
also retains a conductor and positive offset. [GAP 1] therefore remains
open. A credible continuation must either construct a growing legal
changed-clock word below the original source, paying all three data,
or use a different arithmetic or analytic supplier. These failures do
not exclude every growing word construction or every such supplier.
