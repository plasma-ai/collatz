---
name: theory/g1_tower/L3102_diffuse_primitive_return_bounds/_proof
desc: |
  Formal H1 clearance, forced four-macro geometry, bounded residual content,
  exact prefix normalization, and two elementary continuation-bank bounds.
tags: []
sources: []
created: 2026-10-26T06:14:50Z
updated: 2026-10-26T06:14:50Z
---

# theory/g1_tower/L3102_diffuse_primitive_return_bounds/_proof

***

## Formal H1

Let $D_i=\sum_{j<i}d_j$ and $c_i=D_i+i$ be the run starts. Their anchor
scores $B_i=3d_i-2c_i$ eventually strictly decrease, because

$$
B_{i+1}-B_i=3(d_{i+1}-d_i)-2(d_i+1)<0.
$$

Moreover $B_i\to-\infty$: $d_i=O(i)$ and $D_i$ is at least quadratic.
Inside a run, the score decreases by five per step. Every future score
maximum is therefore attained, and eventually every anchor is pd.
At the even exit of run $i$, the next anchor has maximum future score
$Q_i=3d_{i+1}-2$. At a position of remaining depth $n$ in that run,
present domination is exactly $5n\ge Q_i$. For sufficiently large $i$
this gives minimum pd depth $\lceil Q_i/5\rceil\to\infty$.
There are no late pd zero positions, since $Q_i>0$. Thus the full formal
H1 statement holds, not just unbounded depths or a subsequence condition.

## The only binary complementary geometry

Successive zero gaps $d_{i+1}+1$ strictly increase.
[[theory/g1_tower/L3101_convex_zero_gap_phase_bound/_index|L3101's paired
bound]] forces $k=2$. A macro with two zeros cannot occur twice: its
internal consecutive-zero gap would repeat. Each binary type occurs $k$
times in $u\bar u$, so both have at most one zero. Distinct equal-length,
equal-odd-count types cannot both have zero zeros; therefore each has one.

The four first-zero offsets form a strictly convex sequence using two
values twice each. The only possibility is
$a,a-\delta,a-\delta,a$, with $\delta>0$. The internal zero gaps are
$L-\delta,L,L+\delta$. If the first zero is the end of run $i$, then
$L=d_{i+2}+1$ and $1\le\delta\le h$.

Put $P=3^{L-1}$ and $Q=2^L$. Write the two macro deposits as
$E_0=2^a3^{L-a-1}$ and $E_1/E_0=(3/2)^\delta$. The
[[theory/g1_tower/L3100_signed_complementary_pullback/_index|signed-period
factorization]] removes $R=P+Q$ from the four-macro period form and gives

$$
A=(P-Q)(P^2+Q^2),\qquad
B=E_0(P^2-PQ+Q^2)+E_1PQ.
$$

Its window content $g_* =\gcd(A,B)$ satisfies

$$
g_*\mid
\gcd(P-Q,3^\delta+2^\delta)
\gcd(P^2+Q^2,3^\delta-2^\delta),
\qquad g_*\le3^{2h}-2^{2h}.
$$

Indeed the two factors of $A$ are odd and coprime: their gcd divides
$2Q^2$ and is odd. Reducing $B$ modulo them gives a unit times
$E_0+E_1$, respectively a unit times $E_1-E_0$. All powers of two and
three in these expressions are units modulo $A$. The displayed divisibility
and bound follow, including prime powers.

## Complete primitive content and precision

Let the window begin $r$ letters into run $i$. Then $t=c_i+r$ and
$a=d_i-r$. The full original-x-seed period form has content exactly

$$
g=R g_*3^r.
$$

For primes other than three, prefix pullback changes the coefficient pair
by a matrix with determinant a power of two times $3^{D_i+r}$.
Because its leading coefficient is odd, the content at every odd prime
other than three is precisely the original window content. For three,
$v_3(B)=L-a-1>r$. If $i\ge1$, the prefix deposit has valuation $r$,
while its slope has valuation $D_i+r>r$; hence the pulled-back constant
has valuation exactly $r$. For $i=0$ the prefix is all ones and the same
conclusion follows directly. Neither $R$ nor $g_*$ is divisible by three.

The full endpoint suffix agreement is exactly $a$: the starting suffix
first has a zero at offset $a$, while the next zero after the four-macro
window occurs later than offset $a$, by strict increase of the next gap.
Thus the primitive precision and slope are

$$
K=D_i+i+4L+d_i,\qquad U=3^{D_i}A/g_*.
$$

Set $\beta=\log_2 3$. Since the primitive height is at least $|U|$,

$$
s\le D_i+i+4L+d_i-\beta D_i-\log_2 A+\log_2 g_*.
$$

Here $\log_2 A=3\beta(L-1)+O(1)$ and $L=d_i+O(h)$. All terms other
than $-(\beta-1)D_i$ are $O(i)$, whereas $D_i$ grows at least
quadratically. The bound tends uniformly to minus infinity over all such
windows beginning in run $i$. Each earlier run has finitely many possible
cuts and its only possible length is $d_{i+2}+1$, so the global surplus
is bounded. Empty occurrence sets require no exception.

For $d_i=4+i$, necessarily $\delta=1$ and $g_*=1$. The only possible
extra prime is five, but $5\nmid3^{L-1}-2^L$: modulo five,
$3^{L-1}=(-1)^{L-1}2^{L-1}$, and $(-1)^{L-1}-2$ is nonzero.
All admissible cuts of a fixed run give the same primitive direction
and precision.

## All-ones and deep-period banks

Let $E_i$ be the deposit of the prefix to $c_i$, and set
$\Delta_i=3^{d_i}-2^{d_i+1}>0$. The original-x-seed forms are

$$
F_{\rm ones}=3^{D_i}M+(3^{D_i}+E_i),
\qquad K_{\rm ones}=c_i+d_i,
$$

$$
F_{\rm deep}=\Delta_i[3^{D_i}(M+1)+E_i]+2^{c_i+d_i},
\qquad K_{\rm deep}=c_i+2d_i+1.
$$

The precision is exact from the first mismatch with the proposed periodic
continuation: the next actual depth is strictly larger than $d_i$.
Both original x-roots are negative. Their full contents are

$$
g_{\rm ones}=1,\qquad
g_{\rm deep}=\begin{cases}1&i=0,\\3^{d_{i-1}}&i\ge1.\end{cases}
$$

To prove this, use
$E_i=3^{d_{i-1}}E_{i-1}+2^{c_i-1}$, which is prime to three for $i\ge1$.
A common divisor of $\Delta_i$ and the deep constant divides
$2^{c_i+d_i}$, so only a power of three can remain. Removing
$3^{d_{i-1}}$ from $\Delta_i E_i+2^{c_i+d_i}$ leaves

$$
\Delta_i E_{i-1}+3^{d_i-d_{i-1}}2^{c_i-1}.
$$

For $i\ge2$ this is nonzero modulo three. At $i=1$ the slope has
exactly $3^{d_0}$ as its three-part and the constant is divisible by that
power. Adding the slope to convert the y-seed to the x-seed preserves
the content.

The slope lower bounds for the primitive heights, and
$\Delta_i>3^{d_i-1}$, now give for $i\ge1$

$$
s_{\rm ones}\le-(\beta-1)D_i+i+d_i,
$$

$$
s_{\rm deep}
<-(\beta-1)D_i+i+(2-\beta)d_i+\beta d_{i-1}+1+\beta
\le-(\beta-1)D_i+i+2d_i+1+\beta.
$$

These tend to minus infinity. A cut $r$ ones into the same run multiplies
the entire original-seed all-ones form by $3^r$. Rotating the deep period
changes its local deposit to $3^r2^{d_i-r}$ and likewise multiplies its
complete pulled-back form by $3^r$. Full content division cancels that
factor; the longer prefix and shorter local agreement preserve the same
absolute precision. These leading cuts therefore do not alter the result.

## Scope and verification

The argument is about specified certificate families on formal H1 words;
it produces no positive integer orbit realizing them. Arbitrary period
windows, accidental numeric content outside these forms, $k=1$ pairs,
and growing-phase signed relations remain unbounded by this theorem.
The positional argument holds at the control multipliers too, but the
primitive estimates above are specifically for 3x+1. No inference about
all integer orbits of either control is made.

All deductions here are author-recorded. The local evidence checks the
explicit integer formulas on linear and aperiodic bounded-increment
instances; its finite ranges do not establish the infinite conclusion.
