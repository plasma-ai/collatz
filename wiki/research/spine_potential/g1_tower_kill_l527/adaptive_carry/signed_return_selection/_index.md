---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/signed_return_selection
desc: |
  Signed complementary returns in one original seed, exact diffuse-word
  obstructions, tested weighted-phase repairs, and the remaining all-H1
  occurrence and primitive-height problem.
tags: []
sources: []
created: 2026-10-26T06:14:50Z
updated: 2026-10-26T12:16:26Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/signed_return_selection

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/signed_return_selection/evidence/_index|evidence/]]: Exact weighted-phase kernel and affine-image tests, retained root checks,
and explicitly finite exploratory period profiles on diffuse H1 words.

***

The target is
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]], excluding a
positive-integer shortcut-T orbit whose depths tend to infinity along
present-dominated times. The signed complementary interface works. The
all-H1 supplier remains open, including diffuse tapes and shallow bursts.
The results below are author-recorded; they do not settle L527 or assert
a weaker keystone.

## End-to-end sketch

1. An integer H1 orbit supplies recurrent pd anchors, tending clearance,
   and divergence, at the recorded standing of
   [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577's anchor
   reduction]] and
   [[theory/g1_tower/L601_tape_infinitude_form/_index|L601's integer-slice
   implication]].
2. Express every endpoint bank as an affine function of the one original
   x-seed $M$. The
   [[theory/g1_tower/L3100_signed_complementary_pullback/_index|four-row
   signed cancellation]] recovers the complementary divisor and full
   precision from actual carry rows. Binary complementation is a sufficient
   occurrence condition; constant paired deposits suffice more generally.
3. **[GAP]** Select relations on the same orbit whose fully primitive,
   root-checked forms $U_jM+V_j$ have precisions $K_j$ and unbounded
   surplus $K_j-\log_2(|U_j|+|V_j|)$ after all prefix costs.
4. Nonzero integer divisibility gives
   $2^{K_j}\le|U_jM+V_j|\le(|U_j|+|V_j|)M$. It contradicts that
   unbounded surplus for a fixed positive integer $M$.

Step 3, quantified over actual positive-integer H1 orbits, is equivalent
to the target as an implication on that domain: step 4 excludes any such
orbit, and the target makes the implication vacuous. It has no confirmed
strictly weaker status. A genuine intermediate supplier must expose
additional structure rather than assume the desired unbounded bounds.

The orbit of one integer enters precisely in step 4 and in admissibility
of roots. A family of finite realizers, a two-adic seed, or a density
statement cannot replace the same fixed positive integer.

## What fails and what survives

The unsigned two-half determinant need not inherit the complementary
factor: macros 10/01 with half word 01 give deposits 18 and 17, factor
seven, and raw polynomial $110M-214$, of content two. L3100 instead
uses the signed difference of two paired endpoint sums. At prefix 1110
and window 10010110 its primitive form is $-75M+13$ at precision twelve,
with root $13/75$ and actual finite realizer 2567.

Equal-clock occurrence is a separate condition.
[[theory/g1_tower/L3101_convex_zero_gap_phase_bound/_index|The convex
first-zero obstruction]] proves that strictly increasing zero gaps permit
at most two constant pairs, even with an unrestricted macro alphabet.
For $r$ fixed signed phases, the corresponding bounds are
$k\le2r+\binom r2$, or $k\le\binom r2$ for a zero sum. Large weights
do not remove this positional obstruction; increasing $r$ is allowed.

[[theory/g1_tower/L3102_diffuse_primitive_return_bounds/_index|The full
primitive obstruction]] goes beyond the absence of long occurrences.
On words $\prod_i1^{d_i}0$ with bounded positive depth increments, every
nontrivial binary complement with $k\ge2$ has $k=2$ and one zero per
macro. Its complete original-seed surplus is globally bounded and tends
to minus infinity at late starts. This includes all macro lengths and
all admissible cuts for that family. It does not cover $k=1$ pairs,
arbitrary periods, general numeric content, or growing-phase relations.

Content must be computed at the original seed. At multiplier three,
the part prime to three is unchanged by prefix pullback; the prefix
coefficient matrix has determinant a power of two times a power of three.
For the three controls together, only the part prime to $a(a-2)$ is
automatically invariant. In 5x+1, prefix 1 and window 1 give $45M+15$,
of content 15, while the window content is three. Dropping only the
three-part would miss the new factor five.

Numeric content need not come from a cyclotomic factor of the letter
polynomial. Macro bits 00011001 over 10/01 have letter polynomial
$X^4+X^3+1$, with no factors $\Phi_2,\Phi_4,\Phi_8$, yet the period
data are $N=-58975$, $E=146430$, and $\gcd(N,E)=5$.

## Tested repair: weighted phases

For $rk$ equal-clock macros set
$S_j=\sum_{h=0}^{r-1}b_hY_{j+hk}$. If
$\sum_hb_hE_{j+hk}=C$ for all $0\le j<k$, then
$QS_{j+1}=PS_j+\eta C$. Thus adjacent differences again satisfy
$QD_{j+1}=PD_j$, and the last difference is a signed carry annihilator.
This is an explicit construction beyond binary complements.

On the ramp beginning at depth twelve, nine macros of length eighteen
have first-zero offsets

```
12, 8, 5, 3, 2, 2, 3, 5, 8.
```

For $r=k=3$, weights $(19683,17710,19683)$ make the three deposit sums
constant. The fully primitive form has precision 162, nonpositive root,
and surplus strictly between -28 and -27. Existence of a relation is
repaired, but the first instance has no useful positive margin.

Before extra content, its slope is

$$
(P-Q)\sum_{h=0}^{r-1}b_hP^{hk}Q^{(r-1-h)k}.
$$

For fixed positive weights and nearly all-odd macros the largest degree
is $(r-1)k+1$, while precision contributes $rk$ per macro length.
The raw leading margin $rk-\log_2(3)((r-1)k+1)$ is negative for
$r\ge3$. This does not bound extra primitive content or signed cancellation.

A second test computes the whole integer kernel for $r=4,k=3$, using
unimodular gcd column operations, and then reduces its rank-two affine
image by exact Gauss reduction. On the ramp $d_i=4+i$, with
$L=d_i+7$, the resulting primitive forms are:

| Anchor i | Original start | L | Precisions | Surplus intervals |
| --- | --- | --- | --- | --- |
| 12 | 126 | 23 | 400, 402 | (-24,-23), (-23,-22) |
| 20 | 290 | 31 | 661, 662 | (-59,-58), (-70,-69) |
| 40 | 980 | 51 | 1592, 1592 | (-249,-248), (-254,-253) |

All six slopes have absolute value at least two and hence noninteger roots.
These are short basis vectors in the affine image, not an optimum over
every direction after direction-dependent odd-content division. The latter
could favor a different vector. No global impossibility for signed image
reduction follows from these tests.

The next mathematical object is therefore the **primitive image of a
growing-phase kernel after full original-prefix pullback**. A useful theorem
must control its coefficient height and nonvanishing, not just its rank or
index. The distinction is substantive in
[[theory/g1_tower/L1455_growing_carry_image_index/_index|L1455's growing-image
analysis]]. A first extension is to vary $r$ with the anchor while checking
the complete image lattice and primitive divisibility of its directions;
the fixed $r=3,4$ tests above are the initial tests of this construction.

On the bounded-increment ramp class,
[[theory/g1_tower/L3180_equal_clock_horizon/_index|L3180 bounds the complete equal-clock window by O(d^(3/2))]],
uniformly in both the number of macros and their common positive zero
count. This controls the available window length, including macros with
multiple zeros. It does not bound extra exact valuation obtained by
selecting directions with further future data, or the primitive content
of those directions.

## Diffuse and shallow-burst tests

Two formal H1 families exercise different missing cases. The first has
$d_0=4$ and increments one plus the parity of the binary digit sum of $i$.
The second has blocks

$$
1^{d_i}0(10)^{b_i},\quad d_i=16+i,\quad
b_i=\left\lfloor\frac{3(d_i+1)-\lceil\sqrt{d_i}\rceil-2}{4}\right\rfloor.
$$

Its clearance at the deep exit is
$Q_i=3(d_i+1)-2-4b_i$, between $\lceil\sqrt{d_i}\rceil$ and that
quantity plus three. The next deep anchor has score at least four there,
whereas every intervening depth-one anchor has score at most one. Deep
anchor scores decrease. Consequently only deep runs contain late pd
positions, their minimum pd depth tends to infinity, and shallow bursts
have unbounded length. This is formal H1 with arbitrarily slow relative
clearance, not an assumption that all run depths tend to infinity.

The finite period scan uses 100 blocks of each word, starts
$0,20,\ldots,1200$, and window lengths 1 through 1200. It computes full
contents and suffix agreements. The later sampled best surpluses are
negative on both families. Floating logarithms are used to display and
rank these finite exploratory profiles; no asymptotic or unrestricted
maximum theorem is inferred. Windows outside these ranges and sparse
late records remain open. No integer realization of either infinite word
is asserted.

## Root checks and finite retained certificates

The seed-seven zero in
[[theory/g1_tower/L1451_affine_carry_certificates/_index|L1451's root
example]] remains $9(M-7)/4096$, or $9(m_0-1)/512$ when
$m_0=(M+1)/8$. It is an admissible zero and cannot furnish a nonzero
single-form bound there. Initial banks and original seeds must stay distinct.

All six retained L1451 four-window image vectors, after clearing
denominators and complete primitive division, have noninteger roots.
The exact single-form lower-bound floor powers are:

| Retained finite word | Pair floor | Two single-form floors |
| --- | --- | --- |
| Linear ramp | 883 | 885, 886 |
| Shallow bursts | 284 | 287, 284 |
| Guarded corridor | 1326 | 1333, 1328 |

These re-express finite certificates. They do not supply cofinal occurrences.
For any primitive integer polynomial with $|U|\ge2$ its root is
nonintegral; $|U|=1$ still requires an admissibility check.

## Comparison with two periodic banks

The following is a specified word-class result; no all-H1 coverage is
asserted. The diffuse calculation tests a possible transfer of its mechanism.

Consider the explicitly prescribed stage family

$$
D_j=j+8,\quad r_j=D_j+1,\quad
W_j=(1^{D_j}0)^{k_j}(110)^{r_j}0^{e_j},
$$

where $k_j$ is any positive integer and $e_j\ge1$ balances the
complete multiplier in $[4/3,8/3)$. At a deep start with full prefix
$(t,O,E)$, the period bank is

$$
F(M)=\Delta[3^O(M+1)+E]+2^{t+D},\quad
\Delta=3^D-2^{D+1},\quad K=t+k(D+1)+2.
$$

It is the same one-period affine form as in L3100. The repeated period
adds an odd geometric content factor which primitive division removes.
The shallow bank at $q=t+k(D+1)$ is
$3^{O_q}M+3^{O_q}+E_q+4\cdot2^q$, of content nine and precision
$q+3r$. The content nine follows from the last deep zero:
$E_q=3^D E_{\rm before}+2^{q-1}$, so
$E_q+4\cdot2^q=3^D E_{\rm before}+9\cdot2^{q-1}$ has three-adic
valuation exactly two. Translating the original y-seed $z=M+1$
preserves both gcds.

For completeness put $m=3^D/2^{D+1}$ and let $\lambda$ be the
complete stage multiplier. The stage constant is

$$
c=1+\lambda\left[\frac{1-m^{-k}}{2(m-1)}+4m^{-k}\right]-5\cdot2^{-e}.
$$

Positivity follows from composition. Since $m>25/2$,
$c<1+(8/3)(1/23+8/25)<2$. Following the real affine word from y=4,
and writing $P_j$ for the complete prefix multiplier, gives
$z_j^{(4)}/P_j=4+\sum_{i<j}c_i/P_{i+1}<10$ because
$P_{i+1}\ge(4/3)^{i+1}$. This is an auxiliary real trajectory, not
an identification of the actual seed. The raw deep x-height is therefore
less than $11\cdot3^{O+D}$. At the shallow cut,
$z_q^{(4)}+4<m^k(z_j^{(4)}+1)<11m^kP_j$, which supplies the
shallow height estimate below.

With $\beta=\log_2 3$ and $P_j=3^{O_j}/2^{t_j}$, the surplus lower
bounds are

$$
s_{\rm deep}>k(D+1)+2-\beta D-\log_2P_j-\log_2 11,
$$

$$
s_{\rm shallow}>3(D+1)-k((\beta-1)D-1)
-\log_2P_j-\log_2(11/9).
$$

For $j\ge1$, the bound $\log_2P_j<j(3-\beta)$ makes the shallow bank useful when
$k_j\le2$ infinitely often and the deep bank useful when $k_j\ge4$
infinitely often. Eventual $k_j=3$ is treated by the rotation with
$\alpha=5\beta-7\in(1/2,1)$: the successive deficits have pair sum
at least $1-\alpha>0$, so their sum supplies unbounded margin.

This observation has no H1 overlap. The first 110 anchor in each stage
has depth two and is pd. Every later deep anchor of depth $D_i$ is at
distance at least $3r_{i-1}=3D_i$ from it, and all shallow depths are at
most two. Thus there are infinitely many depth-two pd times, independently
of the multiplicities. Finite segments can occur in H1, but the perpetual
stage hypotheses cannot cover a residual H1 tail.

The raw prefix estimate is base-three specific; at multiplier five the
same tape acquires $(5/3)^O$ in its prefix multiplier. A cut after
$s(D+1)+h$ actual deep letters, $0\le h\le D$, scales the entire
rotated original-seed form and its gcd by $3^{sD+h}$. It leaves the
primitive form and absolute precision unchanged. This is an exact cost
calculation, not a prohibition on switching periods.

The direct transfer to H1, choosing the anchor all-ones and single-deep
period banks, is covered by L3102: their complete contents are one and
$3^{d_{i-1}}$, and both surpluses tend to minus infinity on the diffuse
bounded-increment class. Other bank choices remain open.

## Remaining link and continuation

The exact unresolved input is arithmetic occurrence together with small
primitive height after the entire original prefix. Equal counts do not
force complements; fixed-phase balances cannot be arbitrarily long on
the diffuse class; sign, rank and index alone do not pay the prefix.
Actual integrality might exclude those formal words or force other
relations, but no such bridge is established here.

The 3x+1-specific available ingredient is
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453's pd-exit mass
comparison]] $2/5>\log_3(3/2)$ and positive carries. No conversion of
that mass into the required content or image-height estimate is known in
this argument. All signed identities themselves respect the cyclic
3x-1 and 5x+1 controls.

The tested successor is growing-phase primitive-image reduction, with
complete prefixes and admissible roots. A second precise question is
whether positive-integer integrality excludes the diffuse high-prefix-cost
class through an additional arithmetic relation. The present computations
provide a hard family for such a relation, not its proof.

The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/_index|growing primitive-image continuation]]
retains the exact complete-kernel identity, full-prefix content accounting,
and a counterexample to extending the nominal window horizon to all exact
precisions. Its global carry-kernel replacement has a proved weighted
integer ceiling and a repaired finite valuation-bit test. Its remaining
supplier is quantitative primitive height and nonzero selection on all H1,
including shallow bursts; neither rank nor saturation closes that gap.
