---
name: theory/g2_divergence/L14151_complexity_and_initial_height_of_a_segment
desc: |
  Linear factor counts at every length force a large start on
  a segment of distinct states. A count at just one large length
  bounds the segment length when the initial height is controlled.
tags: []
sources: []
id: L14151
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers and the
  finite-place rational Subspace Theorem. Let w_n(x) list the
  parities of T^i x for 0<=i<n, and w_infty(x) for all i>=0.
  For integers m>=1 let fc_w(m) count distinct contiguous
  length-m words wholly in w, zero when m exceeds its length.
  In the two finite assertions take every integer N>=0 and
  positive integer x such that T^i x for 0<=i<=N are distinct,
  and put n=N+1, w=w_n(x).
  (1) For all real c>=1 and epsilon>0 there is an integer n_0>=1
  such that every such segment with n>=n_0 and fc_w(m)<=cm at
  all 1<=m<=n has log_2 x>=(1-epsilon)n.
  (2) For all real c>=1 and c'>=0 there are c''>0 and an integer
  m_0>=1 such that for every such segment and every m>=m_0,
  log_2 x<=c'm and fc_w(m)<=cm imply N<c''m.
  (3) For every positive integer x, either its orbit is eventually
  periodic and fc_(w_infty(x)) is bounded or fc_(w_infty(x))(m)/m
  tends to infinity as m tends to infinity. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14402]
created: 2026-12-20T04:42:23Z
updated: 2026-12-23T03:37:38Z
---

# theory/g2_divergence/L14151_complexity_and_initial_height_of_a_segment

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14151_complexity_and_initial_height_of_a_segment/_proof|_proof]]: Apply the finite factor profile at one length and then at
an arbitrarily small fixed proportion of the word. Test
long prefixes to obtain the assertion for the infinite word.

***

**Linear factor complexity through all lengths requires at least
$(1-o(1))n$ bits of initial height for $n$ distinct inputs.**

## Statement

Take $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. For $x\ge1$
write $x_i=T^ix$, $w_n(x)$ for the parities at $0\le i<n$ and
$w_\infty(x)$ for the whole parity sequence. For integers $m\ge1$,
$\operatorname{fc}_w(m)$ counts distinct length-$m$ contiguous
factors wholly inside $w$. It is zero for $m>|w|$.

Use the finite-place rational Subspace Theorem. The first two
assertions apply to every integer $N\ge0$ and positive integer $x$
with $x_0,\ldots,x_N$ pairwise distinct. Set $n=N+1$ and
$w=w_n(x)$, including the parity of $x_N$.

1. For every real $c\ge1$ and $\epsilon>0$ there is an integer
   $n_0\ge1$ such that for every such segment with $n\ge n_0$,
   if $\operatorname{fc}_w(m)\le cm$ for all $1\le m\le n$, then
   $\log_2 x\ge(1-\epsilon)n$.
2. For every real $c\ge1$ and $c'\ge0$ there are $c''>0$ and an
   integer $m_0\ge1$ such that for every such segment and every
   integer $m\ge m_0$, if $\log_2 x\le c'm$ and
   $\operatorname{fc}_w(m)\le cm$, then $N<c''m$.
3. For every positive integer $x$, either its orbit is eventually
   periodic and $\operatorname{fc}_{w_\infty(x)}$ is bounded, or
   $\operatorname{fc}_{w_\infty(x)}(m)/m\to\infty$ as $m\to\infty$.

## What it says

The constants in each finite test are fixed before choosing the
segment. The first estimate has the best possible leading coefficient.
Taking $x=2^n$ gives $n$ distinct inputs and the word $0^n$.

## What it does not give

The proof gives no effective thresholds and no positive lower
bound for the entropy of an escaping orbit.

## What was on file and what is new

L13796(1) gives the infinite conclusion on escape. Its finite
count allows factors to continue past the observed inputs and
requires $\limsup(\log_2 x)/m<1$. Here the factors end within
the observed word and part 2 allows every fixed $c'\ge0$.

## Standing

Proved, tier 0. This is Theorem G(2) at
`theorem_g_orbits_that_do_not_repeat` in
`paper/parts/front_matter/introduction.tex`. The
[[theory/g2_divergence/L14151_complexity_and_initial_height_of_a_segment/_proof|proof]]
deduces both tests from [[theory/g2_divergence/L14402_factor_counts_and_initial_height/_index|L14402]]. The constant in part 2 can
be any $c''>c'+C(c)$ with $C$ as in that lemma.

**Dependency roles.** L14402 bounds the number of distinct
length-$m$ factors in a segment when $m/n$ tends to a fixed
positive proportion. Its proof uses the Subspace Theorem.
L13796 is a comparison only.

## How to verify

In `paper/parts/p05_non_reaching_orbits/factor_complexity.tex`
apply `factor_complexity_profile` with $m=\lfloor\alpha n\rfloor$
for the first test. For the second, first truncate the word to
$\lceil c''m\rceil$ inputs. The difference between $n$ and $N$
matters only at the truncation.

## Roadmap

Both finite implications and the infinite dichotomy are proved.
