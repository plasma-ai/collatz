---
name: theory/models_computation/tao_power_rate/L14190_signed_ternary_differences_on_short_arrivals
desc: |
  At each growing ternary precision in a uniform range, a signed
  reciprocal sum on short arrivals recovers half ln(4/3) times
  the tilted head mass of one stopped label or invariant set.
  The error is relative to the group mass. The estimate gives
  no sign rule for the contribution from a prescribed head.
tags: []
sources: []
id: L14190
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on the positive integers. For odd
  x let Sx be the odd part of 3x+1. Let P(x) be the site at the
  first minimum of 2^(j/128) T^j x over j>=0 and pi its limiting
  law for uniform inputs through X as X tends to infinity.
  For integer B>=3 stop at the first visit to {1,2},
  exit above B or entry into a cycle contained in [3,B], including
  time zero. Label by absorption, the exit site or the cycle
  minimum respectively. Take G to be all starts with one chosen
  exit or cycle label, or, without a cutoff, any nonempty set
  satisfying x in G iff Tx in G. Write m=min G, a=pi(G),
  L=log_2 m and b=log_2(3/2). For independent positive integer
  gaps with Pr(g_j=g)=2^(-g) put H_j=sum_(k=1)^j g_k and
  Pi_i(y)=3^i Pr(sum_(j=1)^i 3^(j-1) 2^(-H_j) = y mod 3^i),
  using modular inverses, Pi_0=1 and Nabla_i=Pi_i-Pi_(i-1).
  There are absolute C,D>1 and epsilon>0 such that for R=m^D
  and B>=R^200 in the stopped case, for each fixed 0<e<1 and
  each fixed function w(m) tending to infinity, as m tends to
  infinity uniformly over the groups, cutoffs and integer i
  with L^e<=i<=L/b-w(m), the sum of Nabla_i(x)/x over odd
  x<=R in G with x/P(x)<=2^(Ci) and abs(Nabla_i(x))>i^(-3)
  is a times (ln(4/3)/2+o(1)). The union over integers 1<=i<=L/b
  of all odd x<=R with x/P(x)<=2^(Ci) has O(R^(1-epsilon))
  elements. [map: positive shortcut T and odd return S]
status: proved
tier: 0
depends_on: [L13756, L13778, L13814, L14157]
created: 2026-12-22T22:22:42Z
updated: 2026-12-22T22:27:45Z
---

# theory/models_computation/tao_power_rate/L14190_signed_ternary_differences_on_short_arrivals

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14190_signed_ternary_differences_on_short_arrivals/_proof|_proof]]: Count arrivals at marked heads in each crossing interval.
Pull back one odd return to retain a nonnegative ternary
weight of mean one. Use full periods on long arrivals and
a reciprocal bound on the remaining small differences.

***

**A short list of odd starts recovers the tilted head mass of
one group from a signed sum at each allowed ternary precision,
even when that mass tends to zero.**

## Statement

On the positive integers use the shortcut map $T(2u)=u$,
$T(2u+1)=3u+2$. For odd $x$ put $g(x)=v_2(3x+1)$ and
$Sx=(3x+1)/2^{g(x)}$. Let $P(x)$ be the site at the first
minimum of $2^{j/128}T^j x$ over $j\ge0$. Call $v$ a head
if $P(v)=v$. Write $\pi$ for the limiting law of $P(x)$ for
uniform starts through $X$ as $X\to\infty$.

For an integer $B\ge3$ stop at the first visit to $\{1,2\}$,
exit above $B$ or entry into a cycle contained in $[3,B]$.
Give these outcomes one absorption label, the exit site or the
cycle minimum, respectively. Time zero counts, so each start
above $B$ is its own exit. Let $G$ consist of all starts with
one chosen exit or cycle label. Alternatively, without a cutoff,
take any nonempty $G$ with $x\in G$ exactly when $Tx\in G$.
Put
$$
 m=\min G,\qquad a=\pi(G),\qquad L=\log_2 m,\qquad
 b=\log_2(3/2),\qquad c=\tfrac12\ln(4/3).
$$

Take independent positive integer gaps with $\Pr(g_j=g)=2^{-g}$
and put $H_j=\sum_{k=1}^j g_k$. For $i\ge1$ write
$$
 \Pi_i(y)=3^i\Pr\left(\sum_{j=1}^i3^{j-1}2^{-H_j}
                         \equiv y\pmod{3^i}\right),\qquad
 \nabla_i=\Pi_i-\Pi_{i-1},\qquad \Pi_0=1 .
$$
Use modular inverses for the powers of two.

There are absolute $C,D>1$ and $\epsilon>0$ with the following
properties. Set $R=m^D$ and require $B\ge R^{200}$ in the
stopped case. For each fixed $0<e<1$ and each fixed function
$w(m)\to\infty$, uniformly over the groups, cutoffs and integer
precisions $L^e\le i\le L/b-w(m)$ as $m\to\infty$,
$$
 W_i=\sum_{\substack{x\in G\ \mathrm{odd},\ x\le R\\
                 x/P(x)\le2^{Ci},\ |\nabla_i(x)|>i^{-3}}}
           \frac{\nabla_i(x)}x
                  =a\big(c+o(1)\big).                          \tag{1}
$$
Even before testing membership in $G$ or the size of the
difference, the union of the lists satisfies
$$
 \#\bigcup_{1\le i\le L/b}
       \{x\le R\mid x\ \mathrm{odd},\ x/P(x)\le2^{Ci}\}
                      =O(R^{1-\epsilon}).                       \tag{2}
$$

## What it says

The mass $a$ sums $\pi(v)$ over the heads in $G$. It equals
the natural density for invariant $G$. A stopped group is
finite, so its natural density is zero. The proof estimates
its starts where the path through $P(x)$ stays below $B$.
The lower bound $a\gg1/m$ suffices to keep the error in (1)
small compared with $a$.

## What it does not give

The estimate concerns all retained fibers $P(x)=v$ in the
group together. It gives no sign rule for a prescribed fiber.
It neither asserts that eligible groups exist at arbitrarily
large minima nor rules out a fixed start missing one.

## Comparison

The recursion and the crossing argument occur in
[[theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_proof|L14170, Periodic weights and (5) to (6)]].
There the component is fixed and the crossing calculation sums
sources over depths. At each fixed positive index the difference
has mean zero. Here pulling back just one odd return leaves
$\Pi_{i-1}$ of mean one at the boundary. The proof derives this
identity directly and keeps the relative error as $i$ grows.

L13783 sums signed sources on an invariant set. L13797 samples
the limiting ternary density with weight $1/(x(3x+1))$.
L13808 measures losses over ternary lifts. L13901 uses differences
at consecutive shortcut dates. For a fixed finite target set,
[[theory/models_computation/tao_power_rate/L14183_first_entries_by_residue_class/_index|L14183]]
gives the same constant $c$ times a label density for reciprocal
first entries at one late shortcut date, with a fixed modulus.
In (1) the modulus grows and the weights are signed.

## Standing

Proved, tier 0, recorded by Plasma AI. The statement and argument
come from working notes on ternary differences near a tilted
minimum. A separate Astra reading of the draft checked the
relative errors, including the omitted heads and both restrictions
in (1). The [[theory/models_computation/tao_power_rate/L14190_signed_ternary_differences_on_short_arrivals/_proof|proof]]
derives the group estimate, the crossing sum and the list bound
from the four inputs below. Their estimates are used at tier 0
without rederiving them. No formal verification is claimed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a,b)]]
gives the law $\pi$, its mass at each head and the density
interpretation for invariant sets.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1), (2) and proof (11)]]
supplies strict arrival counts, reciprocal sums and the head tail.
[[theory/models_computation/tao_power_rate/L14157_two_largest_syracuse_atoms/_index|L14157]]
bounds the largest rescaled ternary atom.
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (a1), (E3)]]
bounds the mean absolute difference over a full ternary period.

## How to verify

Check the factor two in $2b_v=v\pi(v)$ and the error in a
single residue class after division by $a$. In the crossing
sum check the negative sign for gap one. The bound on the mean
of $|\nabla_i|$ enters only when removing long arrivals.
The argument needs no further finite search.

## Roadmap

Both estimates hold on the stated inputs. An upper bound
$W_i\le(c-\kappa)a$ for some fixed $\kappa>0$ at even one
allowed precision per group would rule out such groups with
arbitrarily large minima. No such bound is proved.
