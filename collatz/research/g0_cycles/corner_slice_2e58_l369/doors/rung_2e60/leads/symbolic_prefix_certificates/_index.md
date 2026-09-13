---
name: research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates
title: Symbolic finite-prefix certificates for the retained slices
desc: |
  Complete fixed-word partitions through h55, matching object and letter
  minima, a separate h50 terminal-tail optimum, and an exact nonzero
  residual family. Finite crossing exclusions and phase obstructions
  delimit the remaining coverage gap. Author composition with no increased
  held exclusion height or new verification tier.
tags: []
sources: []
status: open
created: 2026-09-12T04:28:47Z
updated: 2026-09-13T13:21:26Z
---

# Symbolic finite-prefix certificates for the retained slices

[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/_index|..]]

[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/clipped_partitions/_index|clipped_partitions/]]: A greedy incompatible witness set bounds certificate objects and letters.
BUDGET persistence, uniform shallow DIP and interval trimming attain the
bounds for the admitted slices. Exact finite construction
within the fixed DIP/BUDGET grammar; author-recorded, with no new tier.

[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/combined_result|combined_result]]: Fixed-word minima through h55, a separate h50 terminal-tail optimum,
exact depth-three band exclusions, and the remaining finite-coverage gap.
Composed author results with explicit input, grammar and standing limits.

[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/evidence/_index|evidence/]]: Exact author checks of the phase-scope argument and finite endpoint accounting.

[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/phase_scope|phase_scope]]: An elementary exponential upper bound on Haar alpha-test survival, a
persistent 2-adic phase, and a positive-measure cylinder where the
thresholded certificate never fires. Exact finite coverage remains separate.

[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/terminal_tails/_index|terminal_tails/]]: Interval clipping realizes a 96-object terminal-tail partition of the
332-start h50 PINCH complement, with a matching incompatible basis.
A scoped author argument for changing the finite certificate language.

***

The [producer and separate checker](../../../../../../../theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/_index.md)
retain complete PINCH/DIP/BUDGET partitions at h50, h54 and h55. The
original h50/h54 products use 161/37027 orbit objects; the clipped fixed-word
optima use 153/27960, and both retained h55 families attain 122317 objects
and 6045462 explicit letters. The separate terminal-tail grammar attains 96
objects on h50. These finite improvements have precise grammar and cost
units; they imply neither a general compression law nor complete coverage
of the larger target.

The [combined result](combined_result.md) gives the exact numerical products,
shared-basis custody, nonzero residual, depth-three band result, contribution
interfaces and remaining gaps. The proof below supplies the common fixed-word
semantics. The [[theory/g0_cycles/L369_corner_slice_2e58/_index|held L369 exclusion already covers all three slices within its larger 2^58 interval]].
The composition is author-recorded. The checker construction did not meet
strict construction isolation; its checks are author/shared-premise evidence,
with no retroactive independent label or whole-statement tier upgrade.

## Exact finite statement

The map is the shortcut map, grouped between successive odd values:
`y_0=x`, `y_j=(3y_(j-1)+1)/2^a_j`, with
`a_j=v_2(3y_(j-1)+1)>=1`. Depth counts odd-to-odd blocks. Fix

    K = 205632218873398596256,
    A = 325919355854421968365,
    T' = (3^K-2^K)/(2^A-3^K),
    F = floor(T') = 11235001691093021257301.

Here K counts odd blocks and A counts halvings. The rational floor called F
on the surrounding research pages is T' here; F here is its integer floor.
For each `h in {50,54,55}` put `U_h=F+2^h` and

    S_h = {x in Z : x is odd and F < x <= U_h}.

The integers of `(T',T'+2^h]` are exactly those of `(F,U_h]`, and
`|S_h|=2^(h-1)`. A valid zero-residual manifest proves that every x in S_h
is excluded by the safe floor-adic pinch or belongs to a cylinder carrying
a uniform DIP or BUDGET certificate. Consequently no shortcut cycle with
exactly K odd blocks and A halvings has its minimum in `(T',T'+2^h]`.
An even positive minimum is impossible because its next shortcut value is
smaller, so this odd-integer accounting covers every possible minimum in
the interval.

The exclusion implication consumes
[[theory/g0_cycles/L369_corner_slice_2e58/_proof|L369 proof sections 3--5:
the ones-run pinch, safe integer keep test, and DIP/BUDGET soundness]].
The numerical interface separately re-executes the certified-constant
derivation described in section 7 and retained in the
[[theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/contract|bounded
scanner contract]]. Its behavior is the shared constant premise. No L620,
L718 or L719 result is consumed by unconditional DIP/BUDGET acceptance.

## Supports, forcing and the two different sums

A support has the form

    C(a,m;l,u) = {x : l < x <= u, x == a mod 2^m},

with canonical odd residue `0<a<2^m`, `m>=1`, and clipping inside the slice.
For an orbit object, `F<=l<u<=U_h` and the support is nonempty. A PINCH
class can have empty support. Its occupancy is

    N(a,m;l,u) = floor((u-a)/2^m)-floor((l-a)/2^m)  if l<u,
    N(a,m;l,u) = 0                                if l>=u.

In particular a period longer than the clipped interval can leave one
member. Its modulus alone is no reason to discard a support.

Let `w=(a_1,...,a_n)` be the valuation word recomputed from the canonical
residue a, and put `c_0=0`, `c_j=sum_(i<=j) a_i`. The condition
`m>=c_n+1` forces this same exact word for every support member. Indeed,
changing the start by `2^m t` changes the value after `j-1` common blocks
by `3^(j-1)2^(m-c_(j-1))t`. The change in the next numerator is divisible
by `2^(a_j+1)`, so it cannot change its exact valuation a_j. Induction
establishes every block. Agreement of a few sampled or endpoint orbits
would not supply this forcing assertion.

For the common word, define the affine offset and the budget debt separately:

    R_0 = 0,   R_j = 3R_(j-1)+2^c_(j-1),
    W_0 = 0,   W_j = 3W_(j-1)+2^c_j-2^j.

Multiplying the odd-step equation by `2^c_(j-1)` gives
`2^c_j y_j=3^j x+R_j`. Thus R is the affine offset. W is the sum called
P in L369's BUDGET proof; it is not the affine offset. Every acceptance
quantity must be derived from the checker's recomputed word, with the
stated word checked for agreement.

For a support with at least two members, the bit condition is also
necessary for a common word. Consecutive members differ by `2^m`, so the
affine identity makes their terminal values differ by `3^n 2^(m-c_n)`.
Both terminal values are odd; their difference is an even integer. Since
3 is odd, `m-c_n>=1`. Thus clipping cannot weaken this condition for a
support with multiple members. A singleton needs no such necessity
argument, but still must meet the stated contract.

## Why the extremal checks suffice

**DIP.** Set `B=2^c_n-3^n`. The affine identity gives

    y_n < x  iff  Bx > R_n.

For `n>=1`, `R_n>0`. If `B<=0`, no positive support member satisfies this
inequality. If `B>0`, the left side increases strictly with x, so its
weakest member is the smallest actual member x_min. Checking
`B x_min>R_n` therefore certifies every member. Require `1<=n<=3000`
and `n<K`; in a hypothesized cycle this is a proper prefix and the dip
contradicts minimality. The exact integer cutoff at this word is
`x>=floor(R_n/B)+1` when B is positive.

**BUDGET.** Put `T220=floor(T'2^220)>0`, `d_n=c_n-n`, and

    Q_w = W_n 2^100 + (2^d_n-1)(2^100-1)2^(n+1),
    D_w = 3^(n+1)2^100.

The required strict inequality is

    Q_w T220 > D_w (x 2^220-T220).

Its left side depends only on the forced word; its right side increases
strictly with x. The largest actual member x_max is therefore weakest.
The exact integer cutoff is

    x <= ceil((Q_w+D_w)T220/(D_w 2^220))-1.

These cutoffs describe interval pieces inside a forced cylinder. Clipping
to them preserves the word and gives the extremal check its actual domain.
When both certificates cover some members, assign each member to one support
so the partition remains disjoint.

For BUDGET soundness, the constant lower bound gives
`eta(x)=(x-T')/T' <= (x2^220-T220)/T220`. L369's truncated crossing
expansion gives the opposite lower bound

    eta(x) >= [W_n+(2^d_n-1)(1-2^-100)2^(n+1)]/3^(n+1)

for a cycle carrying the prefix. This uses `n<=K-172` and the exact guard
`2^100 2^171<3^171`; hence the omitted-tail factor is at least
`1-2^-100`. The strict certificate contradicts the two bounds. Require
`1<=n<=3000` as well as the proper-tail depth restriction.

Both checks use aligned members of the clipped support, not arbitrary
interval endpoints. A primitive DIP example shows why the direction
matters: residue 1 modulo 8 in `(0,9]` forces word `(2)` and contains
1 and 9. Here `B=1`, `R_1=1`; 9 dips to 7, while 1 returns to 1 and
does not dip. Checking the largest member would falsely accept the whole
support. This is an endpoint-validator example outside the production
slices; it does not relax their constants or domain.

The use of a primitive DIP example is unavoidable here. Two distinct
members of one support in S_h differ by a positive multiple of `2^m`
strictly smaller than `2^h`. Thus a support with two members has
`m<=h-1<=54`, hence `c_n<=53`. If B is positive, `3^n<2^53`, so
`n<=33`. Positivity of every letter gives

    R_n <= 2^(c_n-n)(3^n-2^n)
        < 2^c_n (3/2)^n
        <= 2^20 3^33 = 5829097492636524085248 < F.

Since B is a positive integer, every x in such a support satisfies
`Bx>=x>F>R_n`. If B is nonpositive, none dips. A singleton has only one
endpoint. Thus the wrong DIP endpoint cannot be distinguished inside
these production slices, although its general validator still needs the
primitive control.

The BUDGET endpoint can distinguish members inside a retained slice.
The following is a constructed illustration, not an object in either
accepted manifest. In the 2^50 slice take
`a=7*2^45-1=246290604621823`, `m=48`, and

    l = 11235001824896216512005,
    u = 11235002816992928099925.

This support has four members, with smallest and largest

    x_min = 11235001884102400933887,
    x_max = 11235002728527331065855.

Its word is 44 ones followed by 3, so `n=45`, `c_n=47` and forcing
holds at `m=c_n+1`. The ones-run lemma gives the initial 44 letters;
the remaining valuation follows from `7*3^45-1 == 4 mod 8`.
Here `W_n=3*2^45`, giving

    Q_w = 3*2^45*(3*2^100-2),
    D_w = 3^46*2^100,
    ceil((Q_w+D_w)T220/(D_w 2^220))-1
      = 11235002092502607021412.

The cutoff lies between x_min and `x_min+2^48`, so only the smallest
member passes BUDGET at this word. The whole support cannot be certified
by testing x_min. Clipping to the cutoff certifies its first member and
leaves the other three unresolved at this prefix; it says nothing about
their later certificates.

In the original h50/h54 manifests, every orbit object has `u=U_h` and its
lower clip is the kept boundary of its exact-z PINCH class. For all 161
and 37025 delivered BUDGET objects respectively, the largest member of
the residue class in the whole S_h does not exceed its integer cutoff.
Consequently every in-slice member of that class passes the inequality;
these products need no additional upper clipping at a BUDGET cutoff.
Their lower clips must still be retained to preserve the disjoint
partition with PINCH.

This observation does not make the certificate test redundant during
construction. The inequality determines whether refinement may stop at
a forced word. The retained
[BUDGET endpoint fault](../../../../../../../theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/producer/assets/budget_largest_endpoint.json)
coarsens a delivered support while keeping its word forced: the least
member passes and the greatest fails. The delivered object counts thus
reflect certificate success as well as forcing and PINCH boundaries;
absence of upper clipping alone does not isolate their separate costs.

## Pinch and exact coverage

Let L be the certified lower numerator for T' at scale `2^400`, and let
`q=2^90` in this paragraph. For each exact `z=v_2(x+1)>=1`, the class is
`x=2^z-1 mod 2^(z+1)`, and the safe keep condition is

    3^z (x2^400-L)(q+1) >= 2^z Lq.

The positive coefficient of x makes this inequality equivalent, for
integer x, to `x>=theta_z`, where

    theta_z = ceil(L(3^z(q+1)+2^z q)/(2^400 3^z(q+1))).

The PINCH support is that exact-z class in
`(F,min(U_h,theta_z-1)]`. All its members fail the keep condition and
are excluded by L369's pinch. Every z with `2^z-1<=U_h` must appear
exactly once, including classes with zero occupancy. The ceiling equivalence
proves exclusion of every member below theta_z. Recomputing theta_z,
aligning the first kept class member and checking the neighboring in-slice
members supplies a numerical control on the strict/inclusive boundary.
These exact-z classes are disjoint and exhaust the possible positive odd
starts.

For two supports, incompatible residues modulo the smaller power of two
give disjointness. Otherwise their class intersection is the finer class,
and their support intersection is that class in
`(max(l_i,l_j),min(u_i,u_j)]`. Its exact occupancy is zero if and only
if the supports are disjoint. Compatible residues can therefore still
describe disjoint clipped supports.

Let P, D, B and R be the unions of PINCH, DIP, BUDGET and residual supports.
Every support lies in S_h. If their pairwise intersections are empty and
their recomputed occupancies sum to `|S_h|`, their union is a subset of the
finite set S_h with the same cardinality. Consequently

    S_h = P disjoint-union D disjoint-union B disjoint-union R.

This proves exact coverage without enumerating S_h. A sum of advertised
counts alone would not: containment, individual occupancy and disjointness
are essential. Coverage by itself says nothing about exclusion; the pinch
and uniform-certificate arguments above supply that further implication.
Residual members have no unconditional exclusion from this manifest.

The checker interface also requires every retained candidate to occur in
exactly one DIP, BUDGET or residual support and in no PINCH support, with
the retained PINCH total reproduced. This is an additional finite witness
cross-check. Thus the mathematical coverage proof avoids enumerating the
odd slice, while the specified product replay still traverses the retained
candidate witnesses. Cylinder count alone is not the cost of that replay.

## Singleton fallback and the meaning of a residual

The
[[theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/_index|retained
witness pairs supply a complete per-integer fallback on h50 and h54]].
For each witnessed candidate x, reconstruct its certified word through
the retained depth n. Choose `m=c_n+1`, `a=x mod 2^m`, and clip the
support to `(x-1,x]`. This is a nonempty singleton with canonical odd
residue, a forced word, and the original certificate at both of its
extremal members. The depths meet the contract's guards. Different
candidates give disjoint singleton intervals; the fixed PINCH classes
cover their complement.

The complete h55 input has the same pointwise fallback after actual
input-stream verification. Thus, under the retained witness premise, a finite
complete family exists in this representation. That observation neither constructs an independently
produced manifest nor shows useful compression. A positive residual in a
valid manifest measures what its particular construction left uncertified.
It does not show a cycle, refute L369, or establish an impossibility of
zero residual. Retained per-integer certificates can cover those members,
but such fallback credit must not silently reduce the symbolic manifest's
declared residual or inflate its compression figure.

There is also a necessary limit on compression imposed by forcing. For a
retained candidate x, let `n_*(x)` be the first legal depth at which either
pointwise certificate fires, and let `b(x)=c_(n_*(x))(x)+1`. Any uniform
certificate containing x must use depth at least `n_*(x)`. Since c increases
with depth, its modulus exponent must be at least b(x). Therefore two
different candidates x and y can share a certificate only if

    x == y mod 2^max(b(x),b(y)).

Make a finite graph on the retained candidates, joining exactly the pairs
satisfying this condition. The members of each certificate form a clique,
so they lie in one connected component. Every complete family needs at
least as many certificate objects as this graph has components; each
isolated vertex forces a singleton. In particular `b(x)>=h` forces a
singleton because its period is at least the whole slice width. These are
necessary conditions, not a construction: connectedness alone gives
neither a common forced prefix nor a uniform inequality across the
component. A measured count can be assessed against this bound without
assuming that all compatible candidates can be merged.

The [[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/clipped_partitions/_index|interval-clipping extension strengthens this to a matching incompatible witness set and clique partition]].
It proves an exact object floor, together with a letter lower bound.
BUDGET persistence, uniform shallow DIP, and interval trimming construct a
legal complete family attaining both bounds for the admitted slices.
This is an author-recorded result within the fixed certificate grammar;
it does not optimize storage or remove required retained-witness traversal.

The [[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/terminal_tails/_index|terminal-tail extension changes the last-letter requirement and attains a separate 96-object floor on h50]].
That finite construction uses a distinct grammar and explicit coverage
checks; the fixed-word lower bound does not apply to it.

## Conditional ALPHA annotations

An ALPHA annotation belongs to a residual leaf and leaves its whole
occupancy in R. Its exclusion interpretation is conditional on
[[theory/g0_cycles/L620_corner_crossing_survival_density/_index|L620(B)'s
provisional tier-0 conditional crossing certificate]]. The finite
position guard is supplied by
[[theory/g0_cycles/L719_bounded_start_position_threshold/_index|L719's
author-recorded bounded-start implication]]. The checker must verify the
forced crossing profile, every occupied band intersection, first-order
membership for every member, the exact alpha inequality and
`6j_nu+150<=K-r`. The band intersections must cover the entire leaf.
No Haar law from L620(C) enters these checks.

The [phase-scope argument](phase_scope.md) gives a conditional exponential
upper bound on Haar alpha-test survival, while distinguishing it from the
thresholded certificate. A positive-measure late-crossing cylinder fails H
at every depth, even though it contains no examined finite-band integer.
Thus even almost-everywhere alpha growth cannot replace the finite partition
and proper-prefix checks.

Annotated occupancy is reported separately and never contributes to
unconditional closure. A zero-residual manifest has no residual or ALPHA
leaves because empty orbit supports are forbidden. A focused assessment
of L620(B), with its L2 and L369 assumptions, concerns that implication
only. Custody of such a report neither adopts its disposition nor audits
the repaired whole L620 statement or changes any tier.

## Accepted products and exact replay

The [producer](../../../../../../../theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/producer/_index.md)
constructs a forest of binary refinements of the kept exact-z classes.
Each split preserves the clipped support; exhausted branches remain
explicit residual leaves. The [separate checker](../../../../../../../theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/checker/_index.md)
recomputes prefixes and certificate arithmetic, checks support counts and
intersections, and traverses every retained candidate. It imports no producer
or retained scanner orbit/certificate implementation. Both implementations
share the required certified-constant derivation and public input semantics;
this is implementation independence, not a new whole-statement audit.

The original h50/h54 object format is `symbolic_prefix_certificates/1`.
The h55 amendment uses `symbolic_prefix_certificates/2` with the exact
complete input pair bound by hashes, byte sizes and record count. The
[combined result](combined_result.md) records its separate full-input checks
and the two complete and one partial h55 products.
The checker owns the acceptance decision. The producer's author validator
and discovery heuristics are not substitutes for the following product
replay, and a successful producer summary is not an acceptance input.

Run from the repository root in its prepared local environment:

```sh
uv run --no-sync python collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/checker/check.py collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/assets/producer_2e50.json
uv run --no-sync python collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/checker/check.py collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/assets/producer_2e54.json
```

| Manifest | Exit code | Single output line | Residual occupancy | Unconditional exclusion at the fixed cell |
| --- | ---: | --- | ---: | --- |
| [producer_2e50.json](../../../../../../../theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/assets/producer_2e50.json) | 0 | `ACCEPT COMPLETE` | 0 | true |
| [producer_2e54.json](../../../../../../../theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/assets/producer_2e54.json) | 0 | `ACCEPT COMPLETE` | 0 | true |

The exact manifest SHA-256 values are:

| h | SHA-256 |
| --- | --- |
| 50 | `5e521fda4d6811375989004a781bb3239b8f53beb43b084fcc97b7382efd36e5` |
| 54 | `a1f416a90f086dad663cc3f92f0d3e9517a94abc56b4278f1f6c175af2e29100` |

The aggregate checker entry point runs 34 v1 controls and 20 h55 controls,
54 in total. It exits 0 with stdout `All symbolic checker author controls pass.`
when every control passes:

```sh
uv run --no-sync python -B collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/checker/main.py
```

The suite checks self-made complete, partial and annotated manifests;
required faults first reject at checks 6 (overlap), 5 (wrong occupancy),
3 (underforcing), 4 (depth 3001), and 8 (raised PINCH cutoff). The named
primitive DIP-endpoint and BUDGET-depth exceptions exercise isolated
validators without weakening the production domain. Its valid annotated
fixture returns `ACCEPT PARTIAL residual=1` despite annotated occupancy 1,
so the conditional annotation supplies no unconditional closure credit.
These are executable controls of the supplied checker, not independent
verification of the repaired whole L620 statement.

The checker normalizes singleton supports only for indexing: {x} is keyed
by x modulo a power of two larger than the slice top. This preserves that
clipped set. Equal-class occupied spans are checked for overlap, and every
compatible finer/coarser class pair is checked on its clipped intersection.
Thus its disjointness index implements the pairwise condition used above.
The required witness leg still visits all 332 or 581384 retained records;
it supplies per-support and per-witness-kind accounting internally while
the command preserves its single-line protocol. No larger census or
producer discovery rerun is used for these acceptance results.

## Exact partition and compression

Every value below is read from the checked manifests and recomputed by exact
support occupancy. The 73 PINCH entries in each manifest include 46 nonempty
classes. Both residual lists are empty and both ALPHA counts are zero.

| Quantity | 2^50 slice | 2^54 slice |
| --- | ---: | ---: |
| inclusive top | 11235002816992928099925 | 11235019705491530739285 |
| odd slice occupancy | 562949953421312 | 9007199254740992 |
| PINCH occupancy | 562949953420980 | 9007199254159608 |
| DIP occupancy | 0 | 2 |
| BUDGET occupancy | 332 | 581382 |
| residual occupancy | 0 | 0 |
| ALPHA annotated occupancy | 0 | 0 |
| DIP objects | 0 | 2 |
| BUDGET objects | 161 | 37025 |
| PINCH objects, including empty classes | 73 | 73 |
| residual objects | 0 | 0 |
| singleton DIP/BUDGET objects | 117 | 28817 |
| multiple-member DIP/BUDGET objects | 44 | 8210 |
| largest certificate occupancy | 26 | 46863 |
| maximum prefix depth | 67 | 138 |
| total delivered prefix letters | 7304 | 1741959 |
| maximum modulus exponent | 84 | 200 |
| maximum modulus exponent with multiple members | 49 | 53 |

For these complete families, candidate records per certificate object are
exactly `332/161` and `581384/37027`. The numerators count the retained
candidate witnesses, not the PINCH-excluded population. Counting the 73
PINCH entries as additional family objects gives denominators 234 and
37100 instead. The many singleton certificates are retained in every
object count; no estimate of unoccupied residue classes is substituted.
This is measured representation compression, with no optimality claim.

Byte counts have a different basis:

| Representation | 2^50 slice bytes | 2^54 slice bytes |
| --- | ---: | ---: |
| symbolic manifest JSON, including constants, PINCH and totals | 43404 | 8900110 |
| retained witness TSV, decompressed | 7214 | 13249167 |
| retained witness TSV, gzip bytes as stored | 3188 | 4778708 |
| retained JSON metadata | 23228 | 24616 |
| retained stored pair: gzip TSV plus JSON metadata | 26416 | 4803324 |

Neither symbolic JSON manifest is compressed in this comparison. Each is
larger than its retained stored witness pair. At h = 54 the JSON is smaller
than the decompressed TSV, whereas at h = 50 it is larger even on that
basis. Hence the object reduction is not a reduction in the stored bytes
of these delivered formats. Source code and regression fixtures are excluded
from both byte columns; this table does not claim to compare the total
size of the two software/evidence collections. The retained witness pairs
remain required inputs to this checker's acceptance command.

## Composed result and remaining target

The h55 extension has exact input identity, complete-stream verification,
complete upper families and a shared matching lower basis. It retains a
second, capped family with 2969225 residual candidates; input witnesses do
not erase that residual. The [combined result](combined_result.md) distinguishes
objects, singleton pressure, letters, encoded sizes and mandatory traversal,
and provides the actual default replay for every retained comparison.

| Contribution | Retained result | Scope and standing |
| --- | --- | --- |
| [[theory/g0_cycles/L721_clipped_fixed_word_partitions/_index|Fixed-word clipping and lower witnesses]] | Simultaneous object/letter minima at h50, h54 and h55; h55 depth/exponent and singleton bounds | Author tier 0; fixed PINCH/DIP/BUDGET grammar, no singleton or encoded-size optimum |
| [[theory/g0_cycles/L722_clipped_terminal_tail_partitions/_index|Terminal-tail clipping]] | h50 minimum 96 objects and 4516 valuation parameters | Author tier 0; separate grammar, no retained h54/h55 tail construction |
| [[theory/g0_cycles/L720_finite_depth_three_corner_band/_index|Finite depth-three band construction]] | 501465628781 of 537027836109 first-order r=20 candidates fire | Author tier 0; uniform finite H, 35562207328 nonfiring, no whole-band closure |
| [[theory/g0_cycles/L723_conditional_alpha_survival_bound/_index|Conditional moment bound]] | Exponential upper bound on alpha-test survival | Author tier 0; geometric-law premise only, no finite-coverage or exact-exponent implication |
| [[theory/g0_cycles/L724_phase_threshold_coverage_obstructions/_index|Direct phase obstructions]] | Persistent rational alpha phase and a positive-Haar H failure cylinder | Author tier 0; no L620 premise or finite integer survivor inferred |

The [[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/_index|2^60 door still requires complete coverage and the exact reported-gap inputs]].
The [[research/g0_cycles/corner_slice_2e58_l369/doors/full_window/_index|full-window route still requires a finite exclusion of every occupied candidate]].
Changing the certificate language can reduce a finite representation cost;
it does not fill these coverage gaps. The current products justify no
asymptotic complexity law or Collatz conclusion.

## Focused L620(B) assessment

The [[theory/g0_cycles/L620_corner_crossing_survival_density/evidence/verify/conditional_certificate/_index|filed focused assessment of L620(B)]]
reports **refutation-failed for (B) under the stated assumptions**. It
concerns that implication under L2 and L369, with its frozen subject,
independent checks and mutation witnesses retained alongside the report.
It does not examine parts (A), (C), (D), the Haar law or the consumers of
L620. The result is a qualified assessment, not a proof of its premises
or an independent audit of the repaired whole statement.

The [[theory/g0_cycles/L620_corner_crossing_survival_density/evidence/verify/conditional_certificate/EDITORIAL_NOTE|filing provenance preserves the mathematical payload and discloses the communication-instruction departure]].
The reviewer performed one subscription-status check contrary to the
commission's radio prohibition; the returned table was empty and exposed
no message content. The departure remains part of the assessment's limits.
L620 remains tier 0 and provisional. Neither this assessment nor any
conditional ALPHA annotation changes its statement, dependencies or standing,
and neither contributes to the unconditional residual-zero result above.


The [[theory/g0_cycles/L620_corner_crossing_survival_density/evidence/verify/repaired_statement/_index|separate frozen repaired-statement examination now has its exact report, keeper and executable package retained]].
Its report records refutation-failed on (A)–(D), a refuted universal Scope
gloss and unverified numerical DP provenance. Filing it changes no findings,
read set or grade. The [combined result](combined_result.md) keeps this record
separate from the author moment bound and direct threshold obstruction.
