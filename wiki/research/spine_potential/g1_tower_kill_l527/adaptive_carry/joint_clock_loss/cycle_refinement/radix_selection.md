---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/radix_selection
desc: Whole-word compression, exact valuation forcing, finite controls and the remaining arithmetic selection problem.
tags: []
sources: []
created: 2026-10-27T23:44:25Z
updated: 2026-10-27T23:44:25Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/radix_selection

***

For the family of
[[theory/g1_tower/L8483_bounded_toll_radix_cycles/_index|L8483, which bounds every toll at fixed floor]],
let $t_h(K)$ count all updates plus the two boundary edges.
A sequence with $t_h(K)=o(K)$ for every fixed $h$ refutes L3789.
If L3789 holds at $(h,A)$, its necessary consequence within this
family is
$$
t_h(K)>\frac{.99K}{A+1+h\log_2 3}
$$
whenever the denominator is positive. The converse does not hold:
a bound within this family does not bound all generalized cycles.

## First tests

The native input set is
$$
h\in\{1,2,4,10,100\},\qquad
K=2^j+e,\quad 6\le j\le15,\quad e\in\{0,1,3,7\},
$$
subject to $K\ge h$ and $2^K>2\cdot3^h$.
It contains 192 cycles. The two control domains use $6\le j\le12$
and the analogous threshold, totaling 264 more cycles.

| h | t at K=32775 | Native mean, between rational decimal bounds |
| --- | --- | --- |
| 1 | 23636 | 1.211943745 and 1.211943746 |
| 2 | 16715 | 1.188839326 and 1.188839327 |
| 4 | 10510 | 1.150578191 and 1.150578192 |
| 10 | 4934 | 1.061441394 and 1.061441395 |
| 100 | 552 | -0.343379454 and -0.343379453 |

These finite values establish neither linear growth nor sublinear
growth. The evidence regenerates every stated input, all banks and
tolls, and its rational mean enclosure.

## Exact prefix forcing and its cost

Set both the closing toll and the first backwards toll equal to $1$,
require $d_{\rm end}=h$, and force the next removed valuation to be
at least $L\ge h$. The congruence is
$$
2^{K+h}\equiv s(2^h+q^h)\pmod{q^{h+L}}. \tag{1}
$$
Indeed multiplying the first backwards numerator by $q^h$ gives
$2^{K+h}-s2^h-sq^h$. Conversely (1) forces the closing numerator
to have valuation exactly $h$, since
$2^K-s\equiv s q^h2^{-h}\pmod{q^{h+L}}$.

For $q=3,5$, the order of $2$ modulo $q$ is $q-1$ and
$v_q(2^{q-1}-1)=1$. Elementary binomial lifting makes its order
modulo $q^M$ equal to $(q-1)q^{M-1}$. Thus each unit target has a
unique exponent modulo that order, found by lifting one digit at a time.

The tested floors are $h\in\{1,2,4,10\}$, the forced valuations are
$L\in\{h,h+2,h+4,h+6\}$, and each least residue for $K$ is tried
with zero, one or two additional orders. After the construction
threshold, 70 exponents at most 65536 are fully computed; 73 larger
candidates are deliberately outside the computation. For each
computed exponent the entire residual word is charged.

For example, the native case $h=4,L=6,K=45090$ has $t=14250$
and mean between 1.181999181 and 1.181999182.
The congruence gives no bound making $K$ small compared with the
valuation removed. Its exponentially growing modulus is not a proof
that least residues must be large. The missing input is a sequence
with favorable *actual* $K$ and compression through the whole path.

## Two plausible simplifications fail

The [[theory/g1_tower/L8484_radix_height_lower_bound/_index|one-step counterfamily]]
rules out a height-proportional update lower bound on unrestricted
banks. Only the special terminal banks from powers of two could
support the necessary lower bound for this family.

Also, fixing a native radix word and its boundary exponents leaves
no useful bank shift. If at least one update occurred, its interior
sums satisfy $A,B\ge h$. In
[[theory/g1_tower/L8482_two_boundary_word_minimum/_index|the exact whole-word parametrization]],
a unit shift changes the first toll by $2^{k_{\rm start}+B}$
and the last by $-3^{d_{\rm end}+A}$. But
$$
c_{\rm start}<3^h<4^h\le2^{k_{\rm start}+B},\qquad
c_{\rm end}<2\cdot3^h<3^{2h}\le3^{d_{\rm end}+A}.
$$
Every nonzero shift therefore makes a boundary toll nonpositive.
The admissible shift is unique for these fixed data.

## Next construction

Select entire bounded-toll interior words and vary their exponents
or boundary exponents. The congruence (1) is a residue tool, not a
compression estimate. A first comparison should charge the actual
least closing exponent, both paid boundary tolls and the entire
remaining word, and measure $K/t$ at increasing $K$ and fixed $h$.
The exact boundary optimizer makes this comparison possible without
an arbitrary bank cutoff. Producing a favorable sequence for every
$h$, or ruling it out by an appropriate uniform product bound,
remains open.
