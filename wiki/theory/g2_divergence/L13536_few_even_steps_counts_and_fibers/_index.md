---
name: theory/g2_divergence/L13536_few_even_steps_counts_and_fibers
desc: |
  Counts of the starts of the shortcut map with few even steps. In any
  set of 2^h consecutive integers, at most K^(s+1) starts have at most
  s even steps among their first h^(1+eta). The integers with one
  clock, one endpoint and s even steps number at most C v^s for every
  v > 2^gamma = 1.581383..., gamma = max H_2(p)(1 - alpha p)/(1 - p),
  and at least (3/2)^s/(3s/2 + 1) for some endpoints; the same upper
  bound holds for a short interval of endpoints. With L13534 these give
  three bounds for the mixed moment on [0, 2^h) past the horizon
  6.528, each of which fails on the mirror interval.
tags: []
sources: []
id: L13536
statement: |
  T is the shortcut map on all integers: T(x) = x/2 for even x and
  (3x + 1)/2 for odd x. E_t(n) is the number of even terms among
  n, T(n), ..., T^(t-1)(n). alpha = log2 3, beta = alpha - 1, and H_2
  is the binary entropy. I is any set of 2^h consecutive integers.
  (a) Let 0 <= a <= b and s >= 0 with 2^b >= 3^a (2^h + 2^s). If n and
  n' in I have the same number i <= s of even terms among their first
  a terms, and the same parities at the positions a, ..., b - 1, then
  T^a(n) = T^a(n') and |n - n'| <= 2^s - 1.
  (b) Let C_I(N, s) be the number of n in I with E_N(n) <= s, and
  a_0 = 0, a_(j+1) = ceil(alpha a_j) + h + 2. If k >= 1, a_k <= N and
  s <= h, then C_I(N, s) <= 2^s k (s + 1) (N + 1)^floor(s/k). For every
  eta > 0 there is K_eta with C_I(ceil(h^(1+eta)), s) <= K_eta^(s+1)
  for every h >= 1, s >= 0 and I.
  (c) Let M_s be the largest number of integers n with T^t(n) = u and
  E_t(n) = s, over all t >= 0 and all integers u. Then M_s <= 2^s;
  M_s <= 1 + v^(s+1)/(1 - (1 + v^(-beta))/v) for every v > z_0, where
  z_0 = 1.72654... is the root of z = 1 + z^(-beta); for every
  v > 2^gamma there is C_v with M_s <= C_v v^s for every s, where
  gamma is the maximum over 0 <= p <= 1/alpha of
  H_2(p) (1 - alpha p)/(1 - p), gamma = 0.661187... < 2/3 and
  2^gamma = 1.581383...; and M_(2m) >= (3/2)^(2m)/(3m + 1) for every
  m >= 1.
  (d) For every v > 2^gamma there is C'_v such that, for every
  t >= s >= 0 and every real interval Y of length 3^(t-s)/2^t, at most
  C'_v v^s integers n have E_t(n) = s and T^t(n) in Y.
  (e) There are c > 0 and h_0 such that for every h >= h_0: the sum
  over 0 <= n < 2^h of h^(-E_(7h)(n)/2) is at most exp(-c (ln h)^2);
  for every set J of at most 2^(17h/10) consecutive integers, the sum
  of (8/5)^(-E_(7h)(n)) over the 0 <= n < 2^h with T^(7h)(n) in J is at
  most h^(-c); and for every q >= h^64 the sum over 0 <= n < 2^h of
  (8/5)^(-E_q(n)) is at most exp(-c (ln h)^2). For every eta > 0 there
  are z > 1 and c' > 0 with the sum over 0 <= n < 2^h of z^(-E_N(n))
  at most exp(-c' (ln h)^2) at N = ceil(h^(1+eta)), for large h. On
  the integers -2^h <= n <= -1 each of these sums is at least 1, with
  -1 in J for the second.
  Clause (e) uses L13534. [map: shortcut T]
status: proved
tier: 0
depends_on: [L118, L13534]
created: 2026-12-02T02:43:25Z
updated: 2026-12-04T06:52:07Z
---

# theory/g2_divergence/L13536_few_even_steps_counts_and_fibers

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13536_few_even_steps_counts_and_fibers/_proof|_proof]]: Proof of the claim: the staircase of a start and the identity of a
segment; two starts of one interval that share a late stretch of
parities meet; the count of the starts of an interval with few even
steps; the starts with one clock, one endpoint and a given number of
even steps, with an elementary bound, an entropy bound and a lower
bound; the same for an interval of endpoints; three bounds for the
mixed moment on the first interval; the programs; and what the
argument uses.

[[theory/g2_divergence/L13536_few_even_steps_counts_and_fibers/evidence/_index|evidence/]]: Exact checks for the counts of starts with few even steps: the
identity of a segment on integers of both signs, the meeting of two
starts and the count on small intervals by enumeration, exact fibers
by a recurrence, the shell inequality, the endpoints of the lower
bound, an enclosure of gamma and of z_0, and the numbers of the
three bounds. The bounds for large sizes are not tested.

***

## Statement

`T` is the shortcut map on all integers: `x/2` for even x and
`(3x + 1)/2` for odd x. `E_t(n)` is the number of even terms among the
first t terms of n. Put `alpha = log2 3` and `beta = alpha - 1`; `H_2`
is the binary entropy. I is any set of `2^h` consecutive integers,
positive or not.

**Claim.**

- **(a) Two starts that share a late stretch meet.** Let
  `0 <= a <= b` and `s >= 0` with `2^b >= 3^a (2^h + 2^s)`. If n and
  `n'` in I have the same number `i <= s` of even terms among their
  first a, and the same parities at the positions `a, ..., b - 1`,
  then `T^a(n) = T^a(n')` and `|n - n'| <= 2^s - 1`.
- **(b) The starts of an interval with few even steps.** Let
  `C_I(N, s)` be the number of n in I with `E_N(n) <= s`, and
  `a_0 = 0`, `a_(j+1) = ceil(alpha a_j) + h + 2`. If `k >= 1`,
  `a_k <= N` and `s <= h`, then

      C_I(N, s) <= 2^s k (s + 1) (N + 1)^floor(s/k).

  For every `eta > 0` there is `K_eta` with
  `C_I(ceil(h^(1+eta)), s) <= K_eta^(s+1)` for every `h >= 1`,
  `s >= 0` and I.

- **(c) Fibers.** Let `M_s` be the largest number of integers n with
  `T^t(n) = u` and `E_t(n) = s`, over all `t >= 0` and all integers u.
  Put

      gamma = max over 0 <= p <= 1/alpha of H_2(p) (1 - alpha p)/(1 - p) = 0.661187... < 2/3,        2^gamma = 1.581383....

  Then:

  - `M_s <= 2^s`;
  - `M_s <= 1 + v^(s+1)/(1 - (1 + v^(-beta))/v)` for every `v > z_0`,
    where `z_0 = 1.72654...` is the root of `z = 1 + z^(-beta)`;
  - for every `v > 2^gamma` there is `C_v` with `M_s <= C_v v^s` for
    every s;
  - `M_(2m) >= (3/2)^(2m)/(3m + 1)` for every `m >= 1`.

  So the growth rate `limsup (1/s) log2 M_s` lies in
  `[log2(3/2), gamma] = [0.5849..., 0.6611...]`.

- **(d) A short interval of endpoints.** For every `v > 2^gamma`
  there is `C'_v` such that, for every `t >= s >= 0` and every real
  interval Y of length `3^(t-s)/2^t`, at most `C'_v v^s` integers n
  have `E_t(n) = s` and `T^t(n)` in Y.
- **(e) Three bounds on the first interval.** There are `c > 0` and
  `h_0` such that, for every `h >= h_0`:

      sum over 0 <= n < 2^h of h^(-E_(7h)(n)/2)  <=  exp(-c (ln h)^2);

      sum over 0 <= n < 2^h with T^(7h)(n) in J of (8/5)^(-E_(7h)(n))  <=  h^(-c)        for every set J of at most 2^(17h/10) consecutive integers;

      sum over 0 <= n < 2^h of (8/5)^(-E_q(n))  <=  exp(-c (ln h)^2)        for every q >= h^64.

  Also, for every `eta > 0` there are `z > 1` and `c' > 0` with the sum
  of `z^(-E_N(n))` over `0 <= n < 2^h` at most `exp(-c' (ln h)^2)` at
  `N = ceil(h^(1+eta))`, for large h. On the integers
  `-2^h <= n <= -1` each of these sums is at least 1, with `-1` in J
  for the second.

Clause (e) uses L13534. Clauses (a) to (d) use no hypothesis.

## Standing

Proved, tier 0: author-recorded. No independent review is filed, and no
Lean declaration covers the claim. The constants `K_eta`, `C_v`,
`C'_v`, c and `h_0` are not computed.

**What it says.**

- **(a) and (b) count the starts of any interval.** Two starts of one
  interval that agree on a stretch of parities late enough, and have
  the same number of even steps before it, are at the same state when
  the stretch begins. So a start with few even steps is fixed, up to
  `2^s` choices, by a stretch that holds few of them. No bound on the
  place of the interval is used.
- **(c) and (d) count the starts that reach one endpoint.** Going
  back from an endpoint, an even step doubles and an odd step is
  possible for one residue in three. With s even steps there are at
  most `2^s` starts, whatever the number of odd steps; the claim
  lowers the base to `1.5814` and shows that it is at least `3/2`.
  The number `gamma` is the best value of an entropy against the
  number of even steps that a block of free parities must be paid
  with.
- **(e) reads these counts with the floor of L13534.** A positive
  start below `2^h` has at least a multiple of `log h` even steps
  among `7h`, and of `(log h)^2` among a power of h. Each sum of (e)
  is a sum over the number s of even steps of a count times
  `z^(-s)`, and it starts at that floor.

**In terms of the mixed mass.** With `a_q(n) = q - E_q(n)` the number
of odd terms, the sum of `z^(a_q(n))` is `z^q` times the sum of
`z^(-E_q(n))`.
[[research/g1_tower/mixed_mass_past_bit_length/_index|On the page on the mixed mass]],
the start `-1` alone gives the mirror interval the mass `z^q`. So (e)
says that on `[0, 2^h)` the mass is below that of the single start
`-1`, by a factor `exp(-c (ln h)^2)` or `h^(-c)`, at clocks beyond the
horizon `6.528...` where no bound on every interval has a loss below
the critical saving. Each bound of (e) fails on the mirror interval.
They are far from the estimate `M(z, L, eps)` of that page, which
compares the mass with the free value, exponentially smaller than
`z^q` at these clocks.

**What is left open by (e).** The whole sum at a fixed tilt and a
clock proportional to h. (e) has the tilt `sqrt(h)` at the clock `7h`;
the tilt `8/5` at the clock `7h` for the mass that reaches one
interval of endpoints; and the tilt `8/5` at the clock `h^64`. To pass
from the second to the whole sum one would bound the number of
intervals of `2^(17h/10)` endpoints that the starts with few even
steps reach.

**Dependency roles.**

- [[theory/g0_cycles/L118_joint_local_blindness/_index|L118, clause (A), gives each word of H parities once among `2^H` consecutive integers]].
  It is used by its statement, for integers of both signs, in the
  proofs of (c) and (d). L118 is at tier 0.
- [[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534 gives the least number of even steps of a positive start]]:
  its clause (b) at the clock `7h`, and its clause (c) at the clocks
  `h^(1+eta)` and `h^64`. It is used by its statement, in clause (e)
  only. L13534 is at tier 0.

**Derived again for this card.** Every clause.

- (a), (b): the identity of a segment for integers of both signs, the
  integer that is too small to be a nonzero multiple of `2^b`, the
  stretches, and the count of sparse sets of positions.
- (c): the shells of the staircase, the inequality between the height
  of a shell and its odd letters, the sum over the shells; and the
  count of words with a third of odd letters against the `3^m`
  endpoints.
- (c), (d), the entropy bound: one proof, for an interval of
  endpoints, with explicit choices of the constants in their order.
  The block in which the clock ends is treated in the proof, so the
  bound for one endpoint follows from the bound for an interval.
- (e): each sum, with its numbers.

**Read once and not derived again.** Nothing in the claim. The source
has three further sections, on the signed test of L13535 with its full
budget, on the starts that descend to a small state, and on the number
of intervals of endpoints that would be needed; they were not read and
are not filed.

**On record.** The statements and first proofs come from a text by the
outside model `gpt-6.2-astra` on the open step of L13523. Neither
reading below is a filed review, and they give no tier.

- **A full derivation** by a model of another family, Claude Fable
  5.2, which wrote none of that text. It is the proof page here, so it
  is the work of this card's author and no review of the card.
- **An adversarial reading** by `gpt-6.2-astra`, in a fresh session,
  on 2026-12-02: the model that wrote the text, so not an independent
  reading in the sense of the corpus. It found each of these sections
  correct. Its verdict on the text as a whole was negative: a last
  part, on the number of intervals of endpoints, proves a lower bound
  where the text needs an upper bound. That part is not used here.

The source proves the entropy bound for one endpoint by lengthening
the orbits with odd letters, and then adapts it to an interval of
endpoints. The proof page proves the second and deduces the first.

**Relation to the literature.**
[[../library/applegate_lagarias_1995_density_bounds_1/_index|Applegate and Lagarias (1995), Theorem 1.1, bound the number of n with `T^k(n) = a` between `1.302053^k` and `1.358386^k`, for a prime to 3 and large k]],
by a search of trees to the depth 30. That counts by the number k of
steps. A path with s even steps and o odd ones has `k = s + o`, so the
upper bound has the base `1.358386^(1 + o/s)` for each even step. At
`o = s/2`, the ratio of the lower bound of (c), this is `1.5832`,
against the `1.5814` of (c). It is smaller for fewer odd steps and
larger for more, and it gives no base that is uniform in the ratio.
Clause (c) counts by the even steps alone, whatever the number of odd
ones, for every endpoint and for integers of both signs; its constants
are not computed. The theorem was read in the library's transcription
and is not used in the proof.

**Relation to the corpus.**

- [[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|L13535 (tier 0) states the critical moment (CM) at the horizon `6.528...`, equivalent to the uniform linear floor]].
  The bounds of (e) are at clocks beyond that horizon, at a growing
  tilt, on a part of the endpoints, or at a clock that is a power of
  h. They do not give (CM).
- [[research/g1_tower/mixed_mass_past_bit_length/_index|The page on the mixed mass]]
  shows that past the horizon `6.528...` no bound on every interval
  has a loss below the critical saving. The bounds of (e) hold on the
  first interval and fail on the mirror interval.

**What must not be concluded.**

- **No bound for the whole mixed mass at a fixed tilt and a clock
  proportional to h.**
- **Not the estimate `M(z, L, eps)`, not (CM), and no floor for the
  even steps beyond that of L13534.**
- **No count of the endpoints** that the starts with few even steps
  reach.
- **No value for the growth rate of the fibers**, only the interval
  `[log2(3/2), gamma]`.

**How to verify.** Read the [proof page](_proof.md). Then run the
evidence:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13536_few_even_steps_counts_and_fibers/evidence/main.py
```

## Roadmap

To raise the standing: an independent review of the proof page under
the corpus's rules, section 4 first. To go further: the growth rate of
the fibers between `log2(3/2)` and `gamma`; and a bound for the number
of short intervals of endpoints that the starts of `[0, 2^h)` with few
even steps reach at the clock `7h`, which with (e) would bound the
whole sum at the tilt `8/5`.
[[research/g2_divergence/growth_ceiling_l984/counting_methods|A report on the page of counting methods has a count at that clock with no h in it, at most `(2^136 (s + 1)^2)^s` starts below `2^h` with exactly s even steps, and from it the first sum of (e) at every tilt `h^sigma` with `sigma > 2/7`; a second reader judged that both stand]].
A derivation of them as clauses here is a further step.
