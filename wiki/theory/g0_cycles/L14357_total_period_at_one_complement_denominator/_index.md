---
name: theory/g0_cycles/L14357_total_period_at_one_complement_denominator
desc: |
  Bound the sum of least shortcut periods of positive integer
  cycles whose bitwise complements have one reduced denominator.
  The estimate is uniform in the number of runs. A matching count
  for arbitrary numerators does not require periodicity.
tags: []
sources: []
id: L14357
statement: |
  Use T(x)=x/2 on even positive integers and (3x+1)/2 on odd ones.
  For a cycle of least period L flip each bit of its length L
  departure parity word, keeping chronological order. If the
  flipped word has ones at 0<=a_1<...<a_r<L, set
  E=2^L-3^r, F=sum_(j=1)^r 2^(a_j)3^(r-j), q=E/gcd(E,F).
  Then E>0 and q is independent of the cut. Put beta=log_3 2,
  H=-beta log_2 beta-(1-beta)log_2(1-beta). For any nonempty
  finite collection of distinct such cycles with the same q,
  counting rotations only once, the sum A of their least periods
  satisfies A sqrt(ln(2q)) << q^H, hence
  q >> (A sqrt(ln(2A)))^(1/H), with absolute constants.
  Separately for positive odd q put S(z)=z/2 for even z and
  (3z+q)/2 for odd z, n=ceil(log_2(4q)), J_n(z) the odd count
  among the first n departures under S. As odd q tends to infinity
  the number of integers 0<z<4q with
  2^n S^n(z)/(3^(J_n(z)) z) > (4/3)^n is of order q^H/sqrt(n).
  No periodicity is required in this count.
  [map: positive shortcut T and numerator map S]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T00:42:09Z
updated: 2026-12-23T01:03:31Z
---

# theory/g0_cycles/L14357_total_period_at_one_complement_denominator

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14357_total_period_at_one_complement_denominator/_proof|_proof]]: Sum a shifted logarithmic potential over distinct cuts.
Count large contributions by a binomial tilt after first
entry below eight times the denominator. Count arbitrary
numerators separately with the unshifted potential.

***

**A single reduced denominator for the complementary words bounds
the sum of the original cycles' least periods.** The bound allows
any number of odd runs.

## Statement

Use the positive shortcut map $T$, halving an even input and
sending an odd input $x$ to $(3x+1)/2$. For one cycle of least
period $L$, record the $L$ departure parities from any cut.
Flip every bit in place. If the ones in this complementary word
occur at $0\le a_1<\cdots<a_r<L$, put
$$
 E=2^L-3^r,\qquad F=\sum_{j=1}^r 2^{a_j}3^{r-j},
 \qquad q=\frac{E}{\gcd(E,F)}.
$$
Here $E>0$. The corresponding rational periodic point is $F/E$
and its reduced denominator $q$ is independent of the cut.

Take any nonempty finite collection of distinct positive integer
cycles with the same $q$, counting rotations only once. Let $A$
be the sum of their least shortcut periods. With
$\beta=\log_3 2$, $p=1-\beta$ and
$H=-\beta\log_2\beta-p\log_2 p$, one has
$$
 A\sqrt{\ln(2q)}\ll q^H,\qquad
 q\gg\left(A\sqrt{\ln(2A)}\right)^{1/H}.                         \tag{1}
$$
The constants are absolute.

For a separate count, take any positive odd $q$ and put
$S(z)=z/2$ on evens and $S(z)=(3z+q)/2$ on odds.
Write $n=\lceil\log_2(4q)\rceil$ and let $J_j(z)$ count the odd
departures in $j$ steps of $S$. As $q$ tends to infinity through
odd integers,
$$
 \#\left\{z\in\mathbb Z\ \middle|\ 0<z<4q,\quad
 \frac{2^n S^n(z)}{3^{J_n(z)}z}>(4/3)^n\right\}
 \asymp\frac{q^H}{\sqrt n}.                                     \tag{2}
$$

## What it says

Since $H<1$, the denominator grows faster than the total period.
In particular there are only finitely many such integer cycles
at each fixed $q$. For a single cycle,
$$
 \gcd(E,F)\ll\frac{E}{\left(L\sqrt{\ln(2L)}\right)^{1/H}}.
$$
The proof uses distinct integer sites on the original cycles to
bound their total logarithmic correction. It counts short words
on the complementary cycles to bound the number of sites that
can supply the required complementary correction.

## What it does not give

Equation (2) allows arbitrary starting numerators. It gives no
matching family of periodic points for (1). Neither estimate
gives a conflicting upper bound on $q$ or excludes an additional
integer cycle.

## What was on file and what is new

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/paired_parity_conductors/_index|paired parity calculation]]
gives the two carry equations and explains why an integral
complement would force the ordinary cycle.
[[theory/g0_cycles/L14023_denominators_at_fixed_circuit_count/_index|L14023]]
bounds the logarithm of the reduced denominator at fixed circuit
count, with sharp four-circuit coefficients in
[[theory/g0_cycles/L14096_sharp_denominators_for_four_primitive_circuits/_index|L14096]],
under their stated inputs.
[[theory/g0_cycles/L13715_pointwise_multicut_and_moving_modulus_cycle_denominator_floors/_index|L13715(b)]]
allows an exceptional set of words in each weight class.
Here the source must be an integer cycle. On that domain the
estimate covers every run count and adds the periods at fixed $q$.

**The search behind "new".** A search on 2026-12-23 covered the
ledger, theory and research pages and library cards for bitwise
complements, paired parity conductors, complementary denominators,
total period and fixed circuit count. This comparison is confined
to the corpus. No outside literature search or priority claim is
made.

## Standing

Author-recorded at tier 0. The result comes from working notes on
the numerators of complementary cycles and a second argument using
a shifted height. Two Astra mathematical readers, independent of
the writers and the card author, checked the joint estimate and
the scope of the unrestricted example. The card author derived
the estimates for both potentials and the matching count in (2).
These readings confer no verification tier.

**Dependency roles.** The proof derives the cycle identities and
the counting estimates directly. The cited results supply context.

## How to verify

In the [proof](_proof.md) check why every fixed shift preserves
distinctness, how many offsets can give a witness of a given
length and how the binomial estimate retains the square root.
For (2) check the shorter word length when the numerator is small.
No computation is needed.

## Roadmap

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/paired_parity_conductors/_index|integer transfer question]]
asks what the source divisibilities force on the complementary
carry. A sufficiently large lower bound on $\gcd(E,F)$ for
nontrivial cycles would contradict (1).
