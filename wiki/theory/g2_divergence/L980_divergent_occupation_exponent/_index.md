---
name: theory/g2_divergence/L980_divergent_occupation_exponent
desc: |
  L980 (divergent occupation exponent): a divergent positive shortcut
  orbit has at most C* V^(1-eta*) values at most V, for every V, where
  eta* = 1 - H(log_3 2) = 0.0500444... and C* = 9.0222...; hence at
  most 10 V^(19/20), every L+1 consecutive values reach
  ((L+1)/10)^(20/19), and sum_t 1/x_t < 171. An iterated Garcia-Tal
  collision step with an exact parity-class count; no threshold.
  Proved; map: T.
tags: []
sources: []
id: L980
statement: |
  Map convention T(n) = n/2 for even n and T(n) = (3n+1)/2 for odd n,
  on the positive integers. Let (x_t)_(t>=0) be a divergent positive
  T-orbit (x_(t+1) = T(x_t) and x_t -> infinity) and, for real V > 0,
  put A(V) = #{t >= 0 : x_t <= V}. Put theta = log_3 2,
  H(u) = -u log_2 u - (1-u) log_2(1-u), h = H(theta) = 0.9499555...,
  eta* = 1 - h = 0.0500444..., z = theta/(1-theta) and
  C* = 2 z^2/(1 - 3^(-h)) = 9.0222....
  (a) ONE-STEP RECURSION: for every real V >= 1, with
  N = floor(log_2 V), and every real W > 0,
  A(V) <= A(W) + 2 sum_(0<=O<=N, 3^(O+1)>W) binomial(N, O).
  (b) OCCUPATION BOUND: for every real V > 0,
  A(V) <= C* V^(1-eta*); hence A(V) < 9.03 V^(1-eta*) and, since
  eta* > 1/20, A(V) < 10 V^(19/20). Moreover A(V) = 0 for V < 3.
  (c) WINDOW MAXIMA: for all integers s >= 0 and L >= 0,
  max_(s<=t<=s+L) x_t >= ((L+1)/C*)^(1/(1-eta*)) and
  max_(s<=t<=s+L) x_t > ((L+1)/10)^(20/19); in particular the
  running maximum X_T = max_(0<=t<=T) x_t satisfies
  X_T > ((T+1)/10)^(20/19) for every T >= 0.
  (d) RECIPROCAL SUMS: for every real s > 1 - eta*,
  sum_(t>=0) x_t^(-s) <= s C* 3^(1-eta*-s)/(s-1+eta*); in particular
  sum_(t>=0) 1/x_t < 171.
  Every clause holds for every V, L, T and s, with no threshold. The
  divergence hypothesis is necessary: on the cycle 1 <-> 2,
  #{t : x_t <= 2} is infinite. Nothing here asserts that a divergent
  orbit exists. [map: T]
status: proved
tier: 0
depends_on: []
created: 2026-11-03T00:00:00Z
updated: 2026-12-07T09:02:03Z
---

# theory/g2_divergence/L980_divergent_occupation_exponent

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L980_divergent_occupation_exponent/_proof|_proof]]: The one-step recursion compares the orbit times below V with the times
below W exactly N = floor(log_2 V) steps later and with the parity
classes mod 2^N that fail to descend; an exact class count, a binomial
tail bound and induction over powers of three give the exponent
1 - H(log_3 2) with constant 9.0222....

[[theory/g2_divergence/L980_divergent_occupation_exponent/evidence/_index|evidence/]]: Exact finite checks of L980's lemmas and constants: the parity-class
bijection, the affine cap, the exceptional count of the one-step
recursion, the binomial tail, interval enclosures of eta*, C* and the
reciprocal-sum bound, two mutations that must fail and the
terminal-cycle control. The infinite statement rests on the proof.

***

## Significance

Divergent orbits must be fast: the time a divergent orbit spends at values
at most `V` is at most `C* V^(1-eta*)`, so its running maximum grows at
least like `T^(1/(1-eta*))`, with exponent `20/19` and constant `10` from
time zero. Every constant is explicit and nothing is asymptotic.

Within the corpus this supersedes two quantitative results.
[[theory/spine_potential/L609_lifetime_occupancy_density/_index|L609's
occupancy bootstrap gives exponents from log(200/199)/log(3/2) > 1/81 up to
1/58, each only beyond a class threshold n_K with K between 4078 and 5209,
near (3/2)^K]]; part (b) has about three times the exponent 1/58 and holds
for every `V`. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/garcia_tal_floor_import/_index|Garcia–Tal
floor import's re-derivation of Heppner's constants at (1/20, 199/200)]] gives
the exponent `1/200` for the full count. And
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683's FLOOR, the
convergence of the reciprocal sum]], follows from part (d), which gives the
absolute bound `171` and convergence of every power sum
`sum_t x_t^(-s)` with `s > 1 - eta*`. L980 consumes neither card.

**Nearest literature.**
[[../library/garcia_tal_1999_dossier/_index|Garcia–Tal (1999)]] prove that
every orbit has Banach density zero, through the collision step of their
Proposition 2 and Fundamental Lemma 3, with constants from Heppner's 1978
proposition that are only shown to exist; part (a) is that collision step on
the window `[1, V]`, with an exact class count in place of Heppner's input,
and part (b) iterates it.
[[../library/lagarias_1985_generalizations/_index|Lagarias (1985), display
(2.32)]] bounds by `c x^(1-eta)`, with `eta` printed as `.05004`, only the
elements of a divergent trajectory that lie below all their later iterates, and
part (b) carries the same exponent to every element. `eta*` is exactly the
constant `eta = 1 - H(theta)`, `theta = (log_2 3)^(-1) = log_3 2`, of Lagarias's
Theorem D (2.17)-(2.18), which the library card has claims-checked. The print
ties the `eta` of (2.32) to Theorem D only through Theorem F, whose statement
says that `eta` "is the constant defined in Theorem D", and the card leaves
Theorem F unchecked. The parity-class bijection is
[[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras's Theorem
1.2]]. Theorem 4.2 of [[../library/lagarias_1990_rational_cycles/_index|Lagarias
(1990)]] bounds residue-class multiplicities, `F(n, M) <= 2 n^4 2^((1-alpha) n)`
for `M = 2^(alpha n)` with `alpha <= alpha_c = (1 - H(phi))/(2 - H(phi))`,
`phi = log_3 2`, so its threshold contains the same `H(log_3 2)`; the library
card leaves that theorem unchecked.
[[../library/rozier_2017_lower_bound_hypothesis/hypothesis_2_3|Rozier's Lower
Bound Hypothesis]] is the conjectural statement about parity vectors longer than
`log_2 n` that would carry the exponent further; it implies the 3x+1 conjecture.
No published explicit exponent for the full count was found in a literature
search on 2026-11-03.

## Proof and dependencies

The proof in [_proof.md](_proof.md) uses only the injectivity of a divergent
orbit, Terras's parity-class bijection (reproved there), the affine form of
`T^N` with an explicit cap on its additive term, and a binomial tail bound.
Part (a) charges each time below `V` either to the time `N` steps later, when
the orbit has fallen below `W`, or to its value, which then lies in a parity
class mod `2^N` that fails to descend; part (b) is induction over powers of
three with `W = V/3`. No corpus claim is consumed.

The exponent `eta*` is the limit of this argument: it counts parity classes of
the single length `floor(log_2 V)`, and the near-critical classes number
`V^(h + o(1))`.
[[research/g2_divergence/occupation_exponent_l980/_index|The
occupation-exponent research page]] records that barrier, the multi-window
statement that would pass it, and finite counts supporting it.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L980_divergent_occupation_exponent/evidence/main.py
```

The driver checks the parity-class bijection, the affine cap and its
attainment, the size bound `T^N(n) < 3^(O+1)` and the exceptional count of
part (a) for every length `N <= 17` at `V = 2^N`, `3 * 2^(N-1)` and
`2^(N+1) - 1` on every start up to `V`, the binomial tail of Lemma 3 at
lengths up to `4000`, and interval enclosures of
`eta*`, `C*`, both induction closures and the reciprocal-sum bound. Two
mutations must fail: class multiplicity one in place of two, and `3^O` in place
of `3^(O+1)`. The cycle `1 <-> 2` is the control showing that value
injectivity cannot be dropped. The infinite statement rests on the written
proof.

## Current standing

Proved, tier 0: author-recorded by Plasma AI. No independent review or
formalization is asserted.

## Roadmap

- [x] One-step recursion, occupation exponent `eta*`, window maxima and
      reciprocal sums, all with explicit constants and no threshold
- [ ] Independent fresh-context adversarial verification (tier 1)
- [x] Unconditional non-effective exponent above `eta*`:
      [[theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/_index|L13583
      (tier 0) proves `eta = 727/10000` (`beta = 9273/10000`, window-maximum
      exponent `10000/9273 > 14/13`) via `L13533`]] with a non-effective
      constant, improving `L13531` clause (d) (`beta = 0.94932`)
- [ ] Effective exponent above `eta*` with explicit constants valid at every
      `V >= 1`: [[theory/g2_divergence/L13584_tilt_free_geom_and_l2_energy_bridges/_index|L13584
      (tier 0)]] and
      [[theory/g2_divergence/L13585_two_copy_collision_and_exceptional_set_bridges/_index|L13585
      (tier 0)]] reduce this to tilt-free `Geom(log_2 3)` `L^2`-energy decay,
      phase-free two-copy collision decay, or exceptional-set Fourier decay on
      [[research/g2_divergence/occupation_exponent_l980/_index|the research
      page]]
