---
name: research/spine_potential/g1_tower_kill_l527/periodic_structure/inverse_complements
desc: |
  Exact equal-clock complement decoding, the least-inverse bottleneck,
  and counterexamples to congruence-and-interval sufficiency.
tags: []
sources: []
created: 2026-10-28T23:23:54Z
updated: 2026-10-29T01:32:53Z
---

# research/spine_potential/g1_tower_kill_l527/periodic_structure/inverse_complements

***

The target [[theory/g1_tower/L10771_unbounded_depth_unit_toll_cycles/_index|L10771]]
remains open. A fresh equal-clock complement allows a growing number of
drops and new run-cofactor primes, so it is outside both
[[theory/g1_tower/L10772_bounded_drop_depth_obstruction/_index|the bounded-drop
obstruction]] and
[[theory/g1_tower/L10774_fixed_prime_run_cofactors/_index|the fixed-prime
obstruction]]. This page gives its exact closure interface and the missing
selection theorem. It asserts no existence or uniform exclusion of this family.

## Exact complement interface

Fix $Q=q^d$, sign $s$, floor $h$, and a seed $U$ of length $u$ and total
clock $N$. Put $X=2^N$, $Y=Q^u$, $g=X-Y$, $M=X+Y$, and require $sg>0$.
Let $V$ have the same length, clock and floor. Write $S_U,S_V$ for the
positive closure numerators of
[[theory/g1_tower/L10762_unit_toll_exact_closure/_index|L10762]].
Then $UV$ closes at a positive integer if and only if an integer $c$ satisfies

$$S_V=S_U+cM,\qquad
c\equiv-S_UX^{-1}\pmod{|g|}. \tag{1}$$

The source is $m=s(S_U+cX)/g$ and the intermediate bank is
$n=s(S_U+cY)/g$, so $c=s(m-n)$. The new factor $M$ is cancelled by the first
condition; the second cancels the old cofactor. Closure then supplies every
rotated integer bank, the natural unit conditions and exact valuations.
A positive rational periodic point is not enough.

Let $A=2^h$, $E=N-hu$ and $P_j=(Q^j-A^j)/(Q-A)$. Numerator extrema give

$$P_u\le S_V\le Q^{u-1}+A2^E P_{u-1}=:S_{\max}.$$

Consequently the possible $c$ lie in the finite interval

$$\left\lceil\frac{P_u-S_U}{M}\right\rceil
\le c\le
\left\lfloor\frac{S_{\max}-S_U}{M}\right\rfloor. \tag{2}$$

The interval and congruence do not characterize word numerators. A complete
decoder for a proposed $S_V$ is necessary. At remaining length $v>1$,
subtract $Q^{v-1}$ from the current numerator. The difference must be positive;
its valuation is the uniquely forced next letter $k$. Require $k\ge h$ and
enough remaining clock for $v-1$ letters, then divide the difference by $2^k$.
At length one require numerator one and put all remaining clock in that last
letter, again at least $h$. This follows inductively from
$S=Q^{v-1}+2^k S_{\mathrm{tail}}$; the tail numerator is odd.
The decoder is exact, not a heuristic residue filter.

The finite evidence verifies it on all 1360 words with
$Q\in\{3,5,9,81\}$, $1\le u\le4$, and letters in $\{1,2,3,4\}$.

## A one-run seed and its source class

Use the minimal-numerator seed

$$U=(h^{u-1},h+E),\qquad E\ge1,\quad S_U=P_u,$$

where the repeated $h$ denotes letters. The partner $V$ is unrestricted
apart from its length, clock and floor. For $B=Q-A>0$, put $H=2^E$.
The integer run valuation gives

$$Bm+s=A^u z,\qquad Yz-s=BHn,\qquad z>0\text{ odd}. \tag{3}$$

This uses only the final drop of $U$ and its preceding $u-1$ floor letters;
the preceding letter of $V$ need not be a drop. Equation (3) is equivalent to

$$Yz\equiv s+H\pmod{2H},\qquad A^u z\equiv s\pmod B. \tag{4}$$

The moduli are coprime, so (4) specifies one positive residue $z_0$ modulo
$2BH$. All positive choices have $z=z_0+2BHk$, $k\ge0$; the corresponding
$m,n$ increase by $2Xk,2Yk$. Thus $c=s(m-n)$ increases by $2|g|k$.
A segment furnished by (4) can start at a multiple of $q$; the natural
unit condition is guaranteed only if the entire partner closes.
The identity

$$|g|z=H(Bc+1)-1 \tag{5}$$

relates this enumeration to (1). For a distinct partner, its first above-floor
letter before the last, at zero-based position $j$, also gives
$v_2(c)=h(j+1)$. The first changed prefix has that valuation and every later
difference has strictly larger valuation. The evidence checks 4176 such
differences.

For $Q=3^d$, $d\ge256$, an actual positive integer cycle of this form must
satisfy, by
[[theory/g1_tower/L10773_equal_clock_small_inverse/_index|L10773]],

$$u>d^2,\qquad
0<\frac zH<
\frac1{Q\,2^{(h-1/2)(u-1)}}<1. \tag{6}$$

Thus $z$ must be the least positive residue $sY^{-1}\bmod H$. The bank
congruence in (4), the next binary digit fixing the exact valuation, and the
full decoder still have to hold. The general bound

$$z\le\frac{(H-1)Q^{u-1}(Q+AH)}{|X^2-Y^2|}
< (Q/A)^{2u-1}$$

holds for both signs and natural five under the positive-run hypotheses.
No large-depth numerical claim for five is imported.

## Two false-sufficiency witnesses

A general seed can pass both (1)'s old-cofactor condition and (2), in the
integer product clock window, while its proposed partner fails the decoder.
For $Q=27$, $h=1$, take

$$U=(6,2,10,5,1),\qquad 173\longmapsto149,\quad N=24,\quad c=24.$$

Here $S_U=17444273$, $g=2428309$, $M=31126123$, and the proposed partner
numerator is $764471225$, inside $[573955,22290111473]$.
The source formula returns the integer $173$, and
$27^5<2^{24}\le28^5$. Nevertheless the decoder forces the prefix
$(3,1,1,1)$ and leaves final numerator $11933903\ne1$.

A second fixture is $Q=9$, $29\mapsto19$ through

$$(1,2,5,2,2,1,5,1,3,2,1,1,1,18).$$

It has $N=45$, $c=10$, $S_U=5076088493939$,
$g=12307579633871$, $M=58061164543793$, and proposed partner numerator
$585687733931869$ in $[3268113205511,1559604369443099148265]$.
The forced prefix is $(2,2,1,1,3,1,5,1,1,2,2,1,1)$ and the final numerator
is $69299699\ne1$. Both segments have exact integer edges.
These are counterexamples to the relaxed sufficiency assertion, not to
(1) together with successful decoding, nor to the one-run target family.

## Exact finite scope of the fresh-partner tests

The two $Q=3$ rational seeds in the
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/return_blocks|return-block
fixtures]] have respective intervals $[0,8]$, $[-2,6]$ and old-cofactor
residues $1612$, $1608$ modulo $1631$. Neither admits any fresh equal-clock
partner, irrespective of how that partner is chosen.
The two $Q=9$, floor-two seeds there have intervals $[0,346]$, $[-8,338]$,
and residues $2497434493$, $2497434477$ modulo $2978678759$, again disjoint.
These conclusions are for the exact fixed seeds only.

The minimal-numerator seed is also checked for every
$d\in\{4,8,12\}$, $h\in\{1,2,4\}$, $u\in\{16,32,64,128\}$,
and $N=\lceil u\log_2(3^d)\rceil$. None of those 36 clocks passes (1)--(2).
Known native, negative-three and natural-five cycles recover five repeated
complements. These finite tests establish neither a distribution law nor
absence at other clocks.

## The live selection problem

The sufficient replacement sketch is: choose $d,u,N$ so that the least
inverse meets (4), (6), and (1)--(2); decode the resulting numerator into $V$;
then use exact closure and let $d$ grow for each fixed $h$.
The **open link** is a structural choice of those clocks for which every
obligation holds. Its relation to the unrestricted target is unknown;
no equivalence or strict weakening has been proved.

The first repair, explicit binomial inverse lifts, and its reduction to an
exact binary recurrence are recorded in
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/cofactor_repairs|the
cofactor analysis]]. The recurrence has no proved small-value or
word-decoding theorem. The
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/arithmetic_selection|arithmetic
selection tests]] retain exact continued-fraction endpoints and show that
distinct inverse factors can compose, while pure repetition fails. The
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/norm_repairs|norm
repairs]] exclude square numerators and fixed square classes at the stated
scopes. The next concrete test on the
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/_index|construction
page]] imposes the combined clock on distinct quotient cancellation, followed
by the smallness, bank and full-decoder conditions.
Neither modular solvability alone nor random-residue intuition supplies that
missing input.
