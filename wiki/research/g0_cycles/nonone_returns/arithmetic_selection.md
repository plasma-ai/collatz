---
name: research/g0_cycles/nonone_returns/arithmetic_selection
desc: "Whole-conductor target admission, proper-period choices and exact limits of finite chart searches."
tags: []
sources: []
created: 2026-10-28T03:49:12Z
updated: 2026-10-28T03:49:12Z
---

# research/g0_cycles/nonone_returns/arithmetic_selection

***

The ordinary selector is open. The useful arithmetic reduction is
[[theory/g0_cycles/L8615_full_conductor_chart_admission/_index|full-conductor target admission]]:
for one paired source $w=n/q=D/\Delta$, let $g=\Delta/q$.
A positive word $v$ with the source counts $(K,A)$ gives a target
whose denominator divides $q$ exactly when $g\mid\rho(v)$.
Once such a word is supplied, both affine clocks and the intercept can
be reconstructed around that actual source. This is an equivalence,
not a coverage theorem. For an ordinary source $g=\Delta$.

## An explicit seven-cancellation stratum

Suppose $g=7$. Write $B=A-K=2n$, with $n$ the number of labels,
and $S=\sum s_i$. Then $7\mid\Delta$ gives $S=0\pmod6$.
Since the source is nontrivial and positive, $S\ge6$, $n\ge5$,
$K\ge16$ and $B\ge10$. Indeed $n\le4$ would force $S=6$
when nonzero and $2^A\le3^K$.

The following target words have counts $(K,A)$:

| $K\pmod6$ | Target word | Numerator |
|---:|---|---|
| 0 | $1^{K-1},B+1$ | $3^K-2^K$ |
| 2 | $2,1^{K-2},B$ | $5\cdot3^{K-1}-2^{K+1}$ |
| 4 | $1^4,3,1^{K-6},B-1$ | $339\cdot3^{K-5}-2^{K+2}$ |

The numerator formulas follow from the defining sum for $\rho$;
reduction modulo seven proves full admission in each stated case.
Each word has an exponent at least three. If it is primitive its
block count drops, and if it repeats its primitive excess drops.
This proves a rational-stratum construction. It does not settle the
ordinary residual, whose even counts give
$\Delta=(2^{A/2}-3^{K/2})(2^{A/2}+3^{K/2})>7$.

For example, both source label words

```text
20221121020122212201200101000001111120022212222200
22212001212200201202211021002021020221120101002211
```

have counts $(154,254)$ and $g=7$. The primitive target
$1^4,3,1^{148},99$ has two blocks instead of100. Their exact
affine reconstructions are replayed from these complete source words.
A miss in a bounded chart scan on these words therefore does not
obstruct unrestricted chart selection.

## Proper count divisors and the failed half choice

For $r\mid\gcd(K,A)$, let

$$
\delta_r=2^{A/r}-3^{K/r},\quad
g_r=\frac{\delta_r}{\gcd(q,\delta_r)}.
$$

The full target condition for $u^r$ is $g_r\mid\rho(u)$.
The permitted denominator is a divisor of
$Q_r=\gcd(q,\delta_r)$, a single integer retaining all prime powers.
No choice of $r$ is known to work for every ordinary source.

Source011211 has $(K,A)=(18,30)$, $\Delta=686321335$,
$w_0=1936/7493$ and $g=91595$. At the half counts $(9,15)$,
$\delta_2=g_2=13085$ and $Q_2=1$. Exhausting all3003 positive
compositions of15 into9 parts finds no numerator divisible by13085.
Thus no chart, of any slope or preperiod, produces this half return
with denominator containment. This is a complete rational
counterexample to the forced-half rule, not to adaptive period choice.

The third-count word $u=1^5,5$ repairs it:
$\rho(u)=665$, $\delta_3=295$, and $y=133/59$.
Its threefold presentation has the source counts and the full admission.
At the source's zero boundary an explicit entry is

$$
Y_0=1+\frac{9359519}{2916}w_0=\frac{35712359}{43011}.
$$

Its native preperiod is332232323, followed by the primitive period
$1^5,5$. The periodic rank is $(4,1)$ against source $(12,12)$.
The preperiod is fully replayed and does not enter the primitive rank.

### Complete small-denominator cell tests

For a target of counts $(k,a)$ and reduced denominator dividing $Q$,
put $N_i=Qy_i$. These are positive odd integers and

$$
2^a=\prod_i\left(3+\frac{Q}{N_i}\right).
$$

If $M$ is their minimum, $2^a\le(3+Q/M)^k$. Thus every such cycle
has minimum below an integer $B$ satisfying
$(3B+Q)^k<2^aB^k$. An exact integer binary search finds this bound;
testing every odd $N<B$ under $3N+Q$ decides the complete cell.

For source011121101211, counts $(36,60)$ and $g=5404105$, the
half cell $(18,30,Q=127)$ has bound727 and is empty. The third
cell $(12,20,Q=1753)$ has bound10029 and contains the target
$1^7,2,1,4,1,5$. The quarter, sixth and twelfth cells have $Q=1$
and are empty. Conversely source000112001220011001 has an empty
third cell $(16,28,Q=95)$ with bound262, while a quarter target
$1^6,2,1,2,1,2,7$ is admitted. These exact tests show why a
preferred divisor cannot be selected from the examples alone.

## Stationary charts do not form a proved finite atlas

At fixed slope class $C$ prime to six, every chart
$C\,2\,3^jw+1$, $j\in\mathbb Z$, is stationary for source zero
with target22. A target step around the virtual fixed point1 changes
$(h,j)$ by $(-2,1)$, preserving $h+2j$. The displayed family has
distinct invariants $1+2j$, so a finite stationary-class graph requires
an additional bound. A finite search over $j$ supplies no such bound.

Nor do independent long source runs force stationarity without a bound
on entry charts and transients independent of the run lengths. The
whole source may select an entry or an internal cut depending on those
lengths. The available classifications must be read at their precise
one-block or bounded-search scopes.

For example, the complete positive-slope charts $pw+b$ with
$p,b\in\mathbb Z[1/6]$ stationary in one block at both source
labels1 and2 are:

| p | b | Value at $1/5$ | Value at $-5/17$ |
|---|---|---|---|
| 29 | -2 | 19/5 | -179/17 |
| 68/3 | 5/3 | 31/5 | -5 |
| 34 | 3 | 49/5 | -7 |
| 18 | 1 | 23/5 | -73/17 |
| 64/3 | 1/3 | 23/5 | -101/17 |
| 79/3 | -2/3 | 23/5 | -143/17 |
| 67/3 | 4/3 | 29/5 | -89/17 |
| 24 | 1 | 29/5 | -103/17 |
| 71/3 | 8/3 | 37/5 | -73/17 |
| 27 | 2 | 37/5 | -143/17 |
| 32 | 1 | 37/5 | -143/17 |

To derive the list, enumerate the six positive compositions with
counts $(3,5)$ and the ten with counts $(4,6)$. Their fixed values
are respectively
$\{19,31,49,23,29,37\}/5$ and
$-\{65,89,125,179,73,101,103,143,85,119\}/17$.
For each pair put $p=85(y_1-y_2)/42$, $b=y_1-p/5$, and retain
exactly the coefficients in $\mathbb Z[1/6]$. The eleven remaining
pairs are checked by their exact affine rows.

The extra chart $(67/3)w+4/3$ has one-block targets212 and1131.
Its predecessor $(268/9)w+13/9$ crosses source zero with target41
to $(134/9)w+1$. At the source-two fixed point the latter target
follows

$$
-517/153,\ -233/51,\ -27/17,\ -1/17,\ 7/17,\
19/17,\ 37/17,\ 1/17,\ 5/17,\ 1/17.
$$

The exponents are136111725. It enters a target cycle with counts
$(2,7)$ rather than the desired $(4,6)$ stationary cycle. This
refutes that specific seam repair, not every return in slope class67.

The compatible
[[theory/g0_cycles/L8614_class_seven_long_one_returns/_index|class-seven long-one generator]]
is an exact language theorem. Its complement is not a proved set of
globally forbidden patterns for that slope class. Likewise rational
V7 rejection by the older dictionaries is kept at that scope.

## Standing and remaining construction

The identities, finite classifications, explicit witnesses and complete
small-cell exclusions above are author-recorded. The full-g supplier
is still open: produce a strict zero-residue target from one ordinary
closed source, or couple the actual source-conditioned returns until
that complete target appears. Preperiod transitivity merely connects
an existing periodic target to an allowed chart. It supplies no
periodic target and cannot replace ordinary full-conductor closure.
