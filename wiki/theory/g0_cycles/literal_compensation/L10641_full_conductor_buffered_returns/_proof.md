---
name: theory/g0_cycles/literal_compensation/L10641_full_conductor_buffered_returns/_proof
desc: "Author proof of the smooth full-conductor charts, all-phase descent bounds and ordinary contractive short-run exclusion in L10641."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T20:11:52Z
---

# theory/g0_cycles/literal_compensation/L10641_full_conductor_buffered_returns/_proof

***

This is an author-recorded proof of
[[theory/g0_cycles/literal_compensation/L10641_full_conductor_buffered_returns/_index|L10641's explicit source grammars]].
Finite rational certificates below are recomputed by the accompanying
[[theory/g0_cycles/literal_compensation/L10641_full_conductor_buffered_returns/evidence/_index|evidence entry point]].
No search completeness is needed for the positive constructions.

## Literal words and full admission

For a positive exponent word $w=(e_0,\ldots,e_{K-1})$, set
$A=\sum e_i$, $a_i=\sum_{h<i}e_h$ and

$$
 N(w)=\sum_{i=0}^{K-1}3^{K-1-i}2^{a_i},\qquad
 D(w)=2^A-3^K,\qquad
 L_w(X)=\frac{3^KX+N(w)b}{2^A}.
$$

Concatenation is chronological, so $L_{vw}=L_wL_v$.
An actual positive closed source with $b>0$ has $D>0$ and seed
$bN/D$. Write $G=\gcd(D,N)$. Its least positive integral forcing is
$D/G$; every other positive odd integral forcing is an odd multiple
of it. Also $\gcd(D,6)=1$ and $N$ is odd.

If $w'$ has the same counts, then it is admitted at the original
forcing whenever $G\mid N(w')$. This pays every rotated numerator:
for one rotation, $2^{e_0}N(\operatorname{rot}w')=3N(w')+D$.
Because $G$ is odd, divisibility propagates around all rotations.
Every resulting phase $bN(\operatorname{rot}w')/D$ is an integer,
positive, and odd; the incident equations and final seam follow
from the literal word. In particular this is stronger than a claim
about just a rational seed.

Suppose all merged source packets have literal equal-count images
under one chart $T(X)=kX+\mu b$:
$L_QT=TL_W$. Multiplying these identities around the actual source
gives

$$N(w')=kN(w)+\mu D.$$

If $k,\mu\in\mathbb Z[1/6]$, multiply by a common denominator
supported on 2 and 3. It is coprime to $G$, so $G\mid N(w')$.
This preserves every cancelled prime power simultaneously. It
does not assume the supplied target as an oracle: the words below
are explicit functions of the given source packetization.

## A source maximum usable by every construction

For the remainder of the maximum proof divide values by $b$. Thus
the displayed affine maps have unit forcing, while the actual
integer construction uses $kX+\mu b$. Put

$$
 u=12,\quad v=122,\quad P=uuvv=1212122122,
$$
$$
 U=L_u=(9X+5)/8,\quad L=L_P=(59049X+148813)/65536,
$$
$$
 z=148813/6487,\qquad O(X)=(243X+319)/128.
$$

Here $z$ is the fixed point of $L$, and $O$ is the prefix of $P$
of length five. At every packet boundary of a positive cyclic
$P/u$ word containing a singleton $u$, the source value is strictly
above $z$. Otherwise the smallest boundary, traced backwards through
increasing maps with $L(z)=z$ and $U(z)>z$, gives a contradiction.
Equality propagates backwards through $P$ until reaching a $u$.

Let $B$ be the largest packet-boundary value. It starts a $P$, since
$U(X)>X$ for positive $X$. All ten $P$ prefixes are at most $O(X)$
for $X\ge z$, as their affine differences have nonnegative slopes
and values at $z$. This finite inequality includes the attained
prefix $O$. A $u$ interior is $(3X+1)/2<O(B)$ when $X\le B$.
Consequently the complete source odd maximum is exactly $O(B)$.

Each construction cuts just after a $P$, keeps a leftover bare $P$,
and merges a nonzero $u$ run with one or two following $P$ packets.
Its chart has the form

$$T_\theta=(1-\theta)\operatorname{Id}+\theta L^{-1},
\qquad 0<\theta<1.$$

It is increasing and fixes $z$; $T_\theta L$ contracts toward $z$.
A bare-$P$ input $X$ follows a source $P$ with input at most $B$,
so $X\le L(B)$ and $T_\theta X\le T_\theta L(B)<B$.
Every phase of that target $P$ is therefore below $O(B)$.
This handles bare packets and the cyclic seam, not just the merged
returns where the replacement is visibly changed.

## One following P: all runs at least eight

At each nonzero run $j\ge8$, replace $u^jP$ by

$$Q_j=1311122112113\ (21)^{j-6}\ 113121311.$$

Keep bare $P$. Define

$$
 T_8(X)=\frac{25003649X-53423867}{22674816},\qquad
 S_8(X)=\frac{25003649X-86613371}{30233088}.
$$

The boundary chart is $T_{359/384}$ and
$(T_8L)'=25003649/25165824<1$. Write the entry, loop and exit words
as $a,d,c$ in the displayed order. Direct affine multiplication gives

$$L_aT_8=S_8U^6,\qquad L_dS_8=S_8U,\qquad
L_cS_8=T_8L,\qquad T_8L=LT_8.$$

The entry and exit together have counts $(22,34)$ and $d=21$ has
counts $(2,3)$. Thus $Q_j$ has exactly the counts of $u^jP$, for
every $j\ge8$, and $L_{Q_j}T_8=T_8L_{u^jP}$.
Both coefficients of $T_8$ have only 2 and 3 in their denominators,
so the full-admission argument applies.

Here and in the two-buffer proof below, the following endpoint test
proves all the maximum inequalities for arbitrarily large $j$.
Put $\nu=9/8$, $n=j-6$ and $Z_0=L_aT$. The entry prefixes $f$ obey
$O(U^{j_0}X)-f(TX)>0$ for $X>z$, where $j_0$ is the minimum run
length. This suffices for every $j\ge j_0$ because $U$ increases on
positive values. Also $Z_0(z)>1$. The loop $21$ acts by
$Y\mapsto\nu(Y+7)-7$; above one its return increases, and its
internal phase $(3Y+1)/4$ is below its input. All loop phases are
therefore at most the input to the exit word, which is included
among the exit-prefix comparisons.

For an exit prefix $f(Y)=sY+t$, the difference between the source
peak $O(U^jX)$ and the target phase, divided by $\nu^n$, is

$$aX+c+\nu^{-n}r,$$
$$
 a=O_s\nu^6-s(Z_0)_s,\quad
 c=5O_s\nu^6-s((Z_0)_t+7),\quad
 r=O_t-5O_s+7s-t.
$$

It suffices to check $a\ge0$ and positivity at $X=z$ at both
endpoints $\nu^{-n}=0$ and $\nu^{6-j_0}$. These are finite exact
checks of all prefixes, and affine interpolation covers every
integer $n\ge j_0-6$. For $T_8$, $j_0=8$, the certificates give:

| Quantity, minimum over all indicated prefixes | Exact value |
| --- | ---: |
| Entry difference slope | $858951987/2147483648$ |
| Entry difference at $z$ | $315285201987/13604225024$ |
| $Z_0(z)$ | $33878964409/850264064>1$ |
| Exit coefficient $a$ | $40947039/536870912$ |
| Exit endpoint at zero | $7247625903/3401056256$ |
| Exit endpoint at $(8/9)^2$ | $739854900341/91828518912$ |

This proves strict maximum descent for the entire first grammar.
The same formula at $j=7$ is not a valid extension: on
$u^7P^{20}u^7P^2$, with $G=59$, the target is fully admitted but has
larger maximum. The two-buffer construction below repairs that same
source.

## One following P: every run exactly four

Replace $u^4P$ by $Q=113112221113121131$, keeping bare $P$, using

$$T_4(X)=\frac{50299213X-113544319}{45349632}=T_{763/768}(X).$$

The counts are $(18,28)$ and direct multiplication gives
$L_QT_4=T_4L_{u^4P}$ and $T_4L=LT_4$.
Moreover $(T_4L)'=50299213/50331648<1$.
For all eighteen included prefixes $f$ of $Q$, the affine difference
$O(U^4X)-f(T_4X)$ has positive slope and positive value at $z$.
Their respective minima are
$719123/16777216$ and $844695075/106283008$.
Together with the bare-$P$ bound and smooth denominators this proves
the second grammar.

This chart cannot be freely mixed with $T_8$. The proposed $T_4$
image carry for $u^8P$ is $14982905074673$ and is not the carry of
any positive exponent word with the required counts. The proposed
$T_8$ image carry for $u^4P$ is $1755006293$, also nonliteral.

## Two following P packets: all runs at least six

Assume every nonzero $u$ run has length $j\ge6$ and is followed
by at least two $P$ packets. Merge exactly the first two with it,
leaving other $P$ packets bare. Replace $u^jP^2$ by

$$Q_j=211211212131\ (21)^{j-6}\ 12213112112212122122.$$

Use

$$
 T_6(X)=\frac{282016415X-227535077}{272097792},\qquad
 S_6(X)=\frac{282016415X-494602469}{272097792}.
$$

Now $T_6=T_{1529/4608}$ and
$(T_6L)'=282016415/301989888<1$.
For the displayed entry, loop and exit,

$$L_aT_6=S_6U^6,\quad L_dS_6=S_6U,\quad
L_cS_6=T_6L^2,\quad T_6L=LT_6.$$

The entry and exit together have counts $(32,50)$, giving the
correct counts and identity for every $j\ge6$. All denominators
of $T_6$ are supported on 2 and 3. The preceding all-length
maximum test applies with $j_0=6$, so the exit endpoints are zero
and one. The exact minima are:

| Quantity | Exact value |
| --- | ---: |
| Entry difference slope | $34195807/301989888$ |
| Entry difference at $z$ | $2089624311/212566016$ |
| $Z_0(z)$ | $43965057007/850264064>1$ |
| Exit coefficient $a$ | $273872155401/4398046511104$ |
| Exit endpoint at zero | $3728874731229/2143188680704$ |
| Exit endpoint at one | $1523028129501/2143188680704$ |

This establishes the third grammar, including the earlier $j=7$
counterexample. Omitting the second $P$ is invalid: the proposed
carry of the $T_6$ image of $u^7P$ is $3799753036997/3$.

## Three separate fixed-run families with two buffers

For one fixed $j\in\{2,3,5\}$, replace every $u^jP^2$ by the word
in its row and keep bare $P$. Each row has its own chart; arbitrary
mixtures of the three rows are not asserted.

| $j$ | $\theta$ in $T_\theta$ | Literal target of $u^jP^2$ |
| ---: | ---: | --- |
| 2 | $20779/62208$ | $113112122121212221122122$ |
| 3 | $51208/59049$ | $12121212212121312112122212$ |
| 5 | $12936991/45349632$ | $112121213112212121221221221131$ |

The resulting charts, in the same order, are

$$
\frac{3808113565X-3092185327}{3673320192},\qquad
\frac{3818970697X-7620416104}{3486784401},\qquad
\frac{2761772680585X-1925192441683}{2677850419968}.
$$

Direct multiplication verifies $L_QT=TL_{u^jP^2}$ and $TL=LT$.
Each target has the original packet counts. For every included
target prefix $f$, the difference $O(U^jX)-f(TX)$ is nonnegative
at $z$, has nonnegative slope, and is not identically zero. Thus
it is strictly positive on the actual source ray $X>z$.
The individual rational differences are retained in
`evidence/assets/buffered_returns.json` and recomputed from these
words. The denominators are smooth, and the earlier bare-$P$ and
admission arguments finish all three separate families.

## Original primitive rank and nontriviality

All constructions use the given source once, at its original
primitive odd period $K$, and produce a length-$K$ literal closed
target. The target primitive period is at most $K$. Its complete
odd maximum is strictly smaller; therefore its lexicographic rank
is smaller even if the target's primitive period remains $K$.
Every target word contains exponent one. At $b=1$ the trivial
odd cycle at one has only exponent two, so the target is nontrivial.
For a shortcut cycle with odd maximum $M$, the complete shortcut
maximum is $(3M+1)/2$. Thus strict odd-maximum descent gives exactly
the same ordering of complete shortcut maxima.

## A separate ordinary short-run exclusion

Consider any cyclic word over $P$ and
$V_j=u^jP^{j+1}$, $1\le j\le7$, with $b=1$.
Every $L_{V_j}$ is an increasing contraction. Its fixed point is
$t_j/(1-s_j)$ if $L_{V_j}(X)=s_jX+t_j$.
The largest of these fixed points, attained at $j=7$, is

$$Z_*=
\frac{11244658546200653808755245761093524510807508125}
{6658797337875234031939788887132653648015943}.
$$

It exceeds the fixed point $z$ of $P$. No merged boundary can
exceed $Z_*$: at a largest such boundary, the preceding increasing
contraction with fixed point at most $Z_*$ could not produce it.
During any $u$ run the largest boundary is before its first $P$,
and the following $P$ entries decrease toward $z$. Hence every
$P$ entry is at most

$$U^7(Z_*)=
\frac{25688302420382926551922836877126261543296452765}
{6658797337875234031939788887132653648015943}<3858.$$

But an ordinary integer $P$ entry must satisfy
$59049X+148813\equiv0\pmod{65536}$, namely
$X\equiv56315\pmod{65536}$. Positivity forces $X\ge56315$,
a contradiction. Pure $P$ also fails this test (its boundary is
$z$, which is not integral). For the grammar using just $uP^2$
and $P$, the sharper $P$-entry bound is
$188333644925/2978678759<64$.

This exclusion uses ordinary forcing essentially. For a native
cycle the residue is scaled by $b$; a bound on $X/b$ gives no
contradiction with the positive integer residue bound on $X$.
The next proposed extension $u^8P^9$ has multiplier greater than
one, so this contraction argument provides no bound for that
enlarged alphabet.

## Controls and exact scope

The $3x-1$ cycles through 5 and 17 have negative forcing and do
not satisfy the positive-forcing source bounds. Their reflected
negative $3x+1$ cycles violate source positivity. With multiplier
5, the $P$ map is different and even the common-chart intertwiner
fails; the cycles through 13 and 17 remain intact. Ordinary base
one has word $(2)$ and no $P/u$ representation of the asserted
kind. The evidence checks all incident equations of these controls.

The integer-source input occurs twice: full admission uses the
one source's entire $G$ and forcing, and the ordinary short-run
contradiction uses a positive integer in its exact residue class.
A rational word family, a density assertion, or a 2-adic point
does not supply either ordinary conclusion. No ordinary-source
coverage theorem, general menu supplier, or proof of L526 is
claimed.
