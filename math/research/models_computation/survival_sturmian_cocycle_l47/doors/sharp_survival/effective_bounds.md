---
name: research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/effective_bounds
desc: |
  Explicit all-length survival bounds, the rational floor (193/100)^(k-23),
  uniform boundary mass, and an exponential endpoint tail. A coefficient
  recurrence reduces the upper constants to finite exact certificates.
tags: []
sources: []
created: 2026-09-15T07:45:00Z
updated: 2026-09-15T07:45:00Z
---

# research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/effective_bounds

***

Put $\beta=\log_3 2$, $q=(1-\beta)/\beta$, and $r=2^{H(\beta)}$.
Use the boundary-seeded counts and the integer excess
$E_k=a_k-\lceil\beta k\rceil$ from the
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/_index|sharp-survival generating identity]].
The following bounds hold at **author standing** for every integer $k\ge1$:

$$
\frac{r^k}{16k^{3/2}}\le N_3(k)\le\frac{32r^k}{k^{3/2}},
\qquad N_3(k)\ge\left(\frac{193}{100}\right)^{k-23}.        \tag{1}
$$

For a uniformly chosen surviving word,

$$
\mathbb P(E_k=0)\ge\frac1{512},\qquad
\mathbb P(E_k\ge h)\le2048\left(\frac34\right)^h
\quad(h\ge0).                                               \tag{2}
$$

For each integer $e\ge0$ there is also the explicit bound

$$
\mathbb P(E_k=e)\ge\frac1{512\,3^e}
\quad\text{when }k\ge10(e+1).                               \tag{3}
$$

The constants are convenient certified bounds, not optimal ones.
The lower estimates below are elementary analytic consequences. The upper
estimates use the generating identity, a primary factorial estimate, and
the finite certificates listed explicitly below. The finite-to-infinite
step is proved; it is not extrapolation from a computed range.

## A lower bound without asymptotic remainders

Let $Z$ have the binomial distribution with parameters $k,\beta$, and put
$m=\lceil\beta k\rceil$, $\delta=m-\beta k\in(0,1)$. Its variance
is at most $k/4$. Chebyshev's inequality puts probability at least $3/4$
in $|Z-k\beta|<\sqrt{k}$. This interval contains at most
$2\sqrt{k}+1\le3\sqrt{k}$ integers. The largest point probability is
therefore at least $1/(4\sqrt{k})$.

The mode $\lfloor(k+1)\beta\rfloor$ is either $m$ or $m-1$.
In the latter case, for $k\ge2$,

$$
\frac{\mathbb P(Z=m)}{\mathbb P(Z=m-1)}
=\frac{\beta(k-m+1)}{(1-\beta)m}
\ge\frac{\beta k}{\beta k+1}>\frac12.
$$

For $k=1$ the mode is $m$. Since $\beta<2/3$, we have $q>1/2$,
and the exact tilt gives

$$
\binom{k}{m}=r^kq^\delta\mathbb P(Z=m)
\ge\frac{r^k}{16\sqrt{k}}.                                 \tag{4}
$$

Positivity of the coefficients in the bivariate exponential identity gives
$G_\beta(k,m)\ge k^{-1}\binom{k}{m}$. This proves the lower half
of (1). It also proves the first part of (2) once the upper half is known.

For $e\ge1$ and $0\le i<e$, the binomial ratio is

$$
\frac{\binom{k}{m+i+1}}{\binom{k}{m+i}}
=\frac{k-m-i}{m+i+1}
\ge\frac{(1-\beta)k-e}{\beta k+e+1}\ge\frac13
$$

provided $(3-4\beta)k\ge4e+1$. The exact bound
$\beta<631/1000$ makes $k\ge10(e+1)$ sufficient, and also keeps
the requested endpoint at most $k$. Multiply these ratios, use (4),
and divide by the upper bound in (1) to obtain (3).

## A finite-to-infinite coefficient bound

Suppose $a_0=0$, $0\le a_n\le A n^{-3/2}$, and

$$
\sum_{n\ge0}c_nz^n=\exp\left(\sum_{n\ge1}a_nz^n\right),
\qquad \sum_{n\ge0}c_n\le S.
$$

If $c_n\le K n^{-3/2}$ for $1\le n\le n_0$, and

$$
\sqrt2 AS+\frac{4AK}{\sqrt{n_0}}\le K,                     \tag{5}
$$

then the same bound holds for all $n\ge1$. Differentiating the formal
identity gives $n c_n=\sum_{j=1}^n j a_jc_{n-j}$. In an induction
step $n>n_0$, terms with $j>n/2$ contribute at most $\sqrt2 AS$
to $n^{3/2}c_n$. For the other terms, use the inductive bound on
$c_{n-j}$ and $\sum_{j\le n/2}j^{-1/2}\le2\sqrt{n/2}$.
Their contribution is at most $4AK/\sqrt n$. This proves (5).
The constant coefficient $c_0=1$ is included in $S$.

The required mass bound is also effective. For an integer $M\ge1$,

$$
\sum_{n\ge1}a_n
\le\sum_{n=1}^M a_n+\frac{2A}{\sqrt M},\qquad
\sum_{n\ge0}c_n=\exp\left(\sum_{n\ge1}a_n\right).         \tag{6}
$$

The integral bound on the summable tail proves the first inequality;
monotone summation proves the second identity.

## Uniform logarithmic coefficients

For $x\in\{1,4/3\}$ put

$$
N_n(x)=\sum_aG_\beta(n,a)x^a,\quad
B_n(x)=\sum_{a>\beta n}\binom na x^a,\quad r_x=rx^\beta.
$$

The generating identity identifies
$a_n(x)=B_n(x)/(n r_x^n)$ and $c_n(x)=N_n(x)/r_x^n$.
We claim

$$
a_n(1)\le2n^{-3/2},\qquad a_n(4/3)\le4n^{-3/2}.           \tag{7}
$$

The
[[../library/robbins_1955_stirling_formula/_index|Robbins remainder bounds, checked against the primary page images]],
give $n!=C n^{n+1/2}e^{-n+d_n}$ with
$C>e^{11/12}>5/2$ and $1/(12n+1)<d_n<1/(12n)$.
The last elementary exponential comparison follows already from the
Taylor sum through degree eight. For $1\le m<n$, the remainder in
the factorial ratio is negative, so, with $t=m/n$ and natural-log entropy
$h(t)=-t\log t-(1-t)\log(1-t)$,

$$
\binom nm<\frac{2e^{nh(t)}}{5\sqrt{nt(1-t)}}.              \tag{8}
$$

For $m=\lceil\beta n\rceil<n$, consider
$e^{n(h(t)+t\log x)}/\sqrt{t(1-t)}$ on
$\beta\le t\le1-1/n$. Its logarithmic derivative is

$$
n\log\frac{x(1-t)}t+\frac{2t-1}{2t(1-t)}<0.
$$

Indeed $n(1-t)\ge1$, $t\ge\beta>5/8\ge1-1/(2x)$, and
$\log(t/[x(1-t)])\ge1-x(1-t)/t$ give the inequality directly.
Thus (8)'s weighted right side is largest at $t=\beta$.
Successive weighted binomial terms have ratio at most $qx<1$. Hence

$$
a_n(x)\le
\frac{2}{5(1-qx)\sqrt{\beta(1-\beta)}}n^{-3/2}.            \tag{9}
$$

The exact bracket $6309/10000<\beta<631/1000$ proves that the
constant in (9) is less than 2 for $x=1$ and less than 4 for $x=4/3$.
For $n=1,2$ only the all-ones terminal word occurs and $r_x>x$;
these two cases obey (7) separately. For $n\ge3$, $\beta<2/3$
ensures $m<n$ as required. Every real-constant comparison just used is
reduced to the rational and integer checks described next.

## Exact finite certificates

Write $u=1931/1000$ and $v=28953/12500$. We have $r>u$ and
$r_{4/3}>v$. To certify this without logarithmic numerics, the function
$h(t)+t\log x$ is decreasing on the bracket for $\beta$. Substitute
$t=631/1000$, raise to the thousandth power, and clear denominators.
The resulting two integer inequalities are checked in the evidence.
The bracket for $\beta$ itself is checked by comparing $3^{6309}$ with
$2^{10000}$ and $3^{631}$ with $2^{1000}$.

The finite obligations are:

| Normalization | Prefix bound | Logarithmic prefix sum |
| --- | --- | --- |
| $x=1$ | $N_n(1)n^{3/2}\le32u^n$ for $1\le n\le1024$ | $\sum_{n=1}^{256}B_n(1)/(nu^n)<91/50$ |
| $x=4/3$ | $N_n(4/3)n^{3/2}\le128v^n$ for $1\le n\le4096$ | $\sum_{n=1}^{512}B_n(4/3)/(nv^n)<12/5$ |

The checker rebuilds the prefix counts with exact powers for the strict
boundary. For the marked row it uses integer letter weights 3 and 4,
so the count is exactly $3^nN_n(4/3)$. Squared inequalities remove all
square roots; binomial tails and finite logarithmic sums are exact
integers and fractions. Literal endpoint counts cross-check both DPs
through length 64. Decreasing the finite-bound constants to 8 and 32
respectively makes the certificate tests reject.

For the unmarked series, (6) now gives
$\sum a_n<91/50+1/4=207/100<3\log2$, so $\sum c_n<8$.
For the marked series, $8/\sqrt{512}<9/25$ gives
$\sum a_n<12/5+9/25=69/25<4\log2$, so $\sum c_n<16$.
Here $\log2>69/100$ follows from the first two terms
$2/3+2/81$ of its positive atanh series.

Apply (5) with $(A,S,K,n_0)=(2,8,32,1024)$ and
$(4,16,128,4096)$. The sufficient comparisons are
$16\sqrt2+8<32$ and $64\sqrt2+32<128$, both following from
$\sqrt2<3/2$. This proves the upper half of (1) and

$$
N_k(4/3)\le128\,r_{4/3}^k/k^{3/2}.                         \tag{10}
$$

Since $\mathbb E[x^{E_k}]=x^{-\delta_k}c_k(x)/c_k(1)$,
(4) and (10) give $\mathbb E[(4/3)^{E_k}]\le2048$.
Markov's inequality proves (2)'s tail bound, with the integer-excess
translation retained.

## An all-length rational floor

Put $\rho=193/100$. Since $r>1931/1000$,
$r/\rho>1+1/1930$. For $k\ge2$, the binomial theorem gives

$$
\left(1+\frac1{1930}\right)^{2k}
\ge\frac{\binom{2k}{3}}{1930^3}
\ge\frac{k^3}{2\,1930^3}.
$$

The last inequality follows by factoring the difference as
$k(5k-2)(k-2)/6\ge0$. The exact integer guard
$\rho^{46}>512\,1930^3$, together with the lower half of (1),
proves $N_3(k)\ge\rho^{k-23}$. At $k=1$ this follows from
$N_3(1)=1$. Thus the new rational floor requires no larger window
enumeration and holds at the author standing of this derivation.

## Window and arithmetic consequences

For a length-$L$ driving block $w$, write $C_e(w)$ for its column sum
from excess $e$. The
[[theory/models_computation/L497_m3_survival_growth_floor/_index|inherited L497 block partition and column monotonicity]]
and (3) give, for integers $h\ge1$ and $k\ge10(h+1)$,

$$
\frac{N_3(k+L)}{N_3(k)}\ge
\min_w\left(C_0(w)+\frac{C_h(w)-C_0(w)}{512\,3^h}\right). \tag{11}
$$

The minimum is over L497's finite list of $L+1$ blocks. This is a
specific replacement for resetting all mass to excess zero. If a block
contains a 1, then $C_1(w)>C_0(w)$: take the zero branch through the
first driving 1 and thereafter always take the one branch. This path
survives from excess 1, whereas it dies at that first driving 1 from
excess 0. The usual path shift accounts for every other path. For $L\ge2$
every allowed block contains a 1 because $\beta>1/2$. Thus (11) with
$h=1$ strictly improves the worst-column floor by at least $1/1536$.
The direct floor in (1) is already stronger than the original 19/10
certificate; no numerical evaluation of the marked window minimum is
claimed here.

In the notation of the
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/arithmetic|affine first-failure argument]],
the same upper constant makes its finite arithmetic consequence explicit:
for integers $X\ge2$, $k=\lceil\log_2X\rceil$, and
$h_0=H(\log_3 2)$,

$$
E_k(X)\le360k^{143/10}+64\frac{X^{h_0}}{k^{3/2}}.           \tag{12}
$$

This uses L328 at its inherited standing and $r<2$ in addition to (1).
It counts starts without an actual descent by $k$. It still leaves
individual residue positions and positive-integer compatibility open;
all survival bounds above remain unchanged for the $3n-1$ comparison.

## Re-running the certificate

From the repository root, run the sharp-survival `evidence/main.py`
using its documented uv command. Both quick and full modes execute all
finite obligations in the table; quick mode reduces the unrelated
exhaustive and affine checks. The reusable checker implementation is
`evidence/util/effective_bounds.py`. Its finite upper bounds and log sums
are inputs to the proved bootstrap, while its smaller comparison tests
are author checks of the implementation. No independent tier or Lean
admission is asserted.
