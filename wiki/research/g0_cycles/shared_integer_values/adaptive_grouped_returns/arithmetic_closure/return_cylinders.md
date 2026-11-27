---
name: research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/return_cylinders
desc: "Finite ordinary cylinders and physical lifts do not turn symbolic infinite survivors into one ordinary integer trajectory."
created: 2026-10-29T03:20:48Z
updated: 2026-10-29T03:20:48Z
---

# research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/return_cylinders

These are consequences and exact finite tests of
[[theory/g0_cycles/L8703_ordinary_return_arithmetic/_index|ordinary canonical return arithmetic]].
They retain the open scope of
[[theory/g0_cycles/L8705_minimum_return_survival/_index|the all-depth supplier]].
All results and tests are author-recorded.

## Exact cylinders and their ordinary realizations

Write

$$
P_a(n)=\frac{3^{a+4}(n+1)+2^{a+1}}{2^{a+8}}.
$$

For odd ordinary input and output, $a=v_2(n+1)-1$ is forced.
With $z=(n+1)/2^{a+1}$, the output is
$(3^{a+4}z+1)/128$ and oddness is exactly
$3^{a+4}z+1\equiv128\pmod{256}$. Put
$z_a\equiv127\cdot3^{-(a+4)}\pmod{256}$. Then the input cylinder is

$$
n=2^{a+1}z_a-1+2^{a+9}t,
$$

and $P_a(n)$ varies by $2\cdot3^{a+4}t$. A finite padding word
with composite $(3^k n+C)/2^e$ therefore specifies exactly

$$
n\equiv(2^e-C)3^{-k}\pmod{2^{e+1}}.
$$

The odd terminal congruence implies every intermediate odd canonical
return by backwards induction, or by refining the single-step
cylinders. Intersect it with $n\equiv131\pmod{3^8}$ using CRT.
This gives arbitrarily large positive ordinary starts satisfying
the initial L8705 congruence and $v_3(128n-1)=6$, since
$128\cdot131-1=3^6\cdot23$.

If every specified $a\geq3$, then $v_2(n+1)\geq4$ initially and
every return strictly increases:
$P_a(n)>(2187/2048)n$. Thus every prescribed finite all-high-padding
word meets all L8705 restrictions to that depth. This rules out a
fixed-depth universal rejection. It does not produce one ordinary
integer surviving infinitely many returns.

## The symbolic domain and its boundary

On odd $2$-adic integers the inverse branch

$$
f_a(y)=\frac{2^{a+1}(128y-1)}{3^{a+4}}-1
$$

contracts distance by $2^{-(a+8)}$. Its images are disjoint because
$v_2(f_a(y)+1)=a+1$. Every infinite sequence of finite labels gives
one $2$-adic survivor, and different sequences give different points.
This is an uncountable symbolic family, not an uncountable family of
ordinary integers. There is no compatible real order on this domain;
the congruence modulo $3^8$ belongs to its finite ordinary CRT
approximations, not to the resulting $2$-adic point.

For the alphabet $a\geq3$ the survivor set has no isolated points but
is not closed. In particular the all-three fixed point is
$z=-2203/139$, and $f_a(z)\to-1$ as $a\to\infty$; the return
is undefined at $-1$. The closure adds the countable set consisting
of $-1$ and its finite inverse-branch images, and is perfect. To
see that these are all new boundary points, a convergent sequence
of codes either has a diagonal sequence of stabilized finite labels,
or its first unbounded label sends the remaining tail to $-1$ under
the preceding finite composition.

The same argument works for any nonnegative lower label $a_{\min}$,
using its constant-label fixed point. Both the survivor set and its
closure have Hausdorff dimension equal to the root $s>0$ of

$$
\sum_{a\geq a_{\min}}2^{-(a+8)s}=1,
\qquad 2^{-(a_{\min}+8)s}=1-2^{-s}.
$$

For $t>s$, the level-$r$ cylinder cover has $t$-power diameter sum
$2^{-t}(\sum_a2^{-(a+8)t})^r\to0$. For the lower bound,
restrict to the finite alphabet $a_{\min},\ldots,A$. Assign a
branch its contraction ratio to the power $s_A$, where those finitely
many weights sum to one. Disjoint $2$-adic images and the positive
minimum contraction ratio give the usual ball-mass bound
$\mu(B)\leq C_A\operatorname{diam}(B)^{s_A}$. Hence its
dimension is at least $s_A$, and $s_A\uparrow s$. Countably many
added boundary points do not change dimension. This reasoning does
not require compactness of the infinite-alphabet survivor set.

## Literal physical lift and implication directions

Let $A_a=1^a(3,1,2,1)$ and $B_a=1^a(1,2,1,5)$ be actual odd
exponent words. Direct composition with forcing one gives

$$
T_{A_a}(n)=2P_a(n)+1,\qquad T_{B_a}(2n+1)=P_a(n).
$$

Their four-step suffix constants are 211 and 85, with exponent sums
seven and nine. The canonical input cylinder implies the exact odd
division at every physical row; alternatively the composite equation
with odd endpoints gives it by induction. For a canonical trajectory
$n_{i+1}=P_{a_i}(n_i)$, choose physical anchors $n_i$ at even $i$
and $2n_i+1$ at odd $i$, and concatenate the corresponding $A$ and
$B$ words. This is one ordinary Collatz orbit, not a separate abstract
dynamics.

Every odd value inside an $A$ block is at least $3n_i/8$, and each
inside a $B$ block is at least $\min(2n_i+1,n_{i+1})$. These
bounds follow directly along the one-run and four-step suffixes.
Intervening shortcut halving values are at least the terminal odd
value. If all $a_i\geq3$, then
$n_i>(2187/2048)^i n_0$ and the entire physical orbit tends to
infinity. Therefore L529 implies exclusion of this ordinary
all-high-padding infinite subfamily. L8705 also excludes it; no
converse is proved.

More generally a trajectory satisfying all L8705 minimum restrictions
lifts to an ordinary orbit whose odd values stay above $3\cdot131/8$.
The full positive-integer Collatz conjecture therefore implies L8705.
L526 alone is not known to imply it: L8705 excludes nonperiodic
trajectories as well as cycles. No strict logical independence is
claimed. The recognized published problem is the positive-integer
$3x+1$ conjecture, stated in the introduction, pp.33–35, of Lagarias,
*The set of rational cycles for the $3x+1$ problem*, Acta Arithmetica
56 (1990), DOI 10.4064/aa-56-1-33-53. No implication to a distinct
Cantor-intersection or power-expansion open problem is known here.

## Least survivors and two-sided finite minima

Let $S_r$ be the positive ordinary starts satisfying the L8705 initial
conditions and every minimum inequality through $r$ returns, and let
$n_r^*=\min S_r$. The finite cylinders above make these nested sets
nonempty. If an infinite qualifying trajectory exists, its start
bounds all $n_r^*$. Conversely, bounded nondecreasing integer minima
are eventually constant, and that same integer belongs to every
$S_r$. Thus L8705 is equivalent to $n_r^*\to\infty$.
Nonemptiness at every finite depth does not refute such a growth
proof; the elementary sets $\{n:n\geq r\}$ already show why.
No structural obstruction to least-representative methods follows.

For the past, the forced padding and predecessor are

$$
b=v_3(128n-1)-5,\qquad
Q_b(n)=\frac{2^{b+8}n-(3^{b+4}+2^{b+1})}{3^{b+4}}.
$$

Given a backward word in predecessor order, compose it in reverse:
$(3^k X+C)/2^e$. Requiring the far predecessor to be
$131\pmod{243}$ gives precisely
$n\equiv(131\cdot3^k+C)2^{-e}\pmod{3^{k+5}}$.
CRT with a forward binary cylinder constrains the same central
ordinary integer. This proves arbitrary prescribed finite two-sided
realizability, without asserting an infinite two-sided ordinary orbit.

The finite minimum problem requires all anchors through depth $r$ in
each direction to be positive odd, at least the central start, and
$131\pmod{243}$, including the two outermost anchors. The central
start also has the L8705 initial restrictions. The exact minima are

| depth each way | least central integer | forward paddings | backward paddings |
| --- | ---: | --- | --- |
| 1 | 60249551 | $(3)$ | $(0)$ |
| 2 | 352913453951 | $(6,1)$ | $(0,0)$ |
| 3 | 1581039426497855 | $(5,4,0)$ | $(0,0,0)$ |
| 4 | 4595536053813903359 | $(17,6,0,0)$ | $(0,5,2,0)$ |

The [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/matched_paths/evidence/_index|exact replay]]
carries both endpoints as affine functions of the same initial
progression and intersects each next exact cylinder. The greatest
endpoint below the supplied attained bound gives a finite padding
bound, so there is no imposed label cutoff. Every earlier minimum
inequality is retained as a parameter interval. A priority queue
visits the least possible central integer first and exhausts all
smaller candidates. Direct enumeration separately checks depth one.
The full mathematical reduction to a bounded search is the same
progression argument as for
[[theory/g0_cycles/L8704_finite_return_minima/_index|the forward finite minima]].

The unrestricted depths five and six remain open here. The qualifying
prescribed-word starts
$50764710749572179718886684111$ and
$7299494521210975525131529314399695$ are upper bounds only;
they are reproduced by the finite CRT tests. No infinite-tree
exhaustion or growth rate is inferred. Full closure remains a
separate possible input in the
[[theory/g0_cycles/L8709_matched_height_cover_supplier/_index|matched height-cover route]].
