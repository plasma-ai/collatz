---
name: theory/g2_divergence/L983_superlogarithmic_even_step_floor
desc: |
  L983 (superlogarithmic even-step floor): on every positive shortcut
  orbit, for every J and eta > 0, every late interval
  (t/(log_2 3 + eta), t] contains at least J starts of maximal odd runs,
  so the number E_t of even steps before time t satisfies
  E_t / log t -> infinity. L823's cluster law applied to an integer
  seed; ineffective. L13534 gives E_t the explicit floor
  (log2 t)^2/400 by another route. Proved; map: T.
tags: []
sources: []
id: L983
statement: |
  Map convention T(n) = n/2 for even n and T(n) = (3n+1)/2 for odd n,
  on the positive integers. Let x_0 >= 1 and x_t = T^t(x_0). Call
  t >= 0 a run start if x_t is odd and either t = 0 or x_(t-1) is even,
  let N(t) be the number of run starts s <= t, and let
  E_t = #{s < t : x_s even} be the number of even steps before time t.
  (i) For every integer J >= 1 and real eta > 0 there is t_0 such that
  for every real t >= t_0 the interval (t/(log_2 3 + eta), t] contains
  at least J run starts.
  (ii) N(t)/log t -> infinity and E_t/log t -> infinity as
  t -> infinity. [map: T]
status: proved
tier: 0
depends_on: [L823]
created: 2026-11-03T00:00:00Z
updated: 2026-12-02T00:15:12Z
---

# theory/g2_divergence/L983_superlogarithmic_even_step_floor

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L983_superlogarithmic_even_step_floor/_proof|_proof]]: The parity word of the first odd point alternates nonempty runs, its
2-adic seed is the starting integer, and L823 with D = 1 bounds every
fixed-cluster ratio by log_2 3; counting disjoint intervals gives the
floor.

[[theory/g2_divergence/L983_superlogarithmic_even_step_floor/evidence/_index|evidence/]]: Exact finite checks of the interfaces of L983's proof: the seed
identity at the first odd point, the run bound behind the alternation,
the floor E_t >= N(t) - 1, and a mutated seed exponent that must fail.
The asymptotic statement rests on the proof and L823.

***

## Significance

The growth-ceiling target
[[theory/g2_divergence/L984_no_odd_density_one_orbit/_index|L984]] asks
whether every positive orbit has `E_t >= delta' t` along all large `t`,
for some `delta' > 0` depending on the orbit (for an absolute `delta'`
in its explicit form). This card proves that `E_t` grows faster than
every multiple of `log t`, with no rate, and part (i) below, on
clusters of runs. It is not the best floor proved for `E_t`.
[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534 (tier 0) proves `E_t >= (log2 t)^2/400` up to a term in the seed, from `2^1000` steps on]],
by an elementary and effective argument that says nothing on clusters.
[[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index|L13501 (tier 0), clause (i), gives every orbit at least about `(ln t)(ln ln t)/530` runs, with explicit constants]],
by counting the fast crossings of the bit height; that floor passes
the elementary one only at times with `ln ln t` above about 1151, and
it says nothing on clusters either.
[[theory/g2_divergence/L13512_uniform_seed_even_step_floor/_index|L13512 proves the floor of this card by another route, with one constant for every seed: E_t >= A log t - C_A (1 + log(n + 2)) for every A]].
It does not give part (i) below. The size bound on single odd runs (a run
starting at value `x` has length at most `log_2(x + 1)`, together with
the trivial ceiling of
[[theory/g2_divergence/L982_growth_exponent_odd_density/_index|L982(i)]])
gives only `E_t >= (1 - o(1)) log t / log(log_2 3)` on an orbit with few
even steps, since each run can then be about `log_2(3/2)` times its start
time. Part (i) says that no fixed number `J` of consecutive runs and gaps
can stretch across a window with ratio above `log_2 3`. On a convergent
orbit both parts are immediate; the content concerns divergent orbits, and
above all the hypothetical density-one orbits of L984, for which the gap
between a floor of order `(log t)^2` and `E_t >= delta' t` is the
open problem.

## Proof and dependencies

The proof in [_proof.md](_proof.md) applies
[[theory/g1_tower/L823_lacunary_run_seed_transcendence/_index|L823]]
(tier 1) to the parity word of the orbit's first odd point. That word
alternates nonempty runs of ones and zeros forever, and its 2-adic seed
`nu(w) = -sum_t w_t 2^t / 3^(O_(t+1))` is the starting value itself, a
rational integer, so L823's bound
`limsup_k r_(k+J)/r_k <= D log_2 3` holds with `D = 1` for every fixed
`J`. Part (i) is that bound read on the time axis, and part (ii) counts
disjoint intervals. L823 rests on the Subspace Theorem through
[[../library/corvaja_zannier_2002_subspace_applications/theorem_4|Corvaja–Zannier
(2002), Theorem 4]], so `t_0` in part (i) is not computable from the
proof: no rate for `E_t / log t -> infinity` follows.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L983_superlogarithmic_even_step_floor/evidence/main.py
```

The driver checks the interfaces the proof uses, on every start below
`2^12` (`2^8` with `--quick`): the seed identity
`x_s = -sum_(t<L) w_t 2^t 3^(-O_(t+1)) mod 2^L` at `L = 128` for the
first odd point `x_s`; the run bound that makes the word alternate forever
(a maximal run of `k` odd steps starting at value `v` has `2^k` dividing
`v + 1`) on the first 400 steps after `s`; and `E_t >= N(t) - 1` for
every `t <= 400`. A mutation must fail: with the exponent `O_(t+1)`
replaced by `O_t`, the seed identity fails on every start. The asymptotic
statement rests on the proof and on L823.

## Current standing

Proved, tier 0: author-recorded by Plasma AI, a short deduction from
L823 at its tier-1 standing; the deduction itself has no independent
review. No formalization is asserted.

## Roadmap

- [x] Superlogarithmic floor for the even-step count of every positive
      orbit, from L823 with `D = 1`
- [ ] Independent fresh-context adversarial verification (tier 1)
- [ ] An effective form of part (i): it needs effective bounds for the
      S-unit approximations that L823 obtains from the Subspace
      Theorem. For part (ii), L13534 and L13501 (i) give explicit
      rates by other routes
- [ ] A floor of the form `E_t >= t^c`, or the linear floor of L984 on a
      density-one orbit; [[research/g2_divergence/growth_ceiling_l984/_index|the
      growth-ceiling attack]] records why fixed-cluster methods stop at
      `omega(log t)`
