---
name: theory/models_computation/tao_power_rate/L14333_one_inverse_history_at_the_entropy_boundary
desc: |
  At almost every ternary address one infinite rational inverse
  path approaches the critical duration with an explicit
  sublinear error. A separate estimate counts histories at
  every exact duration down to a moving lower cutoff. The
  address can also come from a fixed odd root.
tags: []
sources: []
id: L14333
statement: |
  Use binary log and natural ln. Set theta=log 3,
  g(u)=u log u-(u-1)log(u-1), g(s)=theta with s>1,
  c_0=ln(s/theta), z=ln ln n and
  D(n)=n exp(-c_0 z/(ln z-1/2)) for large n.
  For positive integer gaps a_i put h_i=sum_(j<=i) a_j,
  B_i=sum_(j<=i) 3^(j-1) 2^(-h_j), starting at j=1.
  Let t have Haar probability on Z_3 or the following law
  for any fixed odd positive integer y. Let f be the
  left-continuous density of the real B_infinity for independent
  gaps of masses 2^(-a). Starting at V_0=y choose a>=1 with
  V_i=(2^a V_(i-1)-1)/3>0 with probability
  f(V_i)/(3 f(V_(i-1))). Set t=B_infinity-y in Z_3 for these gaps.
  Almost surely for every odd positive integer x with x+t a
  ternary unit there exists one infinite gap sequence with
  B_infinity=x+t in Z_3, B_infinity<1/2 in R and
  h_n=sn+O(D(n)). The b_i=2^(h_i)(x-B_i) are positive odd
  integers, S(b_i/3^i)=b_(i-1)/3^(i-1), b_0=x, for
  S(v)=(3v+1)/2^(v_2(3v+1)) on positive odd rationals of odd
  denominator. Use T(2k)=k, T(2k+1)=3k+2 on positive integers.
  For every n the reversed first n gaps give an arrival
  T^(h_n)u=v at every positive odd integer v=x+t mod 3^n with
  T^j u>2^((h_n-j)/128)v for 0<=j<h_n from the odd integer
  u=2^(h_n)(v-B_n)/3^n. This u is prime to three if v=x+t mod
  3^(n+1). Fix s<tau_0<2. For some C=C(tau_0)>0, almost surely
  for every such x, uniformly at integer sn+C D(n)<=h<=tau_0 n,
  the binary log of the number of positive odd b satisfying
  S^n(b/3^n)=x, G_n(b/3^n)=h and -2^(-h)b=t mod 3^n is
  n(g(h/n)-theta)+O(D(n)), also restricting to 2^(-h)b>x-1/2.
  Here G_n is the total halving count of the first n returns.
  [map: odd return S of shortcut T]
status: proved
tier: 0
depends_on: [L13786, L14135, L14147]
created: 2026-12-23T00:45:08Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14333_one_inverse_history_at_the_entropy_boundary

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14333_one_inverse_history_at_the_entropy_boundary/_proof|_proof]]: Bound ternary entropy at the critical geometric bias. Encode
runs of count differences to control successive extensions of
a binary word. Join to a fair final segment and reuse the
same trits in shorter blocks on exceptional classes.

***

**At almost every address a single inverse history attains the
critical mean duration in the limit, with an explicit error at
every sufficiently large depth.**

## Statement

Use binary $\log$ and natural $\ln$. Define
$$
 \theta=\log 3,\qquad g(u)=u\log u-(u-1)\log(u-1),\qquad
 g(s)=\theta,\quad s>1.
$$
For large $n$ put
$$
 c_0=\ln(s/\theta),\qquad z=\ln\ln n,\qquad
 d(n)=\exp\left(-\frac{c_0 z}{\ln z-1/2}\right),\qquad D(n)=nd(n).
$$
For positive integer gaps $a_1,a_2,\ldots$ put
$$
 h_i=\sum_{j=1}^i a_j,\qquad
 B_i=\sum_{j=1}^i 3^{j-1}2^{-h_j}.
$$
The ternary limit $B_\infty$ always exists. Use $T(2v)=v$,
$T(2v+1)=3v+2$ on the positive integers. For positive rationals
with odd numerator and denominator define
$$
 a(v)=v_2(3v+1),\qquad S(v)=(3v+1)2^{-a(v)},\qquad
 G_n(v)=\sum_{i=0}^{n-1} a(S^iv).
$$

Draw $t$ under either Haar probability on $\mathbb Z_3$ or the
following law $\nu_y$ for a fixed positive odd integer $y$.
Let $f$ be the left-continuous density of the real $B_\infty$
for independent gaps of masses $2^{-a}$. Start a chain at
$V_0=y$. From $V_{i-1}$ choose gap $a\ge1$ giving
$V_i=(2^a V_{i-1}-1)/3>0$ with probability
$f(V_i)/(3f(V_{i-1}))$. Use the gaps of **this chain** to
form $t=B_\infty-y$ in $\mathbb Z_3$.

Almost surely the following holds for every positive odd integer
$x$ with $x+t\in\mathbb Z_3^\times$.

**One infinite history.** There is a sequence of gaps such that
$$
 B_\infty=x+t\text{ in }\mathbb Z_3,\qquad
 B_\infty<1/2\text{ in }\mathbb R,\qquad
 h_n=sn+O(D(n)).                                                \tag{1}
$$
With $b_0=x$, the $b_i=2^{h_i}(x-B_i)$ are positive odd integers
and $S(b_i/3^i)=b_{i-1}/3^{i-1}$ with gap $a_i$. In particular
$-2^{-h_i}b_i\equiv t\bmod3^i$ and $\log b_i=si+\log x+O(D(i))$.

For each $n$, at every odd positive integer lift
$v\equiv x+t\bmod3^n$ the first $n$ gaps read in reverse give
an integer arrival from $u=2^{h_n}(v-B_n)/3^n$. This $u$ is
odd, $T^{h_n}u=v$ and
$$
           T^j u>2^{(h_n-j)/128}v\qquad(0\le j<h_n).
$$
If $v\equiv x+t\bmod3^{n+1}$, then $3\nmid u$.

**Exact durations.** Fix $s<\tau_0<2$. Count positive odd
integers $b$ by
$$
 A_x(t,n,h)=\#\{b:S^n(b/3^n)=x,\ G_n(b/3^n)=h,\
                       -2^{-h}b\equiv t\bmod3^n\}.
$$
For a sufficiently large constant $C$ depending only on $\tau_0$,
uniformly at integers $sn+CD(n)\le h\le\tau_0 n$,
$$
               \log A_x(t,n,h)=n(g(h/n)-\theta)+O(D(n)).       \tag{2}
$$
The same estimate holds with $2^{-h}b>x-1/2$ imposed, equivalently
$B_n<1/2$ for the inverse word. In particular if $h=sn+u$,
$D(n)=o(u)$ and $0<u=o(n)$, the log count is
$g'(s)u+o(u)$.

## What it says

One sample of the address serves all depths. The error is
$o(n\exp(-c_0 z/\ln z))$, so even the exponent $c_0$ is allowed
in the latter scale. The counts allow the choice of duration to
depend on the address. For $\nu_y$ one can choose a compatible
$x\ne y$ among $1,5,21$. These have distinct low trits, and
$Sx=1$ in each case.

## What it does not give

The words counted in (2) need not extend one another. In (1)
the integer lift may change with depth. There is no guarantee
for every address or for one prescribed integer lift at all
depths. The allowed error in the log numerator exceeds logarithmic
order, so the construction gives no polynomial factor bound
above $2^{sn}$.

## What was on file and what is new

L13848 gives the worst-target exponential rate at fixed slopes
above $s$. L14148 and the prescribed profiles theorem in
`paper/parts/p04_backward_tree/prescribed_histories.tex`
keep the overall odd fraction in a compact subinterval below
$1/s$. L14177 gives exponential rates for weighted levels and
L14178 excludes a bounded-depth certificate at equality for
all units. Here the restriction is to typical addresses. The
rate extends to a moving range and one history satisfies (1).
The proof estimates digit entropy directly at the critical
bias. The summable error criterion in L14048 is unnecessary.

## Standing

Proved, tier 0, recorded by Plasma AI. The statement and argument
come from working notes on inverse durations and a refinement
using runs of unequal counts. Two Astra readers independent of
the source writer and the card's author checked the two estimates,
including the refinement. The [proof](_proof.md) derives the
entropy, coupling, counting and address estimates from the three
tier 0 results below. It takes their statements as inputs without
rederiving them. These readings confer no verification tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]
normalizes the chain and bounds its finite cell probabilities.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
joins an integer translate to the comparison path with equal
odd counts. The central window of
[[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index|L14147]]
gives a lower bound for each unit output class.

## How to verify

Check the count of runs in the coupling and the coefficient of
the logarithmic loss when the pieces are decoded backwards.
In joining the two paths, distinguish the fresh bits given the
past from the uniform trits before conditioning. In the fallback
argument check the mean on the original digits before restricting
to a failed class. The proof requires no finite search.

## Roadmap

The endpoint error in (1) and (2) is proved. Its optimal order
and the behavior in a logarithmic window are open here.
