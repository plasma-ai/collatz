---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/adaptive_stopping
desc: |
  Bounded inverse stopping policies give a complete cycle-only
  consumer and one complete positive certificate. Un-killed fixed
  horizons and fixed height multiples fail. Existence of a certificate
  at every required positive integer remains open.
tags: []
sources: []
created: 2026-10-21T15:39:19Z
updated: 2026-10-21T15:39:19Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/adaptive_stopping

***

The target remains L526, every positive shortcut Collatz periodic
point being one or two. This is a different sufficient construction
from the all-time rate in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/_index|inverse
sketch]]. Its bounded stopping policies have a complete cycle
consumer. Their existence at every required integer is unproved.
All arguments here are Plasma AI author work at tier 0.

[[theory/g0_cycles/L940_adaptive_inverse_stopping_certificate/_index|L940
records the conditional consumer, finite-height approximation, and
one complete positive certificate]]. The remaining arguments below
test suppliers for its all-integer hypothesis.

## A bounded stopping construction

Let $F=\{1,3,\ldots,199999\}$, let $s>1$, and choose $c>1$ with

\[
 \log c>\frac{s}{600000}.                              \tag{1}
\]

Use every actual positive odd inverse branch
$R_a(n)=(2^a n-1)/3$. Define $J_0(n)=1$ outside $F$ and zero on
$F$, and, for $k\ge0$, define

\[
 J_{k+1}(n)=
 \begin{cases}
 0,&n\in F,\\
 \min\left(1,c\sum_a(3/2^a)^sJ_k(R_a(n))\right),&n\notin F.
 \end{cases}                                         \tag{2}
\]

The sum is complete. Since $0\le J_k\le1$, its convergence follows
from the geometric exponent sum, without any Green-tail assumption.
The sequence is nonincreasing: $J_1\le J_0$, and the operation in
(2) preserves order.

The value $J_k(n)$ is the minimum cost of a policy that stops each
inverse path within $k$ steps. Stopping pays one, reaching $F$ pays
zero, and continuing along exponent $a$ multiplies cost by
$c(3/2^a)^s$. At a continuing vertex every branch is retained.
The depth is bounded; the number of terminal branches need not be
finite. The finite-height version below represents its infinite
boundary by exact geometric tails.
Induction on $k$ proves this interpretation; the infinite exponent
sum is finite at each induction step. The open supplier is

\[
 \text{for every positive odd }n\notin F,
 \quad J_{k(n)}(n)<1\text{ for some finite }k(n).        \tag{3}
\]

There is no common bound on $k(n)$. The terminal payment in (2) is
part of the construction, not a discarded remainder.

### Complete cycle consumer

Suppose a nontrivial positive odd cycle exists. The finite entry
result in
[[theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth/_index|L933(f)]]
makes it disjoint from $F$. If its odd length is $K$ and its exponent
sum is $A$, the literal cycle identity gives

\[
 0<A\log2-K\log3<K/600000.
\]

Consequently the product of the priced inverse edge weights around
the cycle is

\[
 G=c^K(3^K/2^A)^s>1.                                  \tag{4}
\]

Write $g_i$ for those edge weights in inverse order and put
$\rho=G^{1/K}>1$. On this finite cycle choose positive numbers
$h_i$ with $g_i h_{i+1}=\rho h_i$; consistency follows from
$\prod_i g_i=\rho^K$. Scale them so that $\max_i h_i=1$.
Since $J_0=1$ on the cycle, induction in (2) gives

\[
 J_{k+1}(n_i)\ge\min(1,g_i h_{i+1})
             =\min(1,\rho h_i)\ge h_i.
\]

At a vertex where $h_i=1$, every $J_k(n_i)$ therefore equals one.
This contradicts (3). The argument retains every cycle length and
every later return. It does not assume that an arbitrary orbit
enters $F$, and it does not infer an all-time rate from a first
arrival. Thus (3) implies all of L526.

For the concrete construction take

\[
 s=\frac32,\qquad c=\frac{200001}{200000}.              \tag{5}
\]

Indeed $\log c>1/200001>1/400000=s/600000$. These parameters
are unrelated to the fixed geometric tilt required by L908.

The cycle argument also gives a useful sign check on the operation,
without supplying an integer termination theorem. For the different
map $U_-(x)=(3x-1)/2^{v_2(3x-1)}$, the literal cycle is
$5\to7\to5$, with exponents one and two. With exceptional set $\{1\}$,
at $s=2$ the priced inverse edges on this cycle are
$g_5=9c/16$ and $g_7=9c/4$. For (5)'s price,
$g_5<1<g_5g_7$. The lower vector $(h_5,h_7)=(g_5,1)$ is
preserved by the stopping recurrence, so $J_k(7)=1$ at every
depth for that different operator. Thus the stopping construction
itself does not erase a known positive cycle of the minus map.

### What this changes, and what it does not

At matching parameters, an all-time bound
$T_s^m1(n)\le C(n)e^{-dm}$ with $d>\log c$ implies (3), since
$J_m(n)\le c^mT_s^m1(n)$. The reverse inference is not valid for
general positive kernels, even when their complete critical Green
functions are finite.

For an exact auxiliary example, take a root with one finite arm of
length $j$ for each $j\ge1$. The edge into arm $j$ has weight
$1/(j(j+1)(j+2))$; subsequent arm edges have weight one, and the
last vertex has no children. Every nonroot vertex has one forward
parent. At the root the total row weight is $1/4$, and

\[
 T^m1(\text{root})=\frac1{2m(m+1)}\quad(m\ge1),\qquad
 \sum_{m\ge0}T^m1(\text{root})=\frac32.                 \tag{6}
\]

Each arm vertex has a finite block of zero cost. At the root one
step costs $c/4<1$ for (5). Thus every vertex has a finite priced
stopping certificate, while the root has no exponential all-time
bound at any positive rate. This is a weighted-forest example, not
a Collatz path or a counterexample to the commissioned rate.

The distinction makes (2) a useful operation to attempt: its local
certificates do not have to bound all excursions after stopping.
It does not prove that the Collatz instance terminates, that (3)
follows from L526, or that the original occupation estimate holds.
Merely posing (3) is not quantitative progress toward L526.

## Fixed logarithmic horizons fail

The first attempted supplier chose one depth
$m=bL(n)$, where $L(n)$ is the least integer with $n+1\le3^{L(n)}$,
and tried $c^mT_s^m1(n)<1$. Exact positive paths defeat the choices
$b=1,2,4,8$:

| $b$ | Source | Root $n$ | $L(n)$ | $m$ | Exponent sum $A$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 15551 | 252233 | 12 | 12 | 15 |
| 2 | 1915 | 252233 | 12 | 24 | 31 |
| 4 | 28331 | 239419 | 12 | 48 | 73 |
| 8 | 94959 | 211729 | 12 | 96 | 151 |

In each row $3^m>2^A$, so this one literal inverse word gives
$T_s^m1(n)>1$ for every $s>0$. The complete words are retained in
`evidence/assets/adaptive_windows.json` and replayed by the research
entry point. All roots lie outside the specified $F$.

**Post-mortem.** A prescribed late horizon can encounter an expanding
transient after an earlier useful stopping opportunity. For example,
$211729\equiv1\pmod3$, so its full one-step row at (5) is
$c\,3\sqrt3/7<1$, despite the failed depth-96 choice. This is why
(2) keeps the option to stop adaptively. The table refutes only the
four displayed un-killed horizon rules, not every logarithmic
horizon and not (3). The displayed sources lie in $F$, so their
paths do not refute a policy that kills upon reaching $F$.

## Finite height certificates pay their complete boundary

For an integer $H\ge199999$, define $J^H_k$ by the same iteration
inside $[1,H]$, keeping the value one at every odd integer above
$H$ at every depth. This is the policy that must stop upon leaving
the finite height interval. For $n\le H$ outside $F$,

\[
 J^H_{k+1}(n)=\min\left(1,c\left[
  \sum_{R_a(n)\le H}(3/2^a)^sJ^H_k(R_a(n))+
  \sum_{R_a(n)>H}(3/2^a)^s\right]\right).              \tag{7}
\]

If $3\nmid n$ and $a_0$ is the first admissible exponent with
$2^{a_0}n>3H+1$, the last sum is exactly

\[
 \frac{(3/2^{a_0})^s}{1-4^{-s}}.                       \tag{8}
\]

If $3\mid n$, the row is zero. Thus a finite-height, finite-depth
certificate retains the entire source and exponent tail.
For (5), each finite computation uses algebraic numbers and can be
enclosed by rational intervals. A strict upper bound below one
certifies the stated finite policy.

Induction gives $J_k(n)\le J^H_k(n)$. At each fixed $k,n$,
$J^H_k(n)\to J_k(n)$ as $H\to\infty$: use the bound by one,
the convergent geometric row, and induction in (7). Hence (3) at
a fixed root is equivalent to existence of some finite $H,k$ with
$J^H_k(n)<1$. This is an exact finite-certificate formulation;
no uniform bound on the required $H$ or $k$ has been established.

### A complete certificate at a long-chain root

At the parameters (5), the complete finite computation in L940 gives

\[
 J^{86093441000}_{106}(86093441)<691/1000.              \tag{12}
\]

It visits all 105743 reachable states below the specified height,
kills $F$, and pays (8) at every boundary. Integer intervals at
scale $2^{80}$ enclose all operations. Thus (12) retains every
source and time contribution of this finite stopping policy.
Its proof does not estimate an infinite Green ratio by partial
sums. It is a certificate at the same root that defeats L938's
different adaptive Green potential.

This passes one of the long-chain tests that motivated the
construction. It supplies neither a uniform height factor nor a
certificate at every positive integer. In particular the fixed
factor $1000$ in (12) cannot work for the entire spine family,
as the next argument proves.

### Every fixed height multiple fails

Fix $C\ge1$. Consider $n=n_t=2\cdot3^t-1$ and its actual
exponent-one spine

\[
 x_j=2^{j+1}3^{t-j}-1\quad(0\le j\le t).
\]

Choose $t$ so that $2^{t+1}-1>199999$ and
$t(3/(32C))^s\ge1$. All these vertices then lie outside $F$.
For any $n\le H\le Cn$ and every $j<t$, let $a_j$ be the first
admissible exponent whose child of $x_j$ exceeds $H$. It is odd
and at least three, and minimality gives
$2^{a_j}x_j\le4(3H+1)$. The unpowered multiplier from $n$ down
the spine to $x_j$ and then out of the height interval is

\[
 h_j=\frac{3^{j+1}}{2^{j+a_j}}
 \ge\frac{3(3/2)^j x_j}{4(3H+1)}
 \ge\frac{3n}{32H}\ge\frac3{32C}.                     \tag{9}
\]

Here $(3/2)^jx_j=n+1-(3/2)^j\ge n/2$.
Any policy of cost less than one must continue at every visited
spine vertex through depth $t$: stopping at depth $j$ contributes
$c^j(3/2)^{sj}\ge1$ by itself. If its depth limit is smaller than
$t$, that forced terminal payment already prevents a certificate.
Otherwise it includes the $t$ distinct side exits just described.
Their total cost is at least

\[
 \sum_{j<t}c^{j+1}h_j^s
 \ge t\left(\frac3{32C}\right)^s\ge1.                 \tag{10}
\]

Stopping immediately has cost one. Therefore
$J^H_k(n_t)=1$ for every $k$, every such $H$, and all sufficiently
large $t$. No fixed multiple $H=Cn$ can supply (3) by this boundary
policy. The exact evidence uses $s=3/2,C=4,t=512$; it checks
every spine vertex and exit, and the squared rational comparison
$512^2(3/128)^3>1$.

**Post-mortem.** This failure is boundary mass accumulated along
an actual long spine, not an omitted tail or an inference from
partial Green ratios. The construction must allow a growing height
factor. On this family a necessary condition is
$H/n>(3/32)t^{1/s}$; a polynomial height such as $H=n^B$, $B>1$,
passes this particular test. That observation is not a proof that
such a height works.

## The larger-height replacement and its exact gap

The replacement attempts (7) with a root-dependent height growing
faster than the bound in (10), and an adaptive time limit. Its
proposed proof was to control boundary exits by the positive path
telescope and a summable source tail. That does not yet work.

For a path of length $j$ ending at source $z$, the priced cost is

\[
 c^j(3^j/2^A)^s
 =c^j(n/z)^s\prod_{i<j}(1+1/(3U^i(z)))^{-s}.           \tag{11}
\]

The source tail pays $(n/z)^s$, but it does not pay $c^j$.
Erasing that factor is exactly the time-charge error detected by
the earlier first-descent tests. Counting at most $H/2$ internal
vertices first assumes that the root is nonperiodic, and even
under that assumption replacing $c^j$ by $c^{H/2}$ defeats the
polynomial source-tail bound. At a periodic root, stopping on the
first repeat retains a return of priced weight greater than one
by (4); it cannot be deleted.

Thus the attempted polynomial-height upper estimate breaks at the
time charge in (11). This is not a counterexample to polynomial
height certificates or to (3). A successful replacement must
construct a finite policy whose *total* priced leaf mass is below
one, uniformly in the sense of one certificate for every required
integer. A bound on all later depths is not required, but every
leaf and every possible return before stopping is required.

Without killing $F$, the residue version of (2) still has the Haar
bound $\int J_k\le(c\gamma_s)^k$, where
$\gamma_s=3^{s-1}/(2^s-1)$. For (5),
$\gamma_s<26/27$ and $c\gamma_s<1$. Hence the stopping construction
terminates almost everywhere in ternary measure. Positive integers
have measure zero there. This does not settle (3), and no
continuity or finite-residue census is used to claim otherwise.

The time charge itself is not needed by the cycle consumer. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/exact_stopping_price|exact
stopping argument]] prices each edge by its size ratio $x/y$, for
which (11) has no factor $c^j$. That supplier holds at every
nonperiodic root with a polynomial height and is equivalent to L526.
The exact values are at most the priced ones, so (3) implies it; the
priced construction asks in addition for control of elapsed time.

The full inverse occupation rate remains open. The surviving
stopping construction is a separate cycle-only attempt, with its
all-integer certificate-existence step explicit. Neither it nor
the failure of its two concrete suppliers supplies L908's
fixed-geometric premise.
