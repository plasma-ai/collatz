---
name: research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/conductor_selection/binary_selection
desc: "Full cancellation fibers, uniform real dip, exact monotone obstruction, and a literal signed-prefix repair."
tags: []
sources: []
created: "2026-10-29T13:26:56Z"
updated: 2026-10-29T13:44:39Z
---

# research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/conductor_selection/binary_selection

***

Freeze U at its minimum, clock (N,A), C=C_U, D>0 and G=gcd(C,D). A
positive-letter word V of that clock satisfying

    G|C_V and 0<C_V<C

has a smaller fixed point and denominator dividing d_U. L12423 constructs
an integer affine intertwiner. For an ordinary source G=D, so target
integrality is already included. This conditional consumer has no slope box.

The unconditional least carry at the clock is C0=3^N-2^N, achieved by
V0=(1,...,1,A-N+1). Every primitive nonconstant positive binary source has
C>C0. Thus G|(3^N-2^N) is a proved all-length sufficient condition for
the dip. The assertion that every binary source satisfies it is **false**.

First counterexample and repair:

    U=12121222, (N,A)=(8,13), D=1631,
    C_U=13349, G=7, q_U=1907/233.

C0=6305 is not divisible by 7. The target V=11111125 has C_V=6433,
minimum 919/233, and T_V H=H T_U with H(x)=146x-1191. Both displayed
points are literal native minima.

`binary_conductor.py 16` enumerates every primitive positive binary necklace
at its minimum phase, for 2<=N<=16. There are 2,205 sources across 48
clocks. The one-run candidate misses 186; minimization over all literal
positive compositions repairs all of them. No binary source is the least
carry in its full cancellation fiber in this declared range.

A further attempted compression to V0 and

    1^i a 1^(N-i-2) b, a,b>=2

fails on 48 sources. This has at most two letters exceeding 1; it is NOT
the entire language with at most two maximal runs of ones. Its first failure:

    U=121221222, (N,A)=(9,15), D=13085,
    C_U=51695, G=5, q_U=10339/2617.

No word in that sparse family supplies the required smaller divisible carry.
The unrestricted minimizer V=111111324 has C_V=22115 and minimum 4423/2617;
T_V H=H T_U for H(x)=2603x-10282. Thus the sparse repair is **false**, and
the broader literal construction survives its failure.

**Surviving working conjecture BC (open).** Every primitive positive binary
word, other than the unit presentation and rotated to its minimum, has a
strictly smaller literal carry at its clock divisible by gcd(C_U,D_U).
BC would close the binary part of the least-minimum sketch. It is a stronger
native working statement than its ordinary restriction; full Collatz is not
asserted to imply BC. GAP C remains the hardest target, not this conjecture.

For residues r modulo G let M(n,A,r) be the least literal carry of length n
and sum A congruent to r, or infinity. Removing the first exponent proves

    M(n,A,r)=min_(1<=a<=A-n+1)
      [3^(n-1)+2^a M(n-1,A-a,(r-3^(n-1))*2^(-a) mod G)],

with M(1,A,r)=1 if r=1 modulo G and infinity otherwise. The open proof
task is a comparison in this recurrence showing that a primitive binary
minimum cannot attain M(N,A,0), or a counterexample identifying the missing
ordinary condition. That comparison is **unproved here**.

The benchmark limitation is substantial: the largest tested G is only 353,
whereas an ordinary source would have G=D. The smallest reduced denominator
among tested sources with G>1 is 59. The finite success does not approximately
pay ordinary integrality and gives no ordinary nontrivial source.

Consequence: the full cancellation divisor belongs in the literal target
selection. The one-run construction is a proved partial supplier, the
two-exceptional-letter compression is refuted at its exact scope, and full
carry minimization is a concrete unrefuted successor. Attack its residue-minimum
comparison or a large-cancellation instance next, rather than simply
expanding the census.

## Complete target-fiber test

For a source with clock (N,A), carry C, D=2^A-3^N, G=gcd(C,D), write
Y=C/G and d=D/G. Every smaller positive target with denominator dividing d
has a native-d odd minimum z<Y. Its primitive clock (n,a) must satisfy
N=kn and A=ka for some positive integer k. Conversely, every such native
cycle supplies an accepted word of clock (N,A), by repetition.

Thus test each odd z<Y for at most N native steps. If the orbit drops below
z, z is not its minimum. If it returns to z, check primitive-clock divisibility;
if it has not returned after N steps, it cannot be the requested target.
There is no convergence assumption or silently discarded long orbit here.
The exponent-sum pruning in the code only removes a prefix that cannot fit
A while leaving at least one division for each remaining letter.

`verify_selection.py` compares this method with exhaustive positive compositions
on all 23 positive primitive binary sources of lengths at most 8. The two
methods return the same sets of smaller target minima. This cross-check
tests a different representation from the orbit search.

The large-cancellation first test generates primitive binary necklaces
through N=28 and retains exactly those with G>=1000 and Y<=1,000,000.
It finds three sources; their complete target fibers are:

| N | A | G | Y | d | Smaller primitive target cycles repeating to (N,A) |
|---|---|---|---|---|---|
| 21 | 34 | 200063 | 151685 | 33587 | 77 |
| 18 | 30 | 91595 | 27095 | 7493 | 25 |
| 20 | 32 | 32435 | 385043 | 24917 | 220 |

All three pass BC. This varies cancellation much more than the
G<=353 panel, but none is ordinary: their denominators are still thousands.
The filter is part of the scope; sources outside it were not given a complete
target search.

An opposite-direction test fixes reduced denominators 5<=d<=1000, gcd(d,6)=1,
and binary minima 1<Y/d<=40, with no prescribed period. Every starting value
is rejected on an exponent above 2, on a drop below itself, or classified on
return; the explicit length ceiling is 1000 and no start reaches it. All
2,959,554 tested reduced starts resolve, producing ten binary sources, with
maximum primitive period 10. All ten have smaller same-clock targets. This
is a finite bounded-height statement, not absence of further native cycles.

## Guaranteed block dip

[[theory/g0_cycles/nonlinear_supported_generation/L12425_block_dip_conductor_charge/_proof|L12425 proves the strict block dip and charge J_k=6^k+3^k-2*4^k]]. The following repairs retain the same full cancellation divisor.


## Joint local charge repair

For any candidate word v with prefix sums S_i, decreasing its i-th letter
by one and increasing its next letter by one changes its carry by

    delta_i = 3^(N-i-2) 2^(S_(i+1)-1).

Select any subset of positions i<N-1 whose original letter is at least 2.
These changes can be made simultaneously, even at adjacent positions:
the resulting letters are v_i-e_i+e_(i-1), with endpoint indicators zero.
They remain positive. Each internal prefix is lowered by its own e_i, so
the carry decreases by exactly the sum of the selected delta_i, without
cross terms. Starting from V_k, descent is retained. Payment is the single
inhomogeneous subset-sum condition

    sum(selected delta_i) == C_V (mod G).

`block_charge.py` checks the full divisor and all native phases of every
accepted target, and checks the full affine identity through its equal
clock and constant term. On the 2,205 binary sources through N=16:

- The single block charge pays for 2,123 sources.
- The joint subset repair pays for 2,202 sources.
- Three sources remain; all three large-cancellation sources also fail it.

The G=7 failure is repaired, for instance, by

    U=12121222, q_U=1907/233,
    V=11112214, C_V=7553, q_V=1079/233,
    H(x)=231x-1886, T_V H=H T_U.

The first failure of this joint family is

    U=122112212222, (N,A)=(12,20),
    D=517135, C=1903045, G=295, q_U=6451/1753.

Its allowable block sizes are k=2,3,4. Their subset residue sets have exactly
32,16,16 elements, respectively, and none contains its required residue.
This refutes the claimed coverage of this entire precisely defined joint
family, not BC or arbitrary joint selection.

## Prefix lowering, its complete failure, and signed repair

Let b_i be a desired decrease of the prefix after letter i, with endpoint
values b_(-1)=b_(N-1)=0. The new letters are

    v_i+b_(i-1)-b_i.

They are positive exactly when b_i<=v_i+b_(i-1)-1. Nonnegative b_i lower
every carry term and preserve the proved dip. A finite residue search can
therefore use states (position, previous b, current carry modulo G). It
must retain the literal-letter constraint. The first G=295 failure is
repaired using 0<=b_i<=2, starting from the k=3 block:

    V=(1,1,1,1,1,1,1,2,1,4,1,5),
    C_V=615665, q_V=2087/1753,
    H(x)=415x-1526.

The other two small-panel failures are repaired with maximum loss 1.
The large G=200063 and G=32435 cases are repaired with maximum loss 3
and 2, respectively. The G=91595 case does not admit this repair, even
when the bound on prefix lowering is removed.

**Complete counterexample to monotone repair after the block replacement.**
Take the primitive minimum-phase source

    U=(1,2,2,1,2,2,1,1,2,2,1,2,2,1,2,2,2,2),
    (N,A)=(18,30), D=686321335,
    C=2481766525, G=91595, q_U=27095/7493.

The available k=2,3,4 baseline carries are respectively
1109457817, 824039465 and 656130185. None admits any target of the same
clock with G dividing its carry and every prefix at most the baseline's
prefix. A loss radius A-N=12 already includes every such word. The complete
search visits respectively 287938,120144,51456 states and finds none.

This finite refutation is also checked independently in native coordinates:
the complete smaller-target search gives 25 primitive cycles and exactly
70 distinct same-clock phase words below the source minimum. Each of these
70 words violates prefix domination for every one of the three baselines.
It is therefore not a radius cutoff, slope box or missed target phase.

**Repair with signed prefixes, passed first test.** Permit some b_i<0 while
keeping the literal-letter constraint and the exact total carry bound
C_target<C_source. In the same example, relative to k=2, the word

    V=(1,1,1,1,1,1,1,1,2,1,3,2,2,4,1,2,2,3)

has signed prefix losses

    (0,0,0,1,2,2,3,4,3,3,2,2,1,-1,0,-1,-1,0).

It is accepted with

    C_V=861267785=91595*9403,
    q_V=9403/7493 < 27095/7493,
    H(x)=3432x-12409, T_V H=H T_U.

The target has primitive clock (18,30). Its upward prefix excursions are
only one unit, and its downward ones at most four. Its carry is even below
the k=2 baseline carry, although componentwise prefix comparison fails.
The repaired search finds it directly rather than inserting its word as a
search input.

For signed-prefix search, equal (position, previous loss, carry residue)
states can have different actual carries. Keeping only the least carry is
sound: every common suffix magnifies a carry difference by a positive power
of 3. After i letters, carry c and exponent sum s, the lower bound for a
completion with r=N-i letters is

    3^r c + 2^s(3^r-2^r).

Prune only when this is at least the source carry, or when the remaining
exponent sum cannot provide r positive letters. Thus the signed search
checks its real dip instead of inheriting it incorrectly from monotonicity.

## Remaining source-selection problem

P1. The native fixed-clock target test is **proved** as a complete finite
test over the declared smaller starting values; its composition cross-check
passes. It supplies no all-source existence theorem.

P2. The block replacement's strict dip and exact charge G|J_k are **proved**
for the stated source decomposition. The implication from ordinary source
integrality D|C_source to D|J_k is **not proved**. Automatic native payment
is **false**, with the G=7 example.

P3. The additive local charge rule is **proved**, and its unrestricted binary
coverage is **false** on the G=295 example. Bounded prefix lowering repairs
that example but full monotone prefix repair is **false** on G=91595.

P4. Signed-prefix selection with a strict carry budget is an **accepted
first-tested repair** of the complete monotone obstruction. The displayed
literal example and full identity are proved by exact arithmetic. A theorem
forcing such a selection from an arbitrary ordinary binary source is
**open**. The finite panels do not establish even its stronger native form.
Allowing arbitrarily large signed-prefix ranges eventually recovers the
full carry problem, so merely widening the range is not a proof strategy.

The useful reduction is the separation of real descent from arithmetic acceptance:
the block supplies a strict dip allowance uniformly, and the counterexample
shows that payment may require locally increasing some prefixes within that
allowance. A proof constrained to monotone prefix changes would lose an
actual accepted target. A credible next attempt is a source-dependent
residue-selection argument for these signed changes, simultaneously forcing
zero modulo the entire G and keeping carry below the source. Its first test
is the native7493 witness above. For the ordinary hypothesis this is G=D;
the one-source numerator and its cyclic relations must furnish the residue
selection, rather than independence, support membership or a formal charge.
No theorem currently supplies that input. GAP A and BC therefore remain
open; nonbinary GAP B and residual GAP R are unchanged, as are GAP M and S.

The target remains L526 and the hardest ordinary GAP C remains equivalent
to it by the existing least-minimum consumer. The native signed-prefix
statement is a working construction problem, not a replacement win and not
asserted to follow from full Collatz. No strict K classification is claimed.

The retained controls are respected. Native3x-1 through 5 and 17, and the
corresponding negative3x+1 cycles, fail the positive-source, positive-D
hypotheses used in the dip proof. For 5x+1 a binary word has
2^A-5^N<0, so it cannot be a positive source of this binary construction;
its retained 13 and 17 cycles are not excluded. Positive1 is the constant
all-two presentation, deliberately excluded. No L7856/L7858 count premise
is imported. None of these native witnesses pays the original frozen support
or establishes primitive-rank descent.
