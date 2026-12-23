---
name: theory/g0_cycles/L14359_stationary_gaps_after_adjacent_swaps/_proof
desc: |
  A phase cell makes ordered differences of correction vectors
  distinct. Sampling two starts with the same selected moves then
  bounds the entropy of the remaining differences.
tags: []
sources: []
created: 2026-12-23T00:49:11Z
updated: 2026-12-23T00:49:11Z
---

# theory/g0_cycles/L14359_stationary_gaps_after_adjacent_swaps/_proof

***

For [[theory/g0_cycles/L14359_stationary_gaps_after_adjacent_swaps/_index|L14359]]
use the cycle bounds in Section 1 at their stated standing.
The [exact checks](evidence/main.py) cover the finite tables and
numerical margins.

## 1. From the swap representation to the window length

Let $x_i$ be the successive odd sites in a least lap other than
the cycle through one. Write $q$ for their number, $p$ for the
shortcut period and $g_i$ for the gap from $x_i$ to $x_{i+1}$.
Extend all indices periodically, with $G_0=0$,
$G_{i+1}-G_i=g_i$ and $G_{i+q}=G_i+p$. Put
$$
 m=\min x_i,\quad X=\max x_i,\quad S=X/m,\qquad
 \beta=p/q,\quad \theta=\log_2 3,\quad \lambda=2-\beta.
$$
Here $m\ge3$ is also the least shortcut site since an even site
decreases at once. The case $q=1$ would give $(2^p-3)m=1$.
Multiplying $2^{g_i}x_{i+1}=3x_i+1$ yields
$$
 \Delta=p\ln2-q\ln3=\sum_{i=0}^{q-1}\ln(1+1/(3x_i))>0,\qquad
 \theta<\beta\le\log_2(3+1/m)<2.
$$

Take a representation from the statement with phase $\omega$,
original gaps $b_i$ and $f_i=\{i\beta+\omega\}$. Thus $b_i=1$
exactly for $f_i<\lambda$, and $b_i=2$ otherwise. At a unit gap
moving left put $d_i=-1$. At one moving right put $d_{i+1}=1$.
Set the remaining entries of $d$ to zero. Disjointness makes the
changes unambiguous, including at the seam. Then
$$
 g_i=b_i+d_{i+1}-d_i,\qquad s_i=G_i-i\beta=d_i-f_i+\text{constant}.
$$
The values $d_i-f_i$ at unchanged boundaries are in $(-1,0]$.
At a left move the changed boundary has value $-1-f_i$
with $0\le f_i<\lambda$. A right move gives the value
$1-f_{i+1}=\lambda-f_i$ at the next boundary. Thus the range
$W=\max s_i-\min s_i$ is at most $1+2\lambda=5-2\beta$, and at
most $1+\lambda$ if one direction is absent.

Sum the logarithmic site ratios along the forward arc from $m$
to $X$. The contribution of the mean gaps is nonpositive,
and the positive corrections sum to at most $\Delta$. Distinct
odd integers have spacing at least two, so
$$
 \ln S\le W\ln2+\Delta,\qquad
 \Delta\le\frac13\sum_i\frac1{x_i}\le\frac1{3m}+\frac{\ln S}{6}.
$$
The last bound follows by integrating $1/x$ over the two units
before each odd site other than $m$. Since $W<2$, $m\ge3$ and
$\ln2>1/2$, these inequalities give $S<8$.

The actual gaps are all one or two. Apply
[[theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/_index|L13714(d2) to this binary cycle]]
to get $m>2^{68}$. For $\ell=\lfloor\log_3 m\rfloor$ the last
$\ell$ gaps determine a site modulo $3^\ell$ by iterating the odd
step. There are at most $2^\ell$ classes with at most 25 labels
each since $3^\ell>m/3$ and $X<8m$. As $1/\theta<0.631$,
$$
 \Delta\le(25/3)m^{1/\theta-1}<25/(3\cdot2^{25})<3\cdot10^{-7}.
$$
If one direction is absent,
$S\le(8/3)e^\Delta<2.68179$, contrary to
[[theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments/_index|the all-period integer bound of L13713(d2)]].
In general $S\le(32/9)e^\Delta<3.56$. Both comparisons use
$e^\Delta\le1/(1-\Delta)$.

The integer clause of
[[theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/_index|L13714(c1)]]
requires $S>3.83525$ for $2\le q\le2^{16777216}$, hence
$q>2^{16777216}$. Also
[[theory/g0_cycles/L13774_mantissa_rank_structure_of_a_cycle/_index|L13774(A)]]
forces $\gcd(p,q)=1$ since $S<8$ precludes every nest.
The minimum estimate of
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505(b)]]
gives $m<(2^{53}/3)q^{31/6}$, hence $8X<2^{57}q^{31/6}$.

Use base-two logarithms from now on, writing $\log$ for $\log_2$.
Take
$$
 n=\left\lceil\frac{(31/6)\log q+57}{\theta}\right\rceil.
$$
In particular $3^n>8X$. From $1.58496250<\theta<1.58496251$ and
$\log q>2^{24}$ we obtain
$$
 50\,000\,000<n<4\log q<q,\qquad
 \log q>\frac{6\theta}{31}n-\frac{6(57+\theta)}{31}>0.30676n-12.
 \tag{1}
$$
With $\lambda_0=2-\theta$ we have
$0<n(\lambda_0-\lambda)=n\Delta/(q\ln2)<10^{-6}$.

## 2. Which moves can affect a window?

The original unit positions are
$\lfloor(j+\omega)/\lambda\rfloor$ for $j\in\mathbb Z$.
Indeed the interval $(\omega-(i+1)\lambda,\omega-i\lambda]$
contains an integer precisely at such a position $i$. Their
spacings are two or three. The indicators of three are floor
increments at slope $1/\lambda-2\in(1/3,1/2)$. The indices
of these increments are successive rounded points with step
$1/(1/\lambda-2)$, so their distances are two or three.
Cutting at every spacing three therefore partitions the original
ones into chains of two or three, spaced by two within each chain.
The only forbidden consecutive choices inside a chain are right
then left, since both swaps would use the intervening gap of
length two. A spacing of three creates no constraint between chains.

For a start $i$ take the $n$ corrections $d_{i+t}$, $0\le t<n$.
Include every chain containing an original one in the relative
interval $[-1,n-1]$. This includes every possible cause of these
corrections. The gaps $b$ on $[-12,n+12]$ determine all these
chains since a chain spans at most four places and ends at a
spacing three. Partition the starting phases $f_i$ at the multiples
of $1/16$ and at the wraps of the $n+26$ shifted floors defining
these gaps. Use left-closed, right-open cells. There are fewer
than $2n$ cells, each with a common mechanical word and layout.

In a cell let $N_j$ be the number of included chains of size $j$.
An included chain consumes five or seven positions up to but
excluding the first one of the next chain. The resulting interval
has length $B=5N_2+7N_3$ with $|B-n|\le20$. Its number of ones
$U=2N_2+3N_3$ differs from $\lambda B$ by at most one by the
floor formula. Since $N_2=3B-7U$ and $N_3=5U-2B$, we have
$$
 |N_2-an|,\ |N_3-bn|\le100,\qquad
 a=7\theta-11,\quad b=8-5\theta,\qquad 2a+3b=\lambda_0.
 \tag{2}
$$
Counting whole chains adds at most ten ones to the original
window $[0,n-1]$, since only the end chains can contribute extra
ones.

## 3. Identifying ordered pairs

Put $z_i=2^{d_i}x_i$. Then $2^{b_i}z_{i+1}=3z_i+2^{d_i}$.
In any one cell consider the records
$$
 \left(2^{d_{i+t}}-2^{d_{j+t}}\right)_{0\le t<n}
 \quad\text{for ordered pairs }(i,j).
 \tag{3}
$$
If two records agree, the difference $E_t$ of the corresponding
two differences of $z$ values satisfies $2^{b_{i+t}}E_{t+1}=3E_t$.
All $2E_t$ are integers. Thus $3^n\mid2E_n$ and $|2E_n|<8X$
since $0<2z_i\le4X$. It follows that $E_n=E_0=0$.

Write the equality at zero as a signed sum with two positive and
two negative terms, allowing repetitions. Let $L$ take this same
signed sum over the participating indices. For all integer $t$ put
$$
 c_i(t)=2^{d_i+G_{i+t}-G_i},\quad Z_i(t)=c_i(t)x_{i+t},
 \qquad Z_i(t+1)=3Z_i(t)+c_i(t).
$$
Here $LZ(0)=0$. At each $t$, the exponents
$t\beta+s_{i+t}+f_i-\text{constant}$ span at most
$W+1/16<2$. Hence all $c_i(t)$ divided by the smallest of them
are 1 or 2. If $LZ(t+1)=0$ the normalized signed coefficient
sum is divisible by three, by the recurrence and integrality of
the normalized sites. It belongs to $[-2,2]$, so vanishes.
This proves $Lc(t)=LZ(t)=0$ backwards indefinitely.
As $c_i(t+q)=2^p c_i(t)$, the coefficient identity holds for all
integer $t$.

Let $R$ shift a sequence forward by one index. The identity is a
rational relation on the shifts $R^i v$, $0\le i<q$, of
$v(t)=2^{G_t}$, with coefficients the signed multiplicities
times $2^{d_i-G_i}$. But $R^q v=2^p v$, and $T^q-2^p$ as a
polynomial in an indeterminate $T$ is irreducible over the
rationals. Indeed $2^{p/q}$ generates $2^{1/q}$ by coprimality,
and the latter has degree $q$ by Eisenstein at two. A nonzero
relation of degree below $q$ would be coprime to this polynomial
and would force $v=0$. The signed multiplicities must vanish.
Thus every off-diagonal ordered pair in (3) is unique and no such
pair gives the diagonal record.

## 4. Selecting whole chains

Suppose the global fraction of stationary original ones is at most
$0.0954$ (low case) or at least $0.7044$ (high case). Use the
following rational parameters.

| Case | $s$ | $r$ | $u$ | $z$ | $w$ | $v$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Low | 0.0955 | 0.649 | 0.146 | 0.52 | 0.235 | 0.76 |
| High | 0.704 | 0.6405 | 4.3 | 1 | 0.21 | 0.05 |

For at least $q/1000$ starts the number of stays in $[0,n-1]$
is at most $s\lambda_0 n$ in the low case, or at least that in
the high case. Indeed its mean is the global fraction times
$\lambda n$. In the low case use $1-954/955>1/1000$.
In the high case the maximum is at most $\lambda_0 n+1$, so the
required fraction is at least
$$
 \frac{0.0004\lambda_0 n-10^{-6}}{0.296\lambda_0 n+1}>1/1000.
$$
Fix a cell with at least $q/(2000n)$ such starts.

The pattern of a chain is its word of choices left, stay or right.
Weight each stay by $u$. Excluding right followed by left gives
the two pattern sums
$$
 P_2(u)=3+4u+u^2,\qquad P_3(u)=4+10u+6u^2+u^3.
$$
Select each chain position in the common layout independently
with probability $r$. For a fixed start and a fixed pattern that
occurs $m'$ times, the selected count is binomial with mode
$\lfloor(m'+1)r\rfloor$, as seen by the ratio of consecutive
masses. Its probability at this mode is at least $1/(n+1)$
since $m'\le n$. The $8+21=29$ events for this start concern
disjoint positions. Averaging over selections therefore gives
one selection and $M$ starts attaining every mode with
$$
 M\ge\frac{q}{2000n(n+1)^{29}},\qquad \log M>0.30670n.
 \tag{4}
$$
For the last inequality use (1) and
$23+30\log(n+1)<0.00006n$, true at $50\,000\,000$ and preserved
by differentiation.

Each selected pattern count differs from $r$ times its total by
at most one. By (2), the selected counts of chains of each length
differ from $ran,rbn$ by at most 130. The selected stay count is
at most $rs\lambda_0 n+97$ in the low case and at least
$rs\lambda_0 n-97$ in the high case, allowing $3\cdot29$ for the
modes and ten for the ends. The same bounds apply to the
unselected chains with $1-r$ replacing $r$. Their number of
original ones differs from $(1-r)\lambda_0 n$ by at most 650.

Let $A$ be the number of distinct selected patterns, meaning here
the complete assignments on all selected chains of the $M$ starts.
The product of the $P_j$ sums bounds the total weight. Each
assignment has weight $u$ to its selected stay count. Use the
upper stay bound when $u<1$ and the lower one when $u>1$. Thus
$$
 \log A\le rn\big(a\log P_2(u)+b\log P_3(u)-s\lambda_0\log u\big)
 +6000.
 \tag{5}
$$

## 5. Entropy of the other chains

Take a uniform start $I$ among the $M$ starts. Given its selected
pattern $C$, sample $J$ independently with the same conditional
law. On unselected chains record a star at each agreement and the
ordered choices at each disagreement. Call this full record $D$.
It determines (3). Indeed at an original one a left move adds
$-1/2$ to the correction $2^{d_i}-1$ at its own boundary, a right
move adds one at the next boundary and a stay adds nothing.
Disjointness permits addition of these contributions, and matching
choices cancel.

Write $H$ for entropy in bits. The pair entropy is
$H(C)+2H(I\mid C)=2\log M-H(C)$. Off the diagonal $D$ determines
the ordered pair by Section 3. Each nonempty class contributes
exactly $1/M$ to the diagonal probability, and on the diagonal
at most $\log M$ bits are lost. Therefore
$$
 H(D)\ge2\log M-\log A-(A/M)\log M.
 \tag{6}
$$

For a single chain record let $m'$ be the **minimum** total
number of stays in two patterns realizing the record. Let $i'$
count mismatches involving a stay and $k'$ count opposite moves.
Give the record weight $z^{m'}w^{i'}v^{k'}$. To compute $Q_j$,
the sum of weights for length $j$, enumerate the ordered pairs of
allowed words, group them by the record and take the minimum over
each group. There are 41 groups at length two and 239 at length
three.

At one unselected original one let $t$ be the conditional stay
probability given $C$. The stay mismatch probability is
$2t(1-t)$. The probability of opposite moves is at most
$(1-t)^2/2$ by the product bound for the two direction
probabilities. The minimum stay count cannot exceed the actual
total. Since $z,w,v\le1$, the expected negative log weight of
a chain is bounded by the sum over its positions of
$$
 F(t)=-2t\log z-2t(1-t)\log w-\tfrac12(1-t)^2\log v.
$$
Both rows satisfy $w^4<v$, so $F''=\log(w^4/v)<0$. Use the tangent
$F(s)+(t-s)F'(s)$ and average over $C$. The sum of the averaged
$t$ values is the expected unselected stay count. The derivative
is positive in the low case and negative in the high case, so
the respective bounds in Section 4 give upper bounds in both.

Entropy is at most the expected negative logarithm of the product
of the normalized record weights. This follows from nonnegativity
of relative entropy, or directly from $\ln x\le x-1$. No
independence between chains is needed. Including the normalization
terms gives
$$
 H(D)\le (1-r)n\big(a\log Q_2+b\log Q_3+\lambda_0 F(s)\big)+6000.
 \tag{7}
$$

## 6. Strict margins

The final two columns bound the coefficients of $n$ in (5) and
(7) strictly from above.

| Case | $Q_2$ | $Q_3$ | Interval for $F'(s)$ | (5) | (7) |
| --- | ---: | ---: | --- | ---: | ---: |
| Low | 7.49632376 | 16.783237883648 | $(4.90,4.92)$ | 0.30634 | 0.30645 |
| High | 3.6284 | 6.783568 | $(-3.13,-3.11)$ | 0.30624 | 0.30625 |

The two error allowances follow from
$$
 130\log(P_2(u)P_3(u))+97|\log u|<6000,
$$
$$
 130\log(Q_2 Q_3)+650|F(s)-sF'(s)|+97|F'(s)|<6000.
$$
For rational enclosures reduce arguments by powers of two to
$1\le x\le2$. With $y=(x-1)/(x+1)$ use
$$
 0\le\ln x-2\sum_{i=0}^{15}\frac{y^{2i+1}}{2i+1}
 \le\frac{2y^{33}}{33(1-y^2)}.
$$
The same bounds at two enclose the divisor $\ln2$.

By (1), both $\log A$ and $H(D)$ are below $0.30658n$ including
the errors. By (4), $(A/M)\log M<n2^{-0.00012n}<1$ since
$\log M\le\log q<n$. Equation (6) now contradicts (7) in both
cases, proving the strict bounds.
