---
name: theory/g2_divergence/L14396_odd_excess_on_slowly_growing_paths
desc: |
  A smaller start can reach x itself, yet every smaller visitor
  needs more than D extra odd departures throughout N odd
  returns. The log multiplier can grow by 1/65536 bit per
  return up to a bounded error. A finite test gives the joint
  minimum of odd count and duration over lifts to the terminal
  site. The starts vary.
tags: []
sources: []
id: L14396
statement: |
  Use T(2z)=z, T(2z+1)=3z+2 on positive integers, J_t the number
  of odd departures before t, U the next odd return, theta=log_2 3.
  Prescribe integer cumulative shortcut times 0=A_0<...<A_N of
  N>=1 odd returns, M_i=3^i/2^A_i. Require max M/min M < R=3^12/2^18
  on every inclusive index interval of length at most 434 gaps and
  sum_(s<=j<N) M_s/M_j<=1200000 for each 0<=s<N. If x>0 odd realizes
  this word and U^N y=U^N x for y positive odd, then at every i<=N
  the last N-i returns take at least A_N-A_i shortcuts from U^i y,
  and U^i y>=U^i x. The strict spread threshold is sharp here.
  Also require M_i>=1, A_i=floor(i theta) through min(N,200) and
  sum_(j<N) 1/M_j<=600000. Fix integer D>=1, k least with
  (3/2)^k>(4/3)^D. For every odd realization x>1 with 3^D dividing
  x-1, U^i x>x for 1<=i<=N. At every 0<=t<=A_N, any positive
  y<x and s>=0 with T^s y=T^t x satisfy J_s(y)-J_t(x)>D.
  Infinitely many realizations with v3(x-1)=D also have a smaller
  visitor to x using D+k odd departures, so the least excess is
  at most D+k at every such t. Allowed words include A_i=floor(i theta)
  for N<=590000 with all U^i x<2x for large lifts, and at arbitrary
  N the 2^((1/128+o(1))N) words A_i=floor(i theta-(i-200)_+/65536
  -nu_i) with nu_i=0 through 200 and 0 or 1/128 independently
  thereafter. For N=D large, each word admits such a lift with
  D>0.22 log_2 x.
  For any allowed word, also the empty word, set A=A_N. Take any
  realization x=1+3^D u, u>0 even prime to three. Keep integer pairs
  0<=h<=2D, 0<b<200001*2^h/3^D, b not 2 mod 3 for which v=2^h u+b
  has T^(A+h)v=T^A x and J_(A+h)(v)=N+D. This nonempty list is
  independent of the realization. Let H be the least h on the list
  and G the least integer with (3/2)^G>2^H/3^D. Over these realizations and smaller
  visitors at t=A, the joint minima of J_s(y)-N and s-A are D+G
  and H+G. A given realization admits equality in either iff for
  some retained (H,b), 3^G divides 2^H u+b+1 and
  2^G(2^H u+b+1)/3^G-1<x, giving both at once.
  For empty-word G_0(D) one may replace k by G_0(D) in the visits
  to x. Assuming the finite-place rational Subspace Theorem,
  limsup G_0(D)/D <= (1-theta/2)/(theta-1)<0.3548 and the size
  bound with this visitor improves to D>0.267 log_2 x for N=D
  sufficiently large. [map: positive shortcut T and odd return U]
status: proved
tier: 0
depends_on: [L6000, L13778, L13794, L13807]
created: 2026-12-23T02:48:23Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/L14396_odd_excess_on_slowly_growing_paths

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14396_odd_excess_on_slowly_growing_paths/_proof|_proof]]: Align the final odd returns. A local bound on the spread of
the multipliers leaves a finite tree at the last negative
difference in remaining durations. Project extra odd steps
to small positive sources and lift visits to one.

[[theory/g2_divergence/L14396_odd_excess_on_slowly_growing_paths/evidence/_index|evidence/]]: Exhaust the possible last negative differences and the
projected positive odd sources. Check the meeting at
equality in the spread bound after 23 odd returns.

***

**A smaller integer can reach the starting site itself while
every smaller visitor needs more than $D$ extra odd steps all
along a prescribed path of $N$ odd returns.**

## Statement

On positive integers use $T(2z)=z$, $T(2z+1)=3z+2$. Let
$J_t(x)$ count odd departures before shortcut date $t$ and
let $U$ send an odd integer to the next odd site at a strictly
positive date. Write $\theta=\log_2 3$. A word of $N\ge1$
positive integer gaps has cumulative sums
$0=A_0<\cdots<A_N$ and multipliers $M_i=3^i/2^{A_i}$.
An odd $x$ realizes the word if its successive odd sites occur
at these dates, so $U^i x=T^{A_i}x$.

**(1) Local comparison.** Suppose that
$$
 \frac{\max_{s\le i\le t} M_i}{\min_{s\le i\le t} M_i}
      <R=\frac{3^{12}}{2^{18}}\quad(0\le s\le t\le N,\ t-s\le434)
$$
and
$$
 \sum_{j=s}^{N-1}M_s/M_j\le1200000\quad(0\le s<N).
$$
For any positive odd $x$ realizing the word and positive odd
$y$ with $U^N y=U^N x$, let $B_i$ be the corresponding dates
from $y$. For every $0\le i\le N$,
$$
                 B_N-B_i\ge A_N-A_i,\qquad U^i y\ge U^i x .
$$
Allowing spread equal to $R$ fails at $N=23$.

**(2) Extra odd departures.** In addition require
$$
 M_i\ge1\quad(0\le i\le N),\qquad
 A_i=\lfloor i\theta\rfloor\quad(0\le i\le\min(200,N)),\qquad
 \sum_{j<N}1/M_j\le600000 .
$$
Fix $D\ge1$ integral and let $k$ be least with
$(3/2)^k>(4/3)^D$. Every odd realization $x>1$ with
$3^D\mid x-1$ has $U^i x>x$ for $1\le i\le N$. For every
shortcut date $0\le t\le A_N$,
$$
  0<y<x,\quad T^s y=T^t x,\quad s\ge0
              \quad\Longrightarrow\quad J_s(y)-J_t(x)>D .
$$
There is no restriction on $s$ or on the parity of $y$.
Infinitely many realizations with $v_3(x-1)=D$ have a smaller
visitor to $x$ itself using $D+k$ odd departures. At each
tested date the minimum excess is then in $[D+1,D+k]$.

The following two families satisfy all the word conditions.

- For $N\le590000$ take $A_i=\lfloor i\theta\rfloor$.
  All odd sites through $N$ are below $2x$ for large enough lifts.
- For every finite $N$ take
  $A_i=\lfloor i\theta-(i-200)_+/65536-\nu_i\rfloor$,
  where $r_+=\max(0,r)$, $\nu_i=0$ through 200 and each
  later $\nu_i$ is independently zero or $1/128$. There are
  $2^{(1/128+o(1))N}$ distinct words as $N\to\infty$.

For $N=D$ sufficiently large each allowed word has such a
realization with a visitor to $x$ and $D>0.22\log_2 x$.

**(3) Minimum costs over realizations.** Fix a word as in (2),
allowing also the empty word. Put $A=A_N$. Use any realization
$x=1+3^D u$ with $u>0$ even and prime to three. Keep the
integer pairs $(h,b)$ with
$$
 \begin{gathered}
 0\le h\le 2D,\qquad 0<b<200001\cdot2^h/3^D,\qquad
 b\not\equiv2\bmod3,\\
 v=2^h u+b,\qquad T^{A+h}v=T^A x,\qquad J_{A+h}(v)=N+D .
 \end{gathered}
$$
The list is nonempty and independent of the realization. Let
$H$ be the least $h$ on the list and $G$ the least integer with
$(3/2)^G>2^H/3^D$. Among all these realizations and all
visitors $0<y<x$ with $T^s y=T^A x$, the two minima are
$$
              \min(J_s(y)-N)=D+G,\qquad \min(s-A)=H+G .
$$
A given realization admits equality in either bound precisely
when some retained $(H,b)$ satisfies
$$
         3^G\mid 2^H u+b+1,\qquad 2^G(2^H u+b+1)/3^G-1<x .
$$
Then the expression on the left of the inequality gives a
single visitor attaining both.

**(4) A shorter visit to $x$.** Write $G_0(D)$ for $G$ in
(3) with the empty word. One may replace $k$ by $G_0(D)$ in
the construction in (2). Assuming the finite-place rational
Subspace Theorem,
$$
        \limsup_{D\to\infty}\frac{G_0(D)}D
                 \le\frac{1-\theta/2}{\theta-1}<0.3548 .
$$
With this visitor and $N=D$ sufficiently large one may choose
$D>0.267\log_2 x$ under the same input.

## What it says

Unrestricted contact occurs at date zero on the examples.
A search allowing $D$ extra odd departures would miss every
smaller visitor through $A_N$, even if it allowed arbitrarily
many halvings. The second family has
$\log_2 M_i=i/65536+O(1)$ after $i$ odd returns.
The local comparison permits this slow growth without a
global bound on the ratio of the multipliers.

## What it does not give

The equality example for (1) violates $M_1\ge1$. The minima
in (3) concern the terminal site and range over starts.
The result does not guarantee attainment at a prescribed
start or earlier date. The examples vary with $N,D$ and already have smaller
predecessors. They give no least counterexample, infinite
escape or extra cycle.

## What was on file and what is new

[[theory/g1_tower/L3914_unbounded_inverse_return_budget/_index|L3914]]
protects the initial endpoint.
[[theory/g2_divergence/L11812_unit_source_unbounded_excess/_index|L11812]]
protects four dates before descent, even allowing a fixed
further excess for sufficiently large ternary valuation.
L3909 uses $v_3(x)$ on denser blocks. L4714 and
[[theory/models_computation/pair_trace/L6038_dense_word_geodesics/_index|L6038]]
compare inverse paths for words with at least two odds
between zeros. L6039 treats a separate ternary coordinate.

L14186 counts delays to first contact with arbitrary visitor
time. The [[theory/g2_divergence/L14217_prescribed_parity_before_unrestricted_contact/_proof|cuts (7) and (8) in L14217]]
already control extra odds after a long initial rise.
Here the path can stay close to critical growth from the first
step, with the stated sharp local spread threshold. The
visitor to the initial site and the exact terminal minima
separate the existence of contact from its two costs.

**The search behind "new".** A corpus search on 2026-12-23
covered the ledger, theory, research and library cards for
“odd excess”, “extra odd departures”, “near-critical prefix”,
“434 gaps”, “590000” and “124445904889”. The comparison is
internal. No literature search or priority assessment was made.

## Standing

Proved, tier 0. The construction and the minimum test come
from working arguments on smaller visitors. Separate readers
(Astra) checked the construction and replayed the finite
exclusions independently of this writeup. No independence
from the writers of the notes is assumed. The [proof](_proof.md)
derives the reductions, gives the minimum test directly on
one realization and derives the sharper size bound from the
stated inputs. The integer checks use a separate implementation.
No formal proof or independent verification record is filed.

**Dependency roles.** Only the asymptotic improvement in (4)
uses other claims. [[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_index|L13807 (2)]]
gives the joint first-hit estimate for target one.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a,b)]]
gives positive basin density and
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]]
bounds the product on each first-hit path.
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794 (1)]]
transfers the joint endpoint and count event to a class
modulo a power of three. Its
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem input]]
is imported at the library's page-image statement check.
All four claims are used at tier 0.

## How to verify

Check the signs after the last negative duration difference
and the two shift arguments in the proof. In the minimum test
the site just after the cut may be even. From the repository
root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14396_odd_excess_on_slowly_growing_paths/evidence/main.py
~~~

The [[theory/g2_divergence/L14396_odd_excess_on_slowly_growing_paths/evidence/_index|two searches and the boundary example]]
check the finite parts of (1) and (2). The reduction to these
checks and the conclusions for unbounded lengths are on paper.

## Roadmap

The finite obstruction is complete. A method forcing smaller
visitors on one fixed orbit would have to handle costs beyond
the allowances excluded here or use further properties of
that orbit.
