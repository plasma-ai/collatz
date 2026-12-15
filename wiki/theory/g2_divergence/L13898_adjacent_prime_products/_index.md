---
name: theory/g2_divergence/L13898_adjacent_prime_products
desc: |
  For one positive odd start, each square class away from
  three occurs only a bounded number of times among late
  products of consecutive shifted corrections with gap
  other than two. For a prescribed gap the bound can
  include all starts prime to six together.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, Theorem 2.1 and (1.1)
id: L13898
statement: |
  Assume Evertse and Ferretti (2013), Theorem 2.1, and the
  rational finite-place Subspace Theorem. Use odd x_0=u>0,
  2^g_t x_(t+1)=3x_t+1 with odd outputs, G_t=sum_(j<t) g_j,
  D_t=2^G_t (x_t-1)-3^t u. Let K(d) multiply the primes above
  three with odd valuation in |d|. Logs are binary. Count only
  t with g_t different from two. All bounds are absolute.
  For fixed u,k and t>=128+16 log u, K(D_t D_(t+1))=k at O(1)
  dates in all. On a miss these kernels tend to infinity on
  the counted dates, including infinitely many with gap one.
  With the same u,k and t>=128+16 log u, the equality
  K(D_t D_r)=k holds on O(1) pairs with r>t, g_r different
  from two and G_r<=9G_t/8. In any clock interval [P,9P/8],
  at most pi(X)+O(X^(3/4)) counted dates after this cutoff
  have K(D_t)<=X for X>=2, where pi counts primes.
  For t>=128+32 log u, fixed k and a prescribed gap other
  than two, K(D_t D_(t+1))=k on O(1) pairs (u,t) across
  all u prime to six, or across all odd u in one (X,2X].
  This also holds pooling all counted gaps >=.12 G_t.
  In (X,2X] any list of <=X/w kernels, w>=2, catches a
  consecutive product at any such late date with gap other
  than two on O(X log(2w)/w) odd starts.
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-15T15:30:34Z
updated: 2026-12-15T15:30:34Z
---

# theory/g2_divergence/L13898_adjacent_prime_products

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13898_adjacent_prime_products/_proof|_proof]]: Bound the clocks by the quantitative Subspace Theorem.
Separate observations in a short interval by comparing
two square roots at two and over the reals. Use the
next odd step for large gaps.

***

**There is an absolute bound on repetitions of each adjacent
product kernel over the entire future of a fixed start, excluding
gaps of two and a short initial segment.**

## Statement

Use odd positive $x_0=u$ and odd returns
$$
  2^{g_t}x_{t+1}=3x_t+1,\qquad
  G_t=\sum_{j<t}g_j,\qquad D_t=2^{G_t}(x_t-1)-3^t u .
$$
Write $K(d)$ for the product of the primes greater than three of
odd valuation in $|d|$. Each $D_t$ is odd. Write $E_t=K(D_tD_{t+1})$.
All logs are binary. Count a date only when $g_t\ne2$. Assume the
quantitative Subspace Theorem of Evertse and Ferretti, Theorem 2.1,
and for the comparison across starts the rational finite-place
Subspace Theorem. All implied constants are absolute.

1. **One start.** For each $u$ and each positive integer $k$,
   $$
       \#\{t\ge128+16\log u:g_t\ne2,\ E_t=k\}=O(1).             \tag{1}
   $$
   On a path missing one, infinitely many gaps are one and
   $E_t\to\infty$ along the dates with $g_t\ne2$.
2. **Two dates.** For each $u,k$ there are $O(1)$ pairs
   $$
      128+16\log u\le t<r,\quad g_t,g_r\ne2,\quad
      G_r\le9G_t/8,\quad K(D_tD_r)=k.                          \tag{2}
   $$
   For $P>0$, $X\ge2$, at most $\pi(X)+O(X^{3/4})$ dates
   $t\ge128+16\log u$ with $g_t\ne2$ and $G_t\in[P,9P/8]$
   have $K(D_t)\le X$. Here $\pi$ counts primes.
3. **Different starts.** Use $t\ge128+32\log u$. Take all
   $u$ prime to six, or all odd $u$ in any one $(X,2X]$, $X\ge1$.
   For a prescribed gap $g\ne2$ and fixed $k$, the number of
   pairs $(u,t)$ with $g_t=g$ and $E_t=k$ is $O(1)$. The same
   bound holds taking all $g_t\ne2$ with $g_t\ge .12G_t$ together.
4. **All gaps except two.** Use the cutoff in part 3. For any
   $w\ge2$ and any list of at most $X/w$ positive integers, the
   number of odd $u$ in $(X,2X]$ with a listed $E_t$ at some
   counted date is $O(X\log(2w)/w)$.

## What it says

Part 1 allows arbitrary separation between occurrences. The two
individual kernels may vary even when their product has fixed
square class. Part 4 permits one list chosen for all the starts
and dates. In particular, outside the stated exceptional set
every late product with gap other than two has kernel above $X/w$.

## What it does not give

At a gap of two, $D_{t+1}=3D_t$ and $E_t=1$. This happens forever
after reaching one. Part 4 counts starts, with no assertion of
bounded total multiplicity across different intermediate gaps.
There is no upper estimate here contradicting part 1 on a miss.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13890_odd_return_prime_kernel/_index|L13890]]
and [[theory/models_computation/tao_power_rate/L13894_prime_kernels_before_arrival/_index|L13894]]
bound individual prime products outside a small exceptional set.
[[theory/g2_divergence/L13895_odd_return_square_classes/_index|L13895]]
bounds the rank on a single path. Here the quantity held fixed
is one product class. The count runs through all future dates
and, with a prescribed gap, can include all starts prime to six.

## Standing

Author-recorded at tier 0. The two Subspace Theorem inputs are
external. No distribution law for the orbits is assumed.

## How to verify

Check the two valuations at the first date and the extra form for
a large gap. Check that the rounded lists are finite independently
of the field and that their determinant and height meet the stated
threshold. For (2) check the second date on the conic. Across
starts check the two root labels, the congruence after division by
the common power of two and the use of the next step. In part 4
count multiples of each divisor only once across the whole list.

## Roadmap

- [x] Count occurrences over the whole future of one start.
- [x] Compare starts for a fixed gap and count exceptions for varying gaps.
- [ ] Independent adversarial verification for tier 1.
- [ ] Force a bounded subsequence of $E_t$ at gaps other than two on any supposed miss.
