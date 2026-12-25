---
name: theory/g2_divergence/L13553_linear_floor_above_critical_density
desc: |
  Consequences of a linear even-step floor with constant c > c_0 = 1 - log_3 2
  = 0.369...: no divergent orbit (resolving both halves of divergence), at
  most 1/(3(2^gamma - 1)) cycles with gamma = 1/(1 - c) - log2 3, and every
  start enters a cycle within C(1 + b(n)) steps. By contrast, the height-based
  analogue for odd-denominator positive rationals fails for every c > c_0 on
  (3^K - 2^K)/(2^N - 3^K). Complete implication from an open hypothesis;
  proves nothing unconditionally.
tags: []
sources: []
id: L13553
statement: |
  T is the shortcut map: T(x) = x/2 for even x and (3x + 1)/2 for odd
  x, on the positive integers and, with the parity of the numerator, on
  the rationals with odd denominator. E_t(x) is the number of even
  terms among x, T(x), ..., T^(t-1)(x); b(n) is the bit length of a
  positive integer n; alpha = log2 3 and c_0 = 1 - 1/alpha =
  1 - log_3 2, so that 0.36907 < c_0 < 0.36908. For a real c > 0,
  (LF_c) is: there is B >= 0 with E_t(n) >= c t - B (1 + b(n)) for
  every integer n >= 1 and t >= 0. (a) Suppose (LF_c) holds for some
  c > c_0. Then c <= 1/2, and: (a1) no positive orbit of T tends to
  infinity, so every positive orbit enters a cycle; (a2) with
  gamma = 1/(1 - c) - alpha > 0, the least odd element of every
  positive cycle is at most 1/(3 (2^gamma - 1)), so there are at most
  that many positive cycles; (a3) there is C such that for every n >= 1
  the orbit of n is in a cycle from some time t <= C (1 + b(n)) on.
  (b) For integers K >= 1 and N > K with 2^N > 3^K, the rational
  x = (3^K - 2^K)/(2^N - 3^K) is positive, has odd denominator, and
  T^N(x) = x with the first K steps odd and the next N - K even; so
  E_(jN)(x) = j (N - K) for every j >= 0. Consequently, for every
  c > c_0 and every B >= 0 there are a positive rational x with odd
  denominator and a t with E_t(x) < c t - B (1 + log2 H(x)), where
  H(x) is the larger of the numerator and the denominator of x in
  lowest terms. The hypothesis of (a) is not proved for any c > 0.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-03T06:29:02Z
updated: 2026-12-24T10:51:36Z
---

# theory/g2_divergence/L13553_linear_floor_above_critical_density

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13553_linear_floor_above_critical_density/_proof|_proof]]: Proof that a linear floor for the even steps with a constant above
1 - log_3 2 leaves no divergent orbit, finitely many cycles and a
linear time to enter a cycle, and that the same floor for positive
rationals fails above that constant: the logarithmic step identity,
the descent below a fixed size, the cycles, and the periodic
rationals of the words 1^K 0^(N-K).

[[theory/g2_divergence/L13553_linear_floor_above_critical_density/evidence/_index|evidence/]]: Exact checks of the steps in the proof of what a linear floor gives
above the constant 1 - log_3 2: the step identity on orbits, the
enclosure of the constant, the value of the cycle bound at 1/2, the
periodic rationals of clause (b), pairs whose density of even steps
is just above the constant, and the cycle 4, 6, 9 of the remark on
the sign. The hypothesis of clause (a) is open, so no instance of
(a) is tested.

***

**An implication from an open hypothesis. It says where on the scale
of constants a linear floor would settle the divergence question, and
that the rational form of the floor stops exactly there. It proves
nothing about an orbit.**

## Statement

$T$ is the shortcut map, $T(x)=x/2$ at even $x$ and $(3x+1)/2$ at odd
$x$, on the positive integers and, with the parity of the numerator,
on the rationals with odd denominator. $E_t(x)$ is the number of even
terms among $x,T(x),\dots,T^{t-1}(x)$, and $b(n)$ is the bit length of
$n$. Put $\alpha=\log_23$ and

$$
c_0=1-\frac1\alpha=1-\log_32=0.36907\ldots
$$

**(LF$_c$)**, for a real $c>0$: there is $B\ge0$ with
$E_t(n)\ge ct-B\,(1+b(n))$ for every integer $n\ge1$ and $t\ge0$.

**Claim.** (a) Suppose (LF$_c$) holds for some $c>c_0$. Then
$c\le\tfrac12$, and:

- **(a1)** no positive orbit of $T$ tends to infinity, so every
  positive orbit enters a cycle;
- **(a2)** with $\gamma=\tfrac1{1-c}-\alpha>0$, the least odd element
  of every positive cycle is at most $\dfrac1{3\,(2^\gamma-1)}$, so
  there are at most that many positive cycles;
- **(a3)** there is $C$ such that for every $n\ge1$ the orbit of $n$
  is in a cycle from some time $t\le C\,(1+b(n))$ on.

(b) For integers $K\ge1$ and $N>K$ with $2^N>3^K$, the rational

$$
x=\frac{3^K-2^K}{2^N-3^K}
$$

is positive, has odd denominator, and $T^N(x)=x$ with the first $K$
steps odd and the next $N-K$ even; so $E_{jN}(x)=j\,(N-K)$. Hence for
every $c>c_0$ and every $B\ge0$ there are a positive rational $x$ with
odd denominator and a $t$ with
$E_t(x)<ct-B\,(1+\log_2H(x))$, where $H(x)$ is the larger of the
numerator and the denominator of $x$ in lowest terms.

## What it says

**The scale of constants has one mark, at $c_0$.**
[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|L13535 (tier 0) has five equivalent forms of the floor with an unspecified constant]].
With an unspecified constant the floor is not known to give either of
the two open halves of the divergence question,
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]] and
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]],
which together say that no positive orbit diverges
([[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]). With
a constant above $c_0$ it gives both at once, by (a1), with finitely
many cycles and a linear time to reach one. A divergent orbit has
even steps of density at most $c_0$, and a cycle has them of density
above $c_0$; that is why the mark is there.

**At $c=\tfrac12$ the bound of (a2) is 1.** Then
$2^\gamma=\tfrac43$, the least odd element of a cycle is 1, and the
only cycle is $\{1,2\}$. So (LF$_{1/2}$) is the conjecture itself with
a linear time, and the claim interpolates between $c_0$ and
$\tfrac12$.

**The rational floor stops at $c_0$.** By (b) the rationals with odd
denominator have positive periodic points whose even steps have any
rational density in $(c_0,1)$, as near to $c_0$ as wanted. So a floor that holds
for all positive rationals with odd denominator, with the height in
place of the bit length, has constant at most $c_0$, and cannot give
(a). An argument that is to reach a constant above $c_0$ has to use
that the start is an integer, and has to fail on these rationals.

**Above $\tfrac13$ the sign of the correction is used too.** This is a
remark beside the claim. Write $y=x+1$. A step of $T$ sends an even
$y$ to $3y/2$ and an odd $y$ to $(y+1)/2$, and the even steps of $x$
are the halvings of $y$. Now let an odd $y$ go to $(y+1)/2$ or to
$(y-1)/2$, among positive integers. Then $4\to6\to9\to4$ is a cycle,
with the choice $(9-1)/2$ at 9, and it has one halving in three
steps. It is the mirror image of the cycle $-5,-7,-10$ of $T$ on the
negative integers, where $y=-4,-6,-9$. Since $\tfrac13<c_0$, a floor
that holds for every such walk has constant at most $\tfrac13$. So an
argument for a constant above $\tfrac13$, and with it one for a
constant above $c_0$, has to use that one is added at every halving,
and has to fail when one may be subtracted. The fixed point $-1$ of
$T$, where $y=0$, has no even step at all; the walk on positive $y$
leaves it out, and $\tfrac13$ is the cap that remains. The cap was
noted on 3 December 2026 in an outside work with the model
`gpt-6.2-astra`, read by a second session of that model; the cycle is
checked in the evidence.

## What it does not give

- **No floor.** (LF$_c$) is not proved for any $c>0$. The best floor
  on file is
  [[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|the squared logarithm of L13534 (tier 0)]].
- **Nothing below $c_0$.** For $c<c_0$ the hypothesis is not known to
  give either half of the divergence question, and this claim does
  not show that it cannot. At $c=c_0$ it gives both, by another claim:
  [[theory/spine_potential/paid_excursion/L15001_clock_free_price_is_the_critical_floor/_index|L15001 (tier 0) proves that (LF$_{c_0}$) is equivalent to a bound $T^t(n)+1\le C(n+1)^k$ and leaves no divergent orbit, from L3924]].
  [[research/g2_divergence/growth_ceiling_l984/equivalent_forms|A report on the page of equivalent forms has the same, from L980 and L3924]].
  The case $c=c_0$ is not a clause of this claim.
- **No value of $C$.** In (a3), $C$ contains the longest time that a
  start below a fixed size takes to enter its cycle, which is finite
  by (a1) and not bounded here.
- **Nothing about whether the rational floor holds at or below
  $c_0$.** (b) is a ceiling for its constant, not a proof of it. What
  is proved for positive rationals, and for the walks of the remark
  on the sign, is the square of a logarithm:
  [[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|clauses (d) and (b) of L13555 (tier 0)]].

## What was on file and what is new

- [[theory/wall/drift/L63_quantified_drift_floor/_index|L63 (iii) (tier 1) has the density of odd steps on an orbit that repeats no value, at every cut and with explicit terms]],
  for the map with $3n+1$ and $n/2$. In the steps of $T$ it says that
  such an orbit has at most $c_0t+O(\log t)$ even steps among its
  first $t$. Clause (a1) follows from it; the proof page gives a
  direct argument that also gives (a3).
- [[theory/g2_divergence/L982_growth_exponent_odd_density/_index|L982 (tier 0) relates the growth exponent of an orbit to its odd density]].
- The card of
  [[theory/g2_divergence/L984_no_odd_density_one_orbit/_index|L984]]
  notes that more than the share $c_0$ of the steps of a cycle are
  even.

**The search behind "new".** Run on 3 December 2026 over the ledger,
the research pages, the theory pages and the library, by fixed
strings: `1 - log_3 2`, `critical even density`, `0.369`,
`finitely many cycles`, `enters a cycle`, `3^K - 2^K`, `3^k - 2^k`,
`log 2 / log 6`, `density edge`, `c > c_0`, `no divergent orbit` and
`stopping time`. No ledger row and no page states what a linear floor
gives when its constant is above $c_0$, a bound for the least element
of a cycle from such a floor, or a ceiling $c_0$ for the constant of a
floor on positive rationals. No search of the literature was run for
this claim; bounds of the stopping time by a multiple of the number of
digits are classical as conjectures, and nothing here is claimed to be
new beyond the corpus.

## Standing

**Tier 0, author-recorded.** No review record is filed.

- **The source.** The statements were found on 3 December 2026 in
  working texts by sessions of Claude models, and a second session,
  charged to check them, derived them again. No model of another
  family has read those texts.
- **Derived here.** This page's author (Claude Fable 5.2) derived
  every step of the proof page from the statements; the bound of (a2)
  in the form $1/(3(2^\gamma-1))$, the remark at $c=\tfrac12$ and the
  constant of Lemma 2.1 are this page's. The author is of the same
  model family as the source, so this reading is not independent by
  family. A derivation by one reader is not a review.

## How to verify

Read [_proof.md](_proof.md). Then run the evidence from the repository
root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13553_linear_floor_above_critical_density/evidence/main.py

The [[theory/g2_divergence/L13553_linear_floor_above_critical_density/evidence/_index|evidence]]
checks the step identity on orbits, the periodic rationals of (b) for
every pair up to $K=14$, the enclosure of $c_0$, the value 1 of the
bound of (a2) at $c=\tfrac12$ with the product identity on the cycle
$\{1,2\}$, pairs $(K,N)$ whose density of even steps is below
given constants above $c_0$, and the cycle of the remark on the sign.
The hypothesis of (a) is open, so no instance of (a) is tested.

## Roadmap

- [ ] Review under the verification contract.
- [ ] A reading by a model of another family.
- [ ] Whether a floor with a constant below $c_0$ gives one half of
  the divergence question. At $c=c_0$ the floor gives both halves, by
  [[theory/spine_potential/paid_excursion/L15001_clock_free_price_is_the_critical_floor/_index|clauses (b) and (c) of L15001 (tier 0)]].
- [ ] The case $c=\tfrac25$ as a remark here, beside the case
  $c=\tfrac12$.
  [[research/g2_divergence/growth_ceiling_l984/floor_by_constant|A report on the page of the floor at named constants has it: at $c=\tfrac25$ the bound of (a2) is $1/(32^{1/3}-3)=5.7207...$, the orbits of 3 and 5 reach 1, and so (LF$_{2/5}$) with any $B$ gives the whole conjecture; a second reader judged that it stands]].
