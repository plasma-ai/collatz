---
name: theory/g0_cycles/L13059_paired_aggregate_run_budget/_argument
desc: "Local integer prices, the open aggregate step, and its complete conditional consumer."
tags: []
sources: []
created: 2026-10-30T08:58:42Z
updated: 2026-10-30T11:49:46Z
---

# theory/g0_cycles/L13059_paired_aggregate_run_budget/_argument

This is the author-recorded partial argument for [L13059](_index.md).
The aggregate inequality itself remains open.

## Local run arithmetic

Labels $0,1,2$ denote the exponent blocks $22,122,1122$.
The native domains in $z=(x-1)/18$ are $0\pmod {16}$,
$13\pmod {32}$, and $11\pmod {64}$, respectively. Put $y=17z+5$.
Then

$$F_0:y\mapsto\frac{9y+35}{16},\qquad
F_1:y\mapsto\frac{27y+42}{32},\qquad
F_2:y\mapsto\frac{81y}{64}.\tag{1}$$

A run of $r$ consecutive label-two blocks requires $64^r\mid y$.
For a positive ordinary input, $y\ge64^r$, and its endpoint is
at most $y^a$, where $a=\log(81)/\log(64)>1$. Both other
maps decrease $y$ for positive integer $z$. Starting at a minimum,
the start of the $i$th expanding run is therefore at most
$y_0^{a^{i-1}}$. If there are $t$ runs, then

$$r_{\rm total}\le\frac{\log_2y_0}{6}
       \sum_{i=0}^{t-1}a^i.\tag{2}$$

This is a local bound with a growing dependence on $t$, not the
proposed estimate $r_{\rm total}\le2\log_2y_0$.

Write a descending word $d$ as
$y\mapsto(3^k y+c_d)/2^b$. Appending its label $j=0,1$
updates $c_d$ by $3^{2+j}c_d+2^b c_j$, with $c_0=35,c_1=42$.
If a run starts at $y_i=64^{r_i}q_i$, its following descent and
the next expanding run satisfy the exact integer equation

$$2^{b+6r_{i+1}}q_{i+1}
 =3^{4r_i+k}q_i+c_d.\tag{3}$$

The final descent instead ends at the actual return value. No quotient
is reset to a fresh residue representative. Equation (3) exposes the
missing estimate: cancellation with $c_d$ can regenerate dyadic
valuation. A single label-zero reset after a nonempty run gives
ternary valuation zero, and a single label-one reset gives valuation
one. Thus the ternary valuation accumulated during expansion is not a
conserved nonnegative budget either.

## Conditional exclusion of the whole branch

Assume the aggregate bound stated in L13059. A primitive cycle rooted
at its least block state is a first return with equality. For $z\ge11$,
the actual multiplicative factor in $z$ is at most $14/11$ for
label two and at most $149/176$ for either descending label. Since

$$\frac{14}{11}\left(\frac{149}{176}\right)^2<1,$$

closure forces $s<2r$, where $s$ counts descending blocks. Hence its
block period satisfies $B<3r$. If $m=18z_0+1$ is the least odd
state, $y_0=(17m+73)/18\le m$. The proposed bound gives
$B<6\log_2m$.

L328's qualified height consequence gives $m<256K^{15}$, and
$K\le4B$, so $\log_2m<38+15\log_2B$. L12550's
author-recorded floor gives $B\ge2048$. Consequently

$$B<228+90\log_2B<B.\tag{4}$$

The last inequality holds at $B=2048$, where its middle expression
is 1218, and persists because its derivative is $90/(B\log2)<1$.
This is a complete conditional consumer for all periods. It leaves
the ordinary aggregate hypothesis, particularly zero return, unpaid.

For a strict first return the endpoint is at least $(9/16)z_0$.
Using $(149/176)^4<9/16$ in the same product comparison gives
$s\le2r+3$ and $T\le3r+3$.

There is also a limited unconditional consequence of (2), at the
same qualified height and period-floor standing. Every hypothetical
cycle has at least fourteen expanding runs. Indeed $a<317/300$,
as $81^{300}<64^{317}$. For $t\le13$, (2) and $B<3r$ imply

$$2B<(38+15\log_2B)\sum_{i=0}^{12}(317/300)^i,$$

whereas $203\sum_{i=0}^{12}(317/300)^i<4096$.
The ratio $2B/(38+15\log_2B)$ increases for $B\ge2048$,
giving a contradiction. In L13058's certified continued-fraction
range, $m<9(4880)B^2<2^{16}B^2$ instead. The exact inequality
$38\sum_{i=0}^{34}(317/300)^i<4096$ then forces at least
thirty-six expanding runs. Neither observation bounds $t$ above.

## An exact first-return cover

For a prefix write $F_w(z)=(Qz+\tau)/P$, where $P=2^A$,
$Q=3^K$, and let $r_w$ be its least residue modulo $P$.
Retain an upper bound $U$ on the original root, initially infinite.
It is the intersection of all earlier strict minimum inequalities.
When $D=P-Q>0$, the first returns in this cylinder are exactly

$$z\equiv r_w\pmod P,\qquad
 \max(11,\lceil\tau/D\rceil)\le z\le U.\tag{5}$$

The ceiling includes $z=\tau/D$, an exact zero return. Continuing
instead requires $z\le\lfloor(\tau-1)/D\rfloor$, which updates
$U$. If $Q>P$, this prefix has no return and imposes no upper bound.
The least integer lift in each interval decides whether it is empty.

For a next block of mass $b$, translation $t$, and domain $c$,
put $e=(Qr_w+\tau)/P$. The exact update is

$$h=(c-e)Q^{-1}\bmod2^b,\qquad
 r_{wj}=r_w+Ph,\quad
 (P,Q,\tau)\mapsto(2^bP,3^{2+j}Q,3^{2+j}\tau+Pt).\tag{6}$$

Thus every wrap and every prefix refers to the same integer root.
A return beginning with label zero or one ends after that single
descending block and has $r=0$, so its aggregate bound is automatic.
Every other first return begins with label two.
At each return word the aggregate inequality is weakest at its
least admitted input; all larger admitted roots have the same $r$.
The exact tree through eighteen blocks contains 1,871,089 prefixes
and 327,813 nonempty first-return words beginning with label two.
Every such least input passes
L13059, and even $64^r\le17z_0+5$ in that finite range.
There is no zero return in the checked range. Neither stronger
inequality nor termination of the growing tree is asserted uniformly.
Direct enumeration without pruning reproduces the smaller cover.

The endpoint drop gives a second exact description, but no new
independent condition. With $d=z-F_w(z)$, one has

$$Pd=Dz-\tau,\qquad
d\equiv-\tau P^{-1}\pmod D,\qquad
z=\frac{Pd+\tau}{D}.\tag{7}$$

The zero-return condition is precisely $D\mid\tau$. Switching
from the input residue to (7) leaves that same periodic equation.

## Controls against unjustified aggregation

The positive rational cycle with word $(21)^{17}1^7$ has minimum

$$z_0=
\frac{6970454087972381648519556460432186202433290891428092209645496981221}
{474199184609689569410529577412977336202591658824477845416304511503}.$$

Every proper block state exceeds this root. It satisfies
$11<z_0<251/17$, hence $192<17z_0+5<256$. There are seventeen
expansions, so $2^{17}>(17z_0+5)^2$. Every expanding run has
length one; its start exceeds 64 and has dyadic valuation at least six.
Literal replay of all 140 odd rows confirms the native exponents and
unit forcing. Thus the aggregate assertion is false even on rational
zero returns satisfying all the local real run prices and dyadic
divisibilities. The missing ordinary hypothesis is substantive.

Replacing real height by reduced rational height does not repair this
argument uniformly over rational cycles.
[[theory/g0_cycles/L13061_paired_rational_period_superposition/_index|L13061
constructs primitive paired rational cycles with minimum above eleven]]
for which $r>C(\log_2(17a_{\min}+5d))^p$, for any prescribed
$C,p>0$, where $z_{\min}=a_{\min}/d$ is reduced. Their long
primitive period is a common multiple of shorter translation periods, and
their denominator divides the corresponding shorter conductors.
Thus neither $2^r\le(17a_{\min}+5d)^2$ nor a fixed-power
logarithmic replacement follows from primitivity and native rational
realization. These are nonordinary cycles; the integer hypothesis of
L13059 and its zero-return endpoint remain open.

Repeated identical mixed blocks are also an insufficient stress test.
For $E=21$,

$$F_E(z)=\frac{2187z+199}{2048},\qquad
2048^n\mid139z+199\quad\text{on an ordinary }E^n\text{ cylinder}.$$

Positivity then gives $139z+199\ge2048^n$. This is a genuine
exponential price, but it exploits repetition of the same affine map.
In general, if a block word has reduced rational fixed point $a/b$,
then its $n$th power imposes $2^{nA}\mid bz-a$; a nonzero
integer difference costs at least $2^{nA}$. The fixed-point case
$bz=a$ must be treated separately.

The evidence therefore also uses unequal affine macros $2121$ and
$2211$. Both have $(K,A)=(14,22)$, but their translations are
842765 and 770189. Thue--Morse and fixed-seed mixed sequences of these
macros, followed by the shortest contracting label-zero tail, give
sixteen ordinary first returns. The largest tested sequence has
1083 blocks, 512 expansions and a 5868-bit root. Every quotient in
(3) is replayed exactly. The tests survive, but do not prove an
aggregate bound for arbitrary mixed words.

The eight native controls from L13057 are also replayed: positive and
negative base controls, the $3x-1$ cycles through 5 and 17, and the
$5x+1$ cycles through 13 and 17. Their recurrences and native grammars
are recomputed; the paired $3x+1$ consumer is not applied to them.

## Exact remaining gap

The [three-centre run calculus](run_calculus.md) keeps an integer quotient
through each homogeneous run and gives junction constants of absolute
values 1, 5 and 42. Its positive logarithmic terms and two-run gcd
reductions remain local. The centre-jump sum requires its full factor-85
ordinary admission criterion; divisibility by the cycle conductor alone
also admits reduced denominators 5, 17 and 85.

The current cover and reset equations are lossless. What is absent is
an inductive lower bound on the least ordinary lift of every nonempty
return interval (5), strong enough to pay the total number of label-two
blocks, including when the interval contains a fixed point. The
scalar local estimate (2), a rational relaxation, a repeated-macro
test, and the determinant restatement (7) each leave this input open.
