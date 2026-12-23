---
name: theory/g2_divergence/L14444_low_visits_and_cycle_spread_with_two_tiles_per_run/_proof
desc: |
  Bound weighted difference counts at fixed bit length.
  Stop using a maximum over suffixes, separate the phases
  of one color at a time, then charge all exceptional starts
  to disjoint intervals with many cuts. Apply the resulting
  estimate to the correction product around an integer lap.
tags: []
sources: []
created: 2026-12-23T03:08:44Z
updated: 2026-12-23T03:08:44Z
---

# theory/g2_divergence/L14444_low_visits_and_cycle_spread_with_two_tiles_per_run/_proof

***

We prove [[theory/g2_divergence/L14444_low_visits_and_cycle_spread_with_two_tiles_per_run/_index|the simultaneous count in L14444]].
We use the dyadic separation lemma from
[[theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/_proof|L13712, Lemma 2]]
in fixed dimension. Only the final cycle argument also uses
[[../library/wu_wang_2014_irrationality_measure_log3/theorem_1|Wu and Wang, Theorem 1]]
for a lower bound on a linear form. Write $\log$ for binary
logarithms and $\ln$ for natural logarithms. Put
$$
       \theta=\log 3,\qquad \sigma=0.17982,\qquad s=0.179825 .
$$
The difference $s-\sigma$ allows for recording cuts and for
the slack in separation.

## Differences within one run

For a parity word $w$ of length $t$ and weight $h$ the forward
formula and its inverse are
$$
       x\longmapsto (3^h x+B(w))/2^t,\qquad
       F_w(z)=3^{-h}(2^t z-B(w)).
$$
Here $B(w)$ sums $2^i3^{h_i-1}$ over the ones at positions
$i=0,\ldots,t-1$, where $h_i$ counts ones from $i$ onward.
Thus $F_w(0)\bmod 2^t$ is the starting residue, with odd
denominators inverted modulo $2^t$. Concatenation in forward
order gives $F_{uv}=F_u\circ F_v$.

Fix the short and long tiles of one run, with long weight
$j\in\{2,3\}$. The inverse fixed points $z_0,z_1$ have odd
denominators since the fixed point of $F_w$ is
$B(w)/(2^t-3^h)$. They are distinct. Indeed the two one-bit
inverses $2z$ and $(2z-1)/3$ produce respectively even and
odd numerators over an odd denominator. Thus a common fixed
point would have an infinite parity sequence of periods three
and five. It would be constant, contrary to the short tile.
In the coordinate $x=z_0+(z_1-z_0)y$ the inverse maps become
$$
       U(y)=8y/9,\qquad V(y)=1+32(y-1)/3^j.
$$
For each sequence of tiles of total length $t$ apply these maps
to zero, first tile outermost, and take the residue modulo $2^t$.
Suppose two sequences have a longest common prefix of whole
tiles of total bit length $i<t$. Their residues differ by a
number of exact valuation $i$ at two. Indeed the next tiles
use different maps, $U$ and $V$, which give zero and one
modulo eight. The common prefix multiplies differences by
$2^i$ times an odd unit. In particular the residues are distinct.

Give $U,V$ positive masses $A,B$, let $m(w)$ be the product
of the tile masses, and put $P_t=\sum_{|w|=t}m(w)$. Here and
below length counts bits. Use $P_0=1$, zero at negative indices
and $P_t=AP_{t-3}+BP_{t-5}$ at $t>0$.
Place weight $\sqrt{m(w)}$ at the normalized residue of $w$.
A difference list assigns to each residue the sum of the
products of the two weights over ordered pairs giving that
difference. Its energy is the sum of squares of these masses.

Write $E_t$ for the energy of the full difference list. Write
$C_t$ for the energy of the oriented mixed list, first word
beginning with $V$, second with $U$. Write $D_U,D_V$ for
the internal lists with both words beginning in the indicated
tile. Rearranging a quadruple gives
$$
 C_t=\sum_v D_U(v)D_V(v).
$$
Indeed $v_1-u_1=v_2-u_2$ exactly when $v_1-v_2=u_1-u_2$.
Internal differences are even, and the two mixed orientations
are $1,-1$ modulo eight. Whenever both first tiles are possible
at the same length that length is at least eight. Thus for $t>0$
$$
 E_t=A^2 E_{t-3}+B^2 E_{t-5}+4C_t,                           \tag{2}
$$
with $E_0=1$ and negative indices zero. The internal lists
give the first two energies by scaling and the cross term
$2C_t$. The two mixed orientations give the other $2C_t$.

## The common prefix restriction

The zero residue in the expression for $C_t$ contributes
$ABP_{t-3}P_{t-5}$ by injectivity. For a nonzero residue the
two internal pairs have longest common tile prefixes $p,p'$
of the same bit length $i<t$, starting in $U,V$ respectively.
After division by $2^i$ each remaining difference is mixed,
with its list multiplied in mass by $m(p)$ or $m(p')$ and
permuted in residue by the corresponding inverse power of
three. The two tails have the same length $t-i$.

The differences in short and long tile counts of $p,p'$ are
$(5k,-3k)$ for some integer $k$, by equality of bit lengths.
The relative multiplier on residues is $3^{(10-3j)k}$ or its
inverse. Opposite orientations never match under a power of
three, by reduction modulo eight. In each orientation the
inner product of the mixed list with its permuted copy is at
most $w(k)C_{t-i}$, where
$$
 w(k)=\begin{cases}
 0 & k\text{ odd},\\
 1/2 & k\equiv 2,-2\pmod {16},\\
 1 & \text{otherwise}.
 \end{cases}                                                 \tag{3}
$$

To see this, the support for long minus short lies in
$\{1,25\}$ modulo 32, since the short image is zero or eight
there. For $j=3$ an odd $k$ is excluded modulo eight and the
two half cases have multipliers $9,25$ modulo 32. Each sends
just one of the two classes to the other. For $j=2$, odd $k$
gives $17$ modulo 32 and misses both. For the half cases
reduce modulo 256. The short and long images lie respectively
in $\{0,64,200\}$ and $\{1,225\}$, by using the possible
inputs $0,8,1$ modulo 32. The difference support lies in
$$
                \{1,25,57,161,193,225\}.
$$
Since $3^8\equiv161$ and $3^{64}\equiv1$ modulo 256,
the multipliers are 161 and its inverse. Multiplication by
161 sends only 1 back into this set, to 161. The inverse
reverses the pair. In all half cases the contributing domain
and image are disjoint, so Cauchy-Schwarz bounds the inner
product by half the sum of their squared norms. Negating the
support treats the other orientation. Elsewhere use the full
norm bound.

Summing these bounds over the two prefixes gives
$$
 K_i=2\sum_{p,p'}m(p)m(p')w(k),
 \qquad
 C_t\le ABP_{t-3}P_{t-5}+\sum_{i=5}^{t-1}K_i C_{t-i},         \tag{4}
$$
where the sum for $K_i$ runs over all ordered pairs of
length-$i$ prefixes starting in $U,V$ respectively. The factor two
counts orientations. Only the nonzero differences have been
restricted.

## Two choices of masses

For a tile of bit length $l$ and weight $h$ use one of two
mass functions throughout a run.
$$
    \mathrm{I}\quad 2^{-3\sigma l/2},\qquad
    \mathrm{II}\quad 2^{-2\sigma l}3^{\sigma h/2}.
$$
The [arithmetic check](evidence/_index.md) gives strict
upper bounds $a/10^6,b/10^6$ for $A,B$ and the following
strict bounds for the partial sums in (4).

| Choice | Long weight | $a$ | $b$ | Upper bound through $i=1000$ |
| --- | --- | ---: | ---: | ---: |
| I | 2 or 3 | 570703 | 392660 | 0.999036 |
| II | 3 | 576778 | 386707 | 0.998220 |
| II | 2 | 576778 | 350336 | 0.495168 |

Here is the calculation. Raise both masses and their proposed
bounds to power $100000$, using $\sigma=8991/50000$. For the
sums use $\widehat A=a/10^6$, $\widehat B=b/10^6$ and group
prefix masses by long tile count modulo 16. Start with
$R_{0,0}=1$ and other initial and negative entries zero.
At length $i>0$ put
$$
 U_{i,h}=\widehat A R_{i-3,h},\qquad
 V_{i,h}=\widehat B R_{i-5,h-1},
$$
and round $U_{i,h}+V_{i,h}$ up to a multiple of $10^{-24}$
to obtain $R_{i,h}$. Every entry is an upper bound. Sum
$U_{i,h}V_{i,l}W(h-l)$ over $i\le1000$ and both residue indices,
where $W$ is zero on odd classes, one on 6 and 10, and two
otherwise. Thus $W(h-l)$ equals $2w(k)$ on the class
$h-l\equiv-3k\bmod16$.

All rows satisfy
$\widehat A^2+\widehat B^2<1$ and
$\widehat A\rho^{-3}+\widehat B\rho^{-5}<1$ for $\rho=0.993$.
Thus $P_i\le\rho^i$ and $K_i\le2P_i^2$. The remaining sum is at
most $2\rho^{2002}/(1-\rho^2)<0.000114$. Hence $\sum K_i<1$.
Summing (4) through any cutoff bounds the partial sum of $C_t$
by a fixed constant plus itself times $\sum K_i$. Thus
$\sum C_t<\infty$, and (2) similarly gives $\sum E_t<\infty$.

Restrict to words of length $t$ and fixed weight $h$.
The restriction can only decrease weighted energy. Each
quadruple has weight $2^{-3\sigma t}$ in I and
$2^{-4\sigma t}3^{\sigma h}$ in II, since each of its four
words contributes the square root of its mass. Removing this
weight gives the two bounds on unweighted energy
$$
           O(2^{3\sigma t}),\qquad
           O(2^{4\sigma t}3^{-\sigma h}).                     \tag{5}
$$
They also hold in the original coordinates. Indeed $F_w(z_0)$
and $F_w(0)$ agree modulo $2^t$, and multiplying differences
by $z_1-z_0$ groups at most $2^{v_2(z_1-z_0)}$ residues
per resulting class. Cauchy-Schwarz costs at most that factor
in energy, bounded over the finite set of tile pairs.

## Piece lengths, carries and the stopping rule

For consecutive runs with prescribed lengths and weights the
energy of their combined residues is at most the product of
their energies. In fact, for a first run of length $t$ and
weight $h$ followed by the remaining runs, the combined residue
is of the form
$$
                    F_u(0)+2^t3^{-h}F_v(0).
$$
An equality of two differences first restricts the quadruple
of $u$'s modulo $2^t$. For each such quadruple the difference
list of the remaining $v$'s must be paired with a fixed
translate of itself modulo the remaining power of two.
Cauchy-Schwarz bounds this inner product by the unshifted
energy. Iteration proves the assertion. At fixed total weight,
equality of integer carry differences also implies equality of
residue differences, by $F_w(0)=-3^{-h}B(w)$.

Take a piece of $\ell$ bits. Use its suffix counts $h_i$
including $h_\ell=0$ and put
$$
       G=\max_{0\le i\le\ell}(i+\theta h_i).
$$
Then $\ell\le G\le\theta\ell$ and $0\le B(w)\le\ell 2^G$.
Record a maximizing index $i$, cutting the piece there.
At a cut inside a tile, freeze the bits of that tile as
singletons. Prescribe the lengths, weights and tile pairs
of all resulting runs, and the bits of the singletons.
These data fix $G$. In bounding energy we can enlarge the
set of words by ignoring the requirement of maximization.
We keep that requirement for the carry bound.

Use I before the cut and II after it. By (5) and the product
bound, for the multiplicity $c(v)$ of integer carry differences
within this piece the result is
$$
 \sum_v c(v)^2
 \le C_0^b 2^{\sigma(3i+4(\ell-i)-\theta h_i)}
 =C_0^b 2^{\sigma(4\ell-G)},                                  \tag{6}
$$
for $b$ resulting runs and an absolute $C_0$. A fixed single
bit has energy one.

We count starts $1\le x\le Y$ for large $Y$. Put $L=\log Y$.
Fix a small $\varepsilon>0$, then a large integer $J$, and
take $\ell=\lfloor L/J^2\rfloor$. From the first bit read
successive pieces of this length and stop at the first full
piece for which the accumulated length $n$ satisfies
$$
        U_* = n-\tfrac14\sum_i G_i\ \ge\ (1+\varepsilon)L .    \tag{7}
$$
Here $i$ now indexes pieces. Each increment is between
$(1-\theta/4)\ell$ and $3\ell/4$, independently of the bits.
Thus $U_*\le(1+\varepsilon)L+\ell$ and $L<n<2L$ for
$\varepsilon$ small and $J$ large. There are $O(J^2)$ possible
stopping dates. We will show that at most $O(Y^s)$ positive
integer starts through $Y$ have a stopped prefix admitting
at most $\eta n$ runs, for a sufficiently small fixed $\eta>0$.

Treat each date separately. Starting from a partition with
at most $\eta n$ runs, cut at the piece boundaries and at
the maximizing indices. Freeze split tiles as before. The
total number of resulting runs is at most $\eta n+O(J^2)$.
The base-two logarithm of the number of records is
$$
            O(\eta\log(2/\eta)L)+o_J(L).                      \tag{8}
$$
Indeed choose the boundaries and a bounded number of labels
per run. For $b$ lengths $t_i$ totaling $n$, there are at most
$\prod(1+t_i)\le(1+n/b)^b$ choices of weights. The boundary
count is at most $\binom{n}{b}\le(en/b)^b$, and recording
the maximizing indices costs $O_J(\log L)$ further bits.

In every suffix of $l$ bits of a piece the weight lies between
$0.4l-O(\eta n+J^2)$ and $(2/3)l+O(\eta n+J^2)$. This follows
from the complete tiles, allowing for the singletons and a
partial first tile. Since $n/\ell=O(J^2)$, choosing $\eta$
small after $J$ gives, for all large $Y$,
$$
             h_0\ge0.39\ell,\qquad G_i\le1.07\ell             \tag{9}
$$
in every piece. For the latter use $2\theta/3<1.07$.

## Separation within one color

Fix the record. Freeze the first piece, the last piece and
every $J$-th piece, at cost $O(L/J)$ bits. In each intervening
group of fewer than $J$ pieces give successive pieces four
colors cyclically. Permute these colors in each group to add
the largest group total of $G_i$ to the lightest color so far,
the second largest to the second lightest, and so on. Adding
oppositely ordered lists gives a range no larger than the
larger of the two ranges, by comparing any pair of coordinates.
Thus the totals differ by at most $O(J\ell)$, and each is
at most $\sum_iG_i/4+O(J\ell)$.

For a piece beginning at bit $a_i$ with cumulative weight $j_i$
at its end, the contribution of its carry $v$ to the starting
residue divided by $2^n$, modulo one, is
$$
        \phi_i(v)=-\frac{(3^{-j_i}\bmod 2^{n-a_i})v}{2^{n-a_i}}.
$$
This follows by composing the inverses. The starting residue
therefore lies, after division, in the arc $[0,Y/2^n]$.
Since $n>L$, a word determines at most one such integer start.

Set $M=\lfloor 2^n/Y\rfloor$. For any single color reindex
its pieces in order as $1,\ldots,d$, and put $a_{d+1}=n$,
$j_0=0$. For nonempty colors apply the dyadic form of L13712,
Lemma 2, with $X=2^n$ and widths $W_i=2\ell 2^{G_i}$.
That lemma forces $v_i=0$ for all integer coordinates with
$|v_i|\le W_i$ and $\|\sum_i\phi_i(v_i)\|_{\mathbb R/\mathbb Z}
\le 2/M$ for large $X$, provided the dimension is fixed and
for some fixed $c>0$,
$$
 2^n3^{j_d}\le X^3,\qquad
 \prod_i W_i\le MX^{-c},\qquad
 1\le W_i\le X^{-c}\min(2^{a_{i+1}-a_i},3^{j_i-j_{i-1}}).
$$
The size condition follows from $j_d\le n$. There are only
$O(J^2)$ possible dimensions. Each binary gap is at least
$2\ell$ including the last, and every weight gap is at least
$0.78\ell$ including the first. Indeed successive pieces of
one color have at least one intervening piece even across
groups, and the first and last pieces are frozen. By (9),
$0.78\theta>1.07$ leaves a fixed positive multiple of $\ell$
in each log gap for large $Y$. The sum of log widths over the
color is at most
$$
       n-U_*+O(J\ell)+O_J(\log L)
       \le n-(1+\varepsilon)L+O(L/J)+O_J(\log L).
$$
Since $\log M=n-L+O(1)$, taking $J$ sufficiently large after
$\varepsilon$ leaves a positive multiple of $L$ to spare.
This proves the hypotheses with a common $c>0$.

## Counting words by two lists

Form lists of pieces from colors 1 and 2 together and colors
3 and 4 together. Within each list take all combinations of
its allowed piece words. For such a choice bin its sum of
phases in one of $M$ equal intervals modulo one. A bin in
either list can pair with only a bounded number in the other
to reach the required arc after adding the fixed phases. The
arc has length at most $1/M$. Thus Cauchy-Schwarz bounds the
word count by $O(\sqrt{S_1S_2})$, where $S_1,S_2$ count the
ordered pairs in a common bin in each list. Relaxing any
remaining compatibility between lists only increases the count.

For a list let $\mathcal D$ be the set of carry difference
vectors of its pairs in a common bin. Each vector gives a
phase sum within $1/M$ of an integer. The projection onto
either color is injective on $\mathcal D$. Indeed if two
vectors agree there, their difference is supported on just
the other color. It has widths $W_i$ and phase sum within
$2/M$ of an integer. The separation just proved makes that
difference zero.

Let $c_i$ count integer carry differences in piece $i$.
Applying Cauchy-Schwarz between the two colors of the list,
then using both injective projections, gives
$$
 S_{\rm list}\le \sum_{v\in\mathcal D}\prod_i c_i(v_i)
       \le \prod_i\left(\sum_u c_i(u)^2\right)^{1/2}.
$$
Indeed the sum of squared products for one color is bounded
by the sum over every tuple of its coordinates. Taking the
geometric mean across lists now costs the fourth root of
each energy. By (6), the sum of the resulting exponents
$\sigma(4\ell-G_i)/4$ over free pieces is at most $\sigma U_*$
since even the frozen terms are nonnegative.

Including the run factors, the records in (8), the frozen
pieces and the possible stopping dates, the log count is at
most
$$
 \sigma((1+\varepsilon)L+\ell)+O(L/J)
       +O(\eta\log(2/\eta)L)+o_J(L).
$$
The constants in the two big-O terms are absolute. First
take $\varepsilon$ small, then $J$ large, then $\eta$ small,
making the bound at most $sL$ for large $Y$. All these
parameters are fixed before using the separation threshold.

## A single set of dates

Choose $l_0=\lceil22/\eta\rceil$. Mark a date if some word
starting there, contained in the segment and of length
$l\ge l_0$, needs more than $\eta l$ runs. A word containing
$b$ internal cuts of the given partition can be written with
at most $b+11$ runs. Clipping the two ends costs at most ten
singleton bits for partial tiles. Thus every witnessing
interval contains at least $\eta l/2$ internal cuts.

Take the leftmost marked date, choose one witnessing interval
and skip all marks in it. Repeat from the next remaining
marked date. The chosen intervals are disjoint and cover all
marks. Their total length is at most $2(K-1)/\eta$ because
each cut is internal to at most one of them. Take $E$ to be
the marked dates. This selection used no threshold $Y$.

For large $Y$, from every unmarked date with at least
$\lceil2\log Y\rceil$ departures left, the stopped prefix
has length $n\ge l_0$ and at most $\eta n$ runs. The count just proved
applies to the corresponding starts, which are distinct.
The last $O(1+\log Y)$ dates cost $O(Y^s)$ even if the whole
segment is shorter. Bounded $Y$ costs an absolute constant
by distinctness. Increasing the constant to cover both bounds
gives (1) for all $Y\ge1$ with the same set $E$.

## Run count and odd spread on an integer cycle

Take the $N$ departures of a least shortcut lap. They are
distinct even though $x_N=x_0$, so (1) applies to every
partition in the statement. Let $q$ count its odd sites,
$m$ be their minimum and $Sm$ their maximum. Including the
exceptional set of (1) at cost $O(K)$ gives
$$
                       q\ll(Sm)^s+K .
$$
Multiplication around the lap gives
$$
 \Delta=N\ln2-q\ln3
      =\sum_{\substack{i<N\\x_i\ \mathrm{odd}}}
                   \ln(1+1/(3x_i))>0 .
$$
In particular $q\le N\le2q$ since $3+1/x_i\le4$. In Wu and
Wang's Theorem 1 take coefficients $(0,N,-q)$ for
$1,\ln2,\ln3$ and $\epsilon=0.0000049$. The height is $N$
and $4.1163051+\epsilon=\nu=4.11631$. Hence
$\Delta\gg q^{-\nu}$ for large $q$. This extends to all $q$
by positivity and the finite number of pairs $(N,q)$ below
the threshold.

Each exceptional odd site contributes at most $1/(3m)$. On
the rest, (1) bounds the count in $[2^j m,2^{j+1}m)$ by
$O((2^{j+1}m)^s)$ simultaneously for all $j\ge0$. Summing
the resulting geometric series with ratio $2^{s-1}<1$ gives
$$
                 q^{-\nu}\ll\Delta\ll m^{s-1}+K/m .
$$
At least one of the upper terms is at least a fixed positive
multiple of $q^{-\nu}$. In either case
$$
                 m\ll q^{\nu/(1-s)}+Kq^\nu .
$$
Unless $K$ is at least a fixed positive multiple of $q$,
the first count forces $Sm\gg q^{1/s}$. Combining the last
two size estimates proves (10).

For the numerical consequences write $a=\nu s/(1-s)$,
$b=1/s-\nu$. With $s=7193/40000$ and $\nu=411631/100000$,
cross multiplication gives
$$
 0.90250<a<0.90251,\qquad b>1.44465,\qquad b-a>0.54214 .
$$
In the second alternative of (10), $S=O(q^{0.44465})$
would require $K+q^a\gg q^{b-0.44465}$ with exponent greater
than one, impossible since $K\le N\le2q$. If $S=O(\sqrt q)$
then $K+q^a\gg q^{b-1/2}$ and $b-1/2>0.94465>a$, forcing
$K\gg q^{0.94465}$. The first alternative supplies both
conclusions directly. Finally $K=O(q^{0.90250})$ excludes
the first alternative at large $q$ and gives
$S\gg q^{b-a}\gg q^{0.54214}$. This includes the two
concatenated words on the card, since their two interiors
and 28 exterior bits use at most 30 runs in total.
