---
name: theory/models_computation/tao_power_rate/L14173_translation_of_first_visit_profiles
desc: |
  Translates of the first-visit profile at one give the rows
  of its inverse tree. Translation by four adds one independent
  direction for each site on an extra cycle. Intersecting the
  span with its translates tests escape. The conjecture remains open.
tags: []
sources: []
id: L14173
statement: |
  On positive integers let T(2n)=n, T(2n+1)=3n+2. Let U_3
  consist of all positive integers prime to three. For y in U_3
  put t_y(x)=min{t>=0:T^t x=y}, with infinity on a miss.
  For finite t=t_y(x) let j count odd T^i x for 0<=i<t and
  D_x^(y)=x 3^j/(2^t y). Let mu_y be the weak limit as real X
  tends to infinity of the sum of unit atoms at D_x^(y) over
  all visitors to y through X, divided by X. Put theta=log_2 3,
  [z]_theta=z-theta floor(z/theta) and
  G_y(z)=(ln 3)/2 times the integral of
  2^([z+log_2 y+log_2 u]_theta) against mu_y(du).
  Let V consist of all finite real linear combinations of these
  functions of real z, and (Rf)(z)=f(z+1). An extra cycle is a T-cycle
  other than {1,2}. The G_y for y in U_3 are linearly independent.
  (1) For every integer k>=0, R^k G_1 is the sum of G_u over
  u in U_3 with t_1(u)=k. Every positive integer reaches one
  iff every G_u occurs in one of these unique expansions.
  (2) For each integer k>=1, R^k V is contained in V iff every
  extra cycle has length at most k. The classes of R^4 G_y for
  y on extra cycles form a basis of (V+R^4 V)/V. All other
  R^4 G_y belong to V.
  (3) For each u in U_3 the orbit of u is unbounded iff for
  every integer k>=0 some g in the intersection of V and R^k V
  has nonzero coefficient at G_u in its expansion in V.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14158, L14172]
created: 2026-12-22T06:26:30Z
updated: 2026-12-22T07:43:19Z
---

# theory/models_computation/tao_power_rate/L14173_translation_of_first_visit_profiles

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14173_translation_of_first_visit_profiles/_proof|_proof]]: Convert finite profile identities to identities at individual
dates. Test them after initial halvings and at different entries
to a cycle. Four successive cycle sites must include a possible entry.

***

**Translating the first-visit profiles by four steps adds one
independent direction for each site on an extra cycle.**

## Statement

Use $T(2n)=n$, $T(2n+1)=3n+2$ on the positive integers.
Take $U_3=\{y\ge1:3\nmid y\}$, including even sites. Set
$$
 t_y(x)=\min\{t\ge0:T^tx=y\},\qquad \min\varnothing=\infty .
$$
For $t=t_y(x)<\infty$ let $j$ count odd $T^ix$ for $0\le i<t$
and put $D_x^{(y)}=x3^j/(2^t y)$. For each $y\in U_3$ use the
weak limit over all positive starts, as real $X\to\infty$,
$$
 \frac1X\sum_{\substack{1\le x\le X\\t_y(x)<\infty}}
       \delta_{D_x^{(y)}}\ \Longrightarrow\ \mu_y,\qquad
 d(y)=\mu_y(\mathbb R).
$$
Write $\theta=\log_2 3$ and $[z]_\theta=z-\theta\lfloor z/\theta\rfloor$.
With the shortcut profile $\Omega_y$ of L14158, define
$$
 G_y(z)=d(y)\Omega_y(z+\log_2 y)
       =\frac{\ln3}{2}\int 2^{[z+\log_2 y+\log_2 u]_\theta}\,d\mu_y(u).
$$
On continuous real $\theta$-periodic functions put $(Rf)(z)=f(z+1)$.
Let $\mathcal V$ be the real span of the $G_y$, using only finite sums.
An extra cycle is a cycle of $T$ other than $\{1,2\}$.

The family $(G_y)_{y\in U_3}$ is linearly independent.

**(1)** For each integer $k\ge0$,
$$
 R^kG_1=\sum_{\substack{u\in U_3\\t_1(u)=k}}G_u .
$$
The Collatz conjecture holds if and only if every $G_u$ occurs
in one of these unique expansions.

**(2)** For each integer $k\ge1$,
$$
 R^k\mathcal V\subseteq\mathcal V
   \quad\Longleftrightarrow\quad
 \text{every extra cycle has length at most }k .
$$
The classes of $R^4G_y$ for $y$ on extra cycles form a basis of
$(\mathcal V+R^4\mathcal V)/\mathcal V$. All other $R^4G_y$
belong to $\mathcal V$.

**(3)** A start $u\in U_3$ escapes, meaning its orbit is unbounded,
if and only if for every integer $k\ge0$ there is a function in
$\mathcal V\cap R^k\mathcal V$ with nonzero coefficient at $G_u$
in its expansion in $\mathcal V$.

## What it says

For $k=0,1,2,3,4$ the translates of $G_1$ are
$G_1,G_2,G_4,G_8,G_5+G_{16}$.
Each site occurs at most once in the expansions at one. In the
escape test the function may change with $k$. If there are no extra
cycles, the quotient in (2) is zero and its basis is empty.

## What it does not give

The criteria leave open whether any extra cycle or escaping orbit
exists. They give no finite bound for testing coverage in (1).
No closure of the span is taken.

## What was on file and what is new

L14158 gives the periodic factor at each fixed target. L14172
distinguishes pointwise cancellation from large counts near the
center. Here the common phase $z=H-\log_2 X$ lets us read first
visits, cycle entries and escape from translations of the functions.

## Standing

Proved, tier 0. This is `theorem_profile_shifts` in
`paper/parts/front_matter/introduction.tex`.
The corresponding proposition is `Collatz.Paper.Translation.ProfileShifts`.
The definition carries no formal proof. The [proof](_proof.md)
derives all three parts from identities at individual dates, using
the argument of `conditional_shift` in
`paper/parts/p04_backward_tree/conditional_starts.tex`.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
supplies the correction measure, the continuous periodic profile
and the uniform error at a single shortcut date.
[[theory/models_computation/tao_power_rate/L14172_rigidity_of_first_visit_counts/_index|L14172]]
with constant marks and clock $(1,1)$ turns a profile identity
into cancellation at every date for all sufficiently large starts
in $U_3$. The converse counts the exceptional starts directly.

## How to verify

Check both signs in the phase and the single cutoff for all dates.
At a cycle site compare first visits from two different entries.
Check the spacing of entries modulo nine and the length bound
before using four steps. In the escape test check why a repeat
forces the coefficient at $G_u$ to vanish for every function
in the intersection at that shift.

## Roadmap

Independence, the expansions and the two tests for cycles and escape
are proved.
