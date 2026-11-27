---
name: research/g0_cycles/dyadic_hole_lifting/complete_returns
desc: "Complete literal returns, fixed-division exclusion, an unguarded integer fold, and a uniform rotation-and-carry expansion with its exact remaining language gap."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-27T09:30:06Z
---

# research/g0_cycles/dyadic_hole_lifting/complete_returns

The [[research/g0_cycles/integer_return_cells/_index|integer return-cell
argument]] retains this complete coverage while replacing independent
clock counts by simultaneous inverse constraints. It provides an exact
anchor-based closure criterion and a positive forcing-tail estimate;
the uniform ordinary-source exclusion remains open. Its
[[theory/g0_cycles/L2438_w_return_finite_band/_index|restricted W consumer]]
also records an explicit finite-band exclusion with the continued-fraction
premise and both remaining W ranges stated.

Use b=2^H and the old holes
J_H={h in [b,2b):h=3 modulo four, 3h+1>=4b}, as in the
[[research/g0_cycles/dyadic_hole_lifting/_index|complete dyadic
reduction of L526]]. All statements about ordinary paths below
refer to positive odd integers under S(x)=oddpart(3x+1).
The path constructions and failure analyses are author-recorded.

## What a complete return contains

Every first return between old holes has exactly one initial
contiguous excursion in [2b,4b), then an old suffix below 2b.
Indeed, its first image (3h+1)/2 is in [2b,3b). Internal top
steps have exponents one or two, and the exit exponent is at
least two. After the exit, an old odd x with S(x)>=2b would
itself have exponent one, x=3 modulo four and 3x+1>=4b.
It would therefore already be an old hole. No second top
visit is possible before the first return.

This decomposition does not bound the old suffix. Compressing
the old forest must retain its entire exponent word, carry and
literal source guards.

There is nevertheless an effective bound on the contiguous top
part. The following auxiliary argument uses
[[theory/g1_tower/L328_rhin87_effective_measure/_index|qualified
L328]] and [[theory/g0_cycles/L368_locked_block_exclusion/_index|L368's
single-binade exclusion]], both at their retained standing.
An ordinary path confined to [B,2B), B=2^h and h>=1, has at
most 2h internal edges. The statement concerns one uninterrupted
visit to that binade, not a whole return with smaller states.

For h>=6, take contexts of length L=h. On such a context,
write E_t for the exponent prefix sum and
u_t=t log3-E_t log2. Since

\[
 \log(x_t/x_0)=u_t+
 \sum_{j<t}\log\left(1+\frac1{3x_j}\right),
\]

the range of the u_t is less than log2+eta, with
eta=h/(3B). The h+1 residues t log3 modulo log2 are
separated on the circle by more than eta. For 6<=h<=127,
this follows from exact comparisons for d=1,...,h and the
two neighboring powers 2^p around 3^d:

\[
 \frac{\max(3^d,2^p)}{\min(3^d,2^p)}>
                  \frac{3B}{3B-h}>\exp(\eta).
\]

For h>=128, L328 supplies separation greater than
1/(720h^14), which exceeds eta because 2^h>240h^15.
The latter follows from the exact base comparison at 128
and 2*128^15>129^15. All these finite integer inputs are
checked by the evidence.

If the range of the u_t were at least log2, its maximum
and minimum would give two residues separated by at most
eta. Thus the range is less than log2. Choose its unique
minimum: the lifts of all residues into the following
interval of width log2 are then fixed, and u_0=0 fixes
their common translation. There are at most h+1 possible
complete exponent contexts.

Two equal contexts ending at distinct ordinary y,y' in
[B,2B) would imply
2^E(y-y')=3^h(x-x'), hence 3^h divides y-y'. This is
impossible because 0<abs(y-y')<B<3^h. Endpoints are
distinct by L368: a repeat in a confined path would give
a nontrivial single-binade cycle. A path with N>=h edges
has N-h+1 contexts, so N-h+1<=h+1 and N<=2h.
For h=1,...,5 the complete finite odd graphs directly
give the same bound. Consequently a complete old-hole
return has at most 2H+3 top states. Its old suffix is
still uncontrolled by this argument.

## The complete alphabet through three physical steps

There are exactly four possible word types:

| Type | Exponent word | Affine map |
| --- | --- | --- |
| P | (1,2) | (9h+5)/8 |
| Q | (1,1,3) | (27h+19)/32 |
| D | (1,2,2) | (27h+23)/32 |
| R | (1,3,1) | (27h+31)/32 |

A one-step return is impossible. For two steps the first
exponent is one; a second one overshoots the old interval,
whereas an exponent at least three lands below every hole.
For three steps write (1,a,c), E=1+a+c. The endpoint is

\[
 h'=\frac{27h+15+2^{a+1}}{2^E}.
\]

An integer hole has h>=(4b+1)/3. If E<=4 then h'>2b. If
E>=6, c>=1 and h<=2b-1 give

\[
 h'\le\frac{27h+15}{64}+\frac12
       \le\frac{27b+10}{32}<\frac{4b+1}{3}.
\]

Thus E=5, giving exactly Q,D,R. These are a classification
of short returns, not a classification of the full graph.

For an old hole h, D occurs exactly when

\[
           h\equiv107\pmod {128},\qquad81h\ge128b-101.
\]

The congruence supplies all three exact valuations and a final
state congruent to three modulo four. The second intermediate
state is one modulo four, so is not an earlier hole; it can be
old or top. The inequality is precisely the final hole test.
Examples are 107→161→121→91 at H=6 and
235→353→265→199 at H=7. The latter has two top states.
Counting this residue in [(128b-101)/81,2b) gives
17b/5184+O(1) D edges in the whole finite graph. This count
does not bound the D frequency of any closed cycle.

The distinct Q and R carries remain essential. At H=8,
439→659→989→371 has carry 19, while
467→701→263→395 has carry 31. In particular
32(395-371)-27(467-439)=12. The D decoration is an additional
translation, not a reason to erase the Q/R distinction.

The [[theory/g0_cycles/L2430_complete_short_return_fold/_index|complete
short-return fold]] handles P,Q,D,R,V in the common coordinate
U=(h+5)/4. Above T=(8z+10)/9 it replaces Q,D,R inputs by
(3U-1)/4,3U/4,(3U+6)/4 respectively. Distinct residue classes
preserve ordinary integrality and both incident equations, including
inserted V vertices. The folded ranks rotate, and their width is
less than 4m/27. Every new carry remains in the full tile language.

Its full-context bound p(l)<17(l+1)(15/2)^(l/2) is too large for
the available minimum comparison. This is a limitation of that
upper-bound consumer, not a lower bound on the actual language.
Exact mechanical-factor counts still leave 90 finite numerical
candidates as well as an unclosed infinite tail. The signed gap
equations induce a three-piece permutation, not another rank rotation.
These author-recorded results leave the short-class exclusion open.

## Arbitrarily deep ordinary paths in both endpoint directions

Fix k>=3. There is a unique r_>=0 such that

\[
 1<R_-:=\frac{2^{k+r_-+1}}{3^{r_-+2}}<3/2.
\]

To obtain it, start at 2^(k+1)/9 and repeatedly multiply by
2/3, stopping just before falling below one. Equality is
impossible. Set r_+=r_-+1; then 2/3<R_+<1. For either
choice r, select a positive integer t in the residue class

\[
 2^{k+r+3}t\equiv2^{k+1}+5\pmod9.
\]

Put z=2^(r+2)t-1 and define

\[
 h=\frac{2^{k+1}z-5}{9},\quad
 z_j=2^{r+2-j}3^jt-1\ (0\le j\le r),\quad y=z_r.
\]

The path is h→(3h+1)/2→z_0→...→z_r, with complete
word W(k,r)=(1,k,1^r) and carry

\[
 K=r+2,\quad E=k+r+1,\quad
 C=(2^{k+1}+5)3^r-2^{k+r+1}.                                    \tag{1}
\]

Here is an explicit nonempty selection interval, so the
construction does not replace ordinary integrality by a real
trajectory. Choose t in that residue class with L<=t<U, where

\[
 L=\max\left\{\frac{12b+2+2^{k+1}}{2^{k+r+3}},
                    \frac{4b+2}{12\,3^r}\right\},\qquad
 U=\min\left\{\frac{18b+2^{k+1}+5}{2^{k+r+3}},
                    \frac{2b+1}{4\,3^r}\right\}.               \tag{2}
\]

The slopes of h and y as functions of t have ratio R.
Since 2/3<R<3/2, U-L grows linearly with b with positive
coefficient. Thus every sufficiently large dyadic height has
an admissible t modulo nine. Both endpoints are then holes.
The congruence makes h integral and h=3 modulo four. The
identity 3((3h+1)/2)+1=2^k z gives exact exponent k.
Every z_j is odd, and for j<r it is three modulo four with
3z_j+1=2z_(j+1), giving exact exponent one.

The z_j increase to y<2b, and before y they satisfy
3z_j+1<=2y<4b. None is an earlier hole. Thus this is a
genuine first return with exactly one top state. Its minimum
is z, and

\[
 \frac zb<\frac{18+5/b}{2^{k+1}}.
\]

As k grows, r grows without bound and this relative minimum
tends to zero, choosing a sufficiently large H for each k.
Any fixed absolute lower bound on the states can also be met
by increasing H with k fixed.

For r_+ the slope of the return is 1/R_+>1 and C>0, so
y>h. For r_- it is less than one, so y<h for sufficiently
large representatives. Depth alone therefore cannot be
charged to a decrease of the return endpoint. Even the guard
4h-3y>=3 survives at arbitrarily large k in the rising
family: infinitely many R_- exceed 9/8, hence R_+>3/4.
Indeed, if R_-<=9/8 at k, its value at k+1 is
(4/3)R_->4/3; otherwise k already works.

Concrete exact examples are:

- H=8, k=4, r=3, t=4:
  451→677→127→191→287→431, with K=5, E=8, C=743.
- H=12, k=6, r=6, t=2:
  7267→10901→511→767→1151→1727→2591→3887→5831,
  with K=8, E=13, C=88765.
- H=14, k=5, r=5, t=30:
  27299→40949→3839→5759→8639→12959→19439→29159,
  with K=7, E=11, C=14719. It rises, its minimum is below b/4,
  and 4*27299-3*29159=21719.

These are unclosed ordinary paths, not countercycles.

## Repair by closing the whole word

[[theory/g0_cycles/L2911_fixed_division_return_exclusion/_index|L2911]]
excludes every cycle made of W(k,r_i) with one fixed k and
arbitrary r_i, conditionally on qualified L328. It does not
try to bound the depths of individual paths. Hole width
forces at most two adjacent r values. Ordered input and
output branches make their cyclic word mechanical; a swap
then forces the whole conductor to divide 2^(k-1)-1. The
effective logarithm bound and a complete finite remainder
contradict that divisibility.

[[theory/g0_cycles/L2912_fixed_division_path_bound/_index|L2912]]
also bounds every unclosed ordinary run with one fixed k. Its return
length is at most 2 ceil(2H/(3(k-1))) and its physical length at most
5H, with the same L328 qualification. The affine centering makes
short complete contexts lifts of one rotation. Separated residues
give at most L+1 contexts, while repeated contexts would force two
distinct integer endpoints to differ by a multiple of 3^S larger
than the hole interval.

If a whole W-family cycle changes k at d cyclic positions, this
gives K<=5Hd. The ordinary size bound below then gives
K<d(70+115 log_2 K), hence K<512d log_2(4d). For d=2,
K<2900; a complete period-to-minimum bound gives m<=860946,
and the retained complete stopping check below that minimum excludes
the remainder. Thus any surviving W-family cycle has d>=3. This
uses arbitrarily long complete return words and is uniform in height;
it supplies no upper bound on the number of changes.

The same geometric reduction does not make k constant. At
H=18 the two-word rational cycle

\[
 W(12,17)W(14,20),\quad K=41,\quad E=65,
 \quad\Delta=420491770248316829
\]

has hole values

\[
 h_0=\frac{155847245234497835317303}{\Delta},\qquad
 h_1=\frac{169109472025724886276151}{\Delta}.
\]

Every state is positive and exceeds three, every literal
2-adic valuation is correct, and both are first returns with
one top state and a wholly old increasing suffix. The two
holes satisfy h_max/h_min<4/3 and 4h_min-3h_max>3. Their
word is primitive. They are rational, not ordinary integer,
values. This refutes a geometric constant-k supplier under
these guards, while leaving an integer-only supplier open.

Ordinary integrality nevertheless supplies another uniform
constraint on the changing-k family. More generally, suppose
a hypothetical ordinary full-return cycle has only exponent-one
steps in each old suffix after its top exit. Write m for its
least physical state and X for its greatest. The minimum is
an old landing: top states exceed every hole, and the old
suffixes increase. If that landing takes r exponent-one steps
to its next hole y, then

\[
 m+1=2^{r+2}t,\qquad y+1=4\,3^r t,\qquad t\in\mathbb Z_{>0}.
\]

The extra factor four follows from y=3 modulo four. Since
3^5<2^8 and t>=1, these formulas give the exact inequality

\[
                   64(y+1)^5\le(m+1)^8.                       \tag{3}
\]

Also y>4b/3 and X<4b<3(y+1). Hence
64X^5<243(m+1)^8, in particular X<2(m+1)^(8/5).
This includes arbitrary changing-k W words; it also allows
an arbitrary contiguous top excursion. It assumes that the
entire old suffix is increasing, and says nothing about an
old suffix containing further divisions above one.

With qualified L328, the cycle product gives
0<Lambda<=K/(3m), while
Lambda>log2/(360K^(133/10)). Thus m<240K^(143/10),
and consequently X<2^14 K^23. In particular H<14+23 log_2 K.
This polynomial size bound uses ordinary t>=1. The displayed
rational changing-k control violates 64X^5<243(m+1)^8;
its literal 2-adic valuations alone do not supply that premise.
The evidence checks both this failure and (3) on the ordinary
parametric examples. A sufficiently small complete context
language could now contradict integer spacing within this
polynomial range. Such a language bound and its finite
remainder remain unproved; the size bound is not a cycle
exclusion or a geometric constant-k theorem.

The exact changed-k recurrence shows what an integer
argument must retain. Write h_i=4v_i-1, and in a cyclic
W(k_i,r_i) sequence put v_i=3^(r_(i-1))t_i. Exact valuations
make h_i=3 modulo eight, hence every t_i is an odd integer when
the cyclic source is ordinary. In the open return construction (2),
t may be even because its last hole need not begin another W return.
Then

\[
 2^{k_i+r_i+1}t_{i+1}
 =3^{r_{i-1}+2}t_i+2^{k_i-1}-1.                                \tag{4}
\]

The varying Mersenne offset in (4) cannot be replaced by
unit forcing or cancelled independently of the source. No
uniform cyclic exclusion or integral decreasing target has
been deduced from it. A proposed continuation must use one closed
ordinary source to control the changing offsets jointly;
separate local lifts and real hole ordering fail to do that.

The rational P,R,R word at H=3 has full conductor 1631 and
carry 18277, with gcd seven. Yet its varying offsets are one
and three, whose gcd is one. Every literal return holds and
the t>=1 and polynomial size inequalities hold as real
inequalities. Thus a proposed word-level bound
gcd(Delta,C) dividing gcd(2^(k_i-1)-1) is false in that
rational domain. This P/R diagnostic is already ordinarily
excluded by L2281; it is not a new surviving integer family.

## An integral expansion for a changing-division family

A complementary physical-word count handles uniformly large, changing exits.
[[theory/g0_cycles/L2431_large_exit_w_cycle_exclusion/_index|L2431]]
excludes every common-height W cycle with all r>=24, in particular those
with all k>=17, without an upper bound on k or r. Put q=k-1 and s=r+2.
The ordinary reset and endpoint coordinates
give (s-1)log_2(3/2)<q<s log_2(3/2)+1, so an observed run length s allows
at most two exit labels. All s are at least 26. In a complete physical
context only the last exit lacks its following run; retaining its H+3
possible labels gives p(l)<=(H+3)f_l/2, where
f_l=f_(l-1)+2f_(l-26) and f_l<=7(28/25)^l.

The integer landing parameter supplies 64X^5<243(m+1)^8. Opposing this
height bound and complete-context spacing with L2921's minimum bound,
the finite continued-fraction certificate and a complete five-pair remainder
excludes the class. No carry-order or fold-count premise is needed. Thus
every surviving whole W cycle has some k<=16.

[[theory/g0_cycles/L2432_short_w_return_frequency/_index|L2432]] strengthens
this to a frequency constraint: the number S of returns with r<=23 must
satisfy 2048S>K. A positive renewal weight on each short gap encodes the
complete physical language, retaining both partial boundary runs and the
last exit label. Global averaging selects at least half the windows with
small short-gap counts; it does not bound every window. The weighted count
and ordinary spacing exclude the infinite range. After explicit period
reductions, windows containing no short start give a sharper count and a
complete finite remainder. The frequency is per physical odd step, not
per return. The proof uses the same ordinary height comparison and the
held minimum and continued-fraction bounds.

Thus the next W-family link is an arithmetic restriction on frequent short
returns, rather than existence or positive frequency of one. Their
placement and interaction with long returns remain uncontrolled, as do
arbitrary old suffixes with further divisions. These two author results
supply no whole-target coverage.

Write V=(1,3,1,1)=W(3,2). Its h-row has the same multiplier
and denominator as PP, but the carries are 125 and 85, so
V cannot simply be replaced by PP at ordinary endpoints.
There is an exact integral repair in w=(h+5)/8:

\[
 P(w)=9w/8,\quad R(w)=(27w+7)/32,\quad V(w)=(81w+5)/64,
\]

\[
 A(w)=(9w+5)/8,\quad B(w)=(9w-5)/8,\quad V=B\circ A.
\]

Every source hole of these forms is three modulo eight. A V
source in w is eleven modulo 64, so its inserted A(w) is an
ordinary integer, five modulo eight, strictly between the V
endpoints. These inserted points are distinct from all physical
hole coordinates, which are zero or three modulo eight.

[[theory/g0_cycles/L2913_guarded_integral_domino_bound/_index|L2913]]
uses this actual integer expansion under 4h_min-3h_max>=19.
The expanded up rows P,A,B preserve their collective arithmetic
order; the guard separates them from R. The resulting binary
skeleton rotates. Ordinary closure supplies 9/22<c/n<1/2,
so its up runs have length one or two. Each AB must fill one
double-up slot. The full length-l context language is therefore
bounded by (l+3)2^(l-2 floor(9l/22)+1), without restricting
the number of V labels. Ordinary endpoint spacing and qualified
L328 give n<2^34 and K<5*2^33. Hercher's published all-m
floor, with its separately retained computational qualification,
excludes this guarded family. This extends beyond the P/Q/R
alphabet; it does not supply the guard or all return types.

The first test of an automatic guard supplier fails. Start with
the length-61 mechanical word of slope 25/61, exchange positions
2 and 3, and replace its initial PP by V. Its primitive rational
cycle at H=12 has K=147,E=233 and satisfies every literal
first-return guard, min t>200 and 64X^5<243(m+1)^8. However
4h_min-3h_max<0 and its expanded ranks do not rotate. Its
expanded word begins A,B,P,R,R, exposing both a triple-up run
and adjacent R rows. The exact word and all rows are reconstructed
by L2913's evidence. Thus t>=1 and the size bound alone do not
supply the original ordering premise. An integral fold nevertheless
provides another ordered representation of every ordinary source.

## An unguarded integer fold, with every decoration retained

[[theory/g0_cycles/L2914_unguarded_integral_return_fold/_index|L2914]]
replaces each expanded vertex w>(8z+5)/9, where z is the largest
expanded vertex, by 3(w+1)/4. Such a vertex is necessarily an R
input, so its new value is an integer, five modulo eight and zero
modulo three. It cannot collide with a physical coordinate or an
old B input. The transformed spread satisfies 4a'-3z'>3. Residue
order and integer rounding then prove rank rotation without the
source guard used by L2913.

Two additional down rows are necessary:

\[
                  D(w)=(27w+24)/32,\qquad E(w)=(27w+9)/32.
\]

Here D is an auxiliary label, distinct from the physical return
(1,2,2) in the short-alphabet table. Locally PR becomes DB and
VR, expanded as ABR, becomes AEB. The full language is tiled by
P,R,AB,DB,AEB. If f vertices are folded, replacing DB by RP and
AEB by PRP changes at most 3f positions and preserves the mechanical
binary skeleton. Thus its complete context count satisfies

\[
 p(l)\le(l+3)2^{l-2\lfloor9l/22\rfloor+1}+3fl.
\]

With f<=18000000, the retained exact tail and qualified L328 give
n<2^34 and K<5*2^33. The separate published all-m period floor
then excludes that class at its retained source qualification.
No bound on f is proved for every ordinary cycle. The abstract
tiling matrices permit at least 2^c decorations for c down rows;
this is not a realization theorem or the complexity of one cycle.
It explains exactly why the former double-up-slot count alone
cannot handle the full new language.

The ordinary paths PR at H7 and VR at H15 check the DB and AEB
substitutions, with the latter meeting the cutoff exactly. Both
rational controls also fold to rank rotations, but remain
nonintegral. Counting the entire larger language gives the uniform
consumer below; it preserves the ordinary spacing requirement.

## One integral graph for all W returns

[[theory/g0_cycles/L2915_integral_rotation_carry_expansion/_index|L2915]]
provides an expansion for every W(k,r), retaining its unbounded
Mersenne carry. Set q=k-1, s=r+2, Z=9(h+1)/4 and
I_H=[3b,6b). The exact rows are

\[
 C_q(Z)=Z-1+\operatorname{lowbit}(Z-1),\qquad
 F_H(u)=\begin{cases}3u/2&u<4b,\\3u/4&u\ge4b.\end{cases}
\]

Each closed-source return gives C_q followed by s integral F_H
rows, exactly q dividing by four, ending at the first odd vertex.
The guarded converse reconstructs the physical return. A primitive
cycle with n returns and K physical odd steps expands to N=K+n
distinct ordinary vertices. Equal complete contexts with J homogeneous
rows force a nonzero terminal difference divisible by 3^J. Therefore
a context bound p_H(L)<N together with 3^floor(2L/3)>3b would
exclude it. No such uniform decorated-language bound is held.

The first ordering attempt meets an exact obstruction. Two ordinary
H19 paths have nested carry intervals [1769408,1769472] and
[1769462,1769464], reversing their endpoint order. Following the
inner trajectory below the outer homogeneous guide gives the gap
cycle 8,12,9,8: precisely the negative-reset 3x-1 control. The
remaining interaction is when the outer guide exhausts its finite
power of two, or the two paths straddle the normalization cut.
Dyadic nesting alone supplies no decreasing rank. All q labels
and the exact division-count guard remain essential.

## Remaining complete-return coverage

More general returns also contain arbitrary old suffixes.
For example the first return from 691 at H=9 has K=29,
E=46 and C=3171536304606263, violating K<=2H+10. Its
complete path is reconstructed by the evidence. This does
not contradict [[theory/g0_cycles/L2910_dyadic_return_dwell_and_single_defect/_index|L2910's
P/Q-run bound or its P/Q/R defect bound]]: that alphabet is
a strict restriction. Even closing the changing-k family
would leave general old suffixes outside its coverage.

The strongest whole-target obligation is still uniform
acyclicity of an exact integer return graph. The descent state
construction below supplies a representation covering these old
suffixes, without asserting that they belong to W. Neither it
nor the path controls supplies acyclicity. The
[[research/g0_cycles/dyadic_hole_lifting/evidence/_index|exact
evidence]] replays the short and deep-return witnesses, a complete H<=10
short-word comparison, the parametric first tests and the
four signed or changed-multiplier cycle controls. No finite
census is used as uniform coverage.

## The full six-row language and its complete restricted exclusion

[[theory/g0_cycles/L2916_full_fold_language_consumer/_index|L2916]]
counts every P,R,AB,DB,AEB decoration over the mechanical binary
skeleton. With v=(3,2), the one-up and two-up transfer matrices
satisfy M1 v<=(5/2)v and M2 v<=4v. Keeping complete boundary
gaps and using c/n>9/22 gives

    p(l)<26(l+7)25000^(l/22).

There is no fold-count restriction. For Q_t=26(22t+7)25000^t,
n>Q_t implies folded width at least 3^(53t) and physical minimum
m>(27/2)3^(53t). In particular, n>=N0=25000^50 forces
m>n^(11/2). These are unconditional structural consequences.
Exact rational logarithm intervals and 203 upper convergents
exclude 36000000<n<=N0 without a transcendence premise.

The direct three-state tile count in
[[theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/grammar|L2920]]
sharpens this to p(l)<(16/5)(l+1)25000^(l/22), retaining every
decoration. Together with exact short-context counts, it makes A/K
an upper regular convergent for every expanded period n>=30.

[[theory/g0_cycles/L2919_explicit_one_sided_log_bound/_index|L2919]]
proves the explicit one-sided bound

    Lambda=c log(4/3)-n log(9/8)
      >(37/42)exp(-12288)n^(-14/3),

for n>=2^65536, 0<c<n/2 and Lambda>0. Its symmetric rational
integrals have exactly cleared denominators and a positive residue;
their negative error forces a nonzero integer against the positive
unit-forcing defect. Every constant is explicit, and no external
effective logarithm estimate is assumed.

The full grammar also gives m>n^(229/40) for n>=25000^602.
Opposing these bounds excludes n>=2^327680. Exact rational
logarithm intervals fix 191335 continued-fraction digits and
exclude every remaining n>=30; the small range forces m<=1192
and is excluded by exact ordinary descent. Thus
[[theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/_index|L2920]]
excludes the whole literal P/R/V return class at one common
J_H, with all odd states below4b and no fold-count restriction.
It is author-recorded, tier0. Rhin and Hercher inputs are not
premises of this exclusion. Other literal returns and the complete
descent-state graph remain outside its scope.

The same finite continued-fraction certificate supplies
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|an all-height
one-sided sector bound]]:

    Lambda>2^(-18433)n^(-14/3),

for every integer n>=1, 0<c<n/2 and positive Lambda. Reducing
(3n+2c)/(2n+c) preserves the bound, so no coprimality premise is
needed. Every hypothetical nontrivial positive integer cycle has
minimum m>=33 by fifteen exact descents, and therefore
3/2<A/K<8/5. Substituting n=2K-A and c=2A-3K yields

    m<(2^18433/3)K^(17/3).

This author-recorded bound is available for other cycle consumers
without a published logarithm premise. Its constant is large. It
does not supply the relation between the minimum and the largest
state for arbitrary old suffixes, or the complete language bound
needed below.

## A clocked carry representation of the whole target

[[theory/g0_cycles/L2917_local_maximum_carry_graph/_index|L2917]]
uses every odd descent state x=1 mod4, with v=3(x+1)/2 an odd
multiple of three. Write v-1=2^q l and l+1=2^s t with l,t
odd. Its next descent state has coordinate 3^s t. This partitions
every positive cycle into physical words (q+1,1^(s-1)); no old
suffix or primitive-total parity is omitted.

Normalize v to U=2^a v in [3b,6b). The reset is

    Y=(U-2^a+2^(a+q))/2^epsilon,

where epsilon=1 exactly when the numerator reaches 6b. Follow
it by exactly s homogeneous rows F(u)=3u/2 below4b or3u/4
above. All rows are integral exactly when the next descent state
is also below6b. The graph is thus an exact whole-target
representation, whose nontrivial acyclicity is equivalent to L526.

Unlike the W expansion, its expanded values can coincide. On the
ordinary path 9,7,11,17,13,5,1 at H3, the physical states11
and5 both normalize to36, but take different next rows. The
complete word must retain the clocks and reset labels (a,q,epsilon).

The alias obstruction has an exact long-context repair. Two equal
complete contexts containing a reset cannot have equal endpoints:
injectivity transports an equality to the reset, repeating the
same physical descent state in a primitive cycle. Also every
clock s satisfies 3^s<6b. Thus any L with 3^floor(L/2)>3b
is longer than every homogeneous clock, so every length-L
window contains a reset. For N=K+n expanded positions, the
whole-target spacing consumer is therefore

    p_H(L)<N,       3^floor(L/2)>3b.

No multiplicity loss is needed in this decisive comparison.
The complete labelled-language bound is missing. A polynomial
minimum bound does not supply a polynomial maximum or height
bound for this unrestricted representation. A successful route
must control these jointly or find another closed-source rank.

The [[theory/g0_cycles/L2433_reset_avoiding_cut/_index|reset-avoiding
cut lemma]] supplies a source-dependent operation when
Lambda=A log2-K log3<log2. The projected reset arcs have total
length Lambda, so a cut outside their union removes every reset
wrap while preserving integral rows. For a descent gap s and
clocks a,a', the exit label satisfies

    q=D+(a'-a), D in {floor(s log_2(3/2)),ceil(s log_2(3/2))}.

The full normalized affine language must still retain its clocks.
With R=max a-min a the physical height obeys
X+1<(4/3)2^R(m+1)^(8/5). No useful uniform bound on R or the
complete clock word is supplied. Exact rational controls preserve
large clock ranges after all reset wraps are removed. The ordinary
9->7->11->17 path refutes dropping the clock correction, and
the alias of physical 11 and 5 persists for every cut. The lemma
is author-recorded and does not give whole-target acyclicity.

## What finite clock comparisons cannot force

[[theory/g0_cycles/L2918_unbounded_post_cut_paths/_index|L2918]]
constructs, for every M, two disjoint ordinary W paths that
straddle the normalization cut when one clock expires and then
each continue through M further legal returns. A height-independent
bounded merge-or-exit rule is therefore false. The paths do not
close, and the result leaves height-dependent and closed-source
arguments open. Every odd-terminal W return ends with division
by four; its reset loses exactly s binary ones. Around a cycle,
the total homogeneous popcount gain must equal K, an identity
which supplies no strict rank. The remaining tool must couple
all regenerated guides around one ordinary closed source.
