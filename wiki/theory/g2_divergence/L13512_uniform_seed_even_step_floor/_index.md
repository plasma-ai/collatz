---
name: theory/g2_divergence/L13512_uniform_seed_even_step_floor
desc: |
  On every positive shortcut orbit the even steps before time t exceed
  every multiple of ln t, up to a constant times the logarithm of the
  seed: for every A > 0, E_t(n) >= A ln t - C_A (1 + ln(n + 2)) for all
  n >= 1 and t >= 2. The floor of L983 with a constant that is uniform
  in the seed. It comes from a bound for the paid-move game of L13506:
  ln ln M_k = o(k). The constants are not effective, and L984 stays
  open.
tags: []
sources: []
id: L13512
statement: |
  T is the shortcut map on the positive integers: T(x) = x/2 for even x
  and T(x) = (3x + 1)/2 for odd x. For n >= 1 and t >= 0, E_t(n) is the
  number of even terms among n, T(n), ..., T^(t-1)(n). M_k is the
  maximum of the game of L13506: a state is a positive integer, a free
  move takes x to 27x/8 when 8 divides x, a paid move takes x to any
  positive integer y with |8y - 3^b x| <= 44 for some b in {2, 3, 4},
  and M_k is the largest state reached from 1 by a finite sequence of
  moves of which at most k are paid. Each constant below exists and is
  not effective.
  (a) For every alpha > 0 there is B_alpha such that
  ln(2 + M_k) <= B_alpha e^(alpha k) for every k >= 0.
  (b) For every A > 0 there is C_A such that
  E_t(n) >= A ln t - C_A (1 + ln(n + 2)) for all integers n >= 1 and
  t >= 2.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13511, L13506, L982]
created: 2026-11-30T21:33:00Z
updated: 2026-12-02T00:15:12Z
---

# theory/g2_divergence/L13512_uniform_seed_even_step_floor

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13512_uniform_seed_even_step_floor/_proof|_proof]]: Proof that the maximum of the paid-move game of L13506 has
ln ln M_k = o(k), and that the even steps of every positive orbit
exceed every multiple of ln t up to a constant times the logarithm of
the seed: the game as a family of chains, the bound for its maximum
from the chain lemma of L13511, the floor, and what the proof does
not give.

[[theory/g2_divergence/L13512_uniform_seed_even_step_floor/evidence/_index|evidence/]]: Exact checks of the interfaces of the proof: the moves of the game as
steps of a chain, the reachable sets through five paid moves, the walk
of L13506 (b) as a chain with few defects, the growth inequality of
L982 (i), the seed 2^t - 1, and the seed -1. No computation can test
the constants.

***

## Statement

**The map.** On the positive integers, `T(x) = x/2` for even x and
`T(x) = (3x + 1)/2` for odd x. For a seed `n >= 1`, `E_t(n)` counts the
even terms among `n, T(n), ..., T^(t-1)(n)`: the even steps before
time t.

**The game**, as in
[[theory/g2_divergence/L13506_paid_move_game_even_step_floor/_index|L13506]].
A state is a positive integer. A free move takes x to `27x/8`, when 8
divides x. A paid move takes x to any positive integer y with
`|8y - 3^b x| <= 44` for some b in `{2, 3, 4}`. `M_k` is the largest
state reached from 1 by a finite sequence of moves of which at most k
are paid.

**Claim.** Each constant below exists and is not effective.

- **(a), the maximum of the game.** For every `alpha > 0` there is
  `B_alpha` such that `ln(2 + M_k) <= B_alpha e^(alpha k)` for every
  `k >= 0`. So `ln ln M_k = o(k)`.
- **(b), the floor.** For every `A > 0` there is `C_A` such that
  `E_t(n) >= A ln t - C_A (1 + ln(n + 2))` for all integers `n >= 1`
  and `t >= 2`.

**Standing and dependencies.** Proved, tier 0 (author-recorded). No
independent review is filed, and no Lean declaration covers the claim.
The three claims it uses also stand at tier 0, so its standing cannot
exceed theirs.

**Dependency roles.**

- [[theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/_index|L13511 supplies, in its clause (b), the bound for the end of a chain with k non-zero defects]].
  It is used with the denominator 8, the numerators 9, 27 and 81, and
  the defect bound 44, and it is the source of the ineffective
  constants.
- [[theory/g2_divergence/L13506_paid_move_game_even_step_floor/_index|L13506 supplies the game, the finiteness of its reachable sets in clause (a), and in clause (b) the inclusion: the shifted endpoint of an orbit after 3N steps is reached with at most as many paid moves as the orbit has even steps, plus the number of decimal digits of the seed]].
- [[theory/g2_divergence/L982_growth_exponent_odd_density/_index|L982 supplies, in its clause (i), the inequality 3^(O_t) (x_0 + 1) <= 2^t (x_t + 1) that turns an upper bound for the endpoint into a lower bound for the even steps]].

**On record.** Two readings of the whole argument, both made on
2026-11-30 and both accepting clause (b) as stated here; clause (a) is
a step of its proof that both passed.

- An adversarial reading by gpt-6.2-astra, the model that wrote the
  proof, in a fresh session.
- An independent reading by another model, Claude Fable 5.2, which
  reached its verdict before it read the first. It derived L13506 (b)
  and L982 (i) again by hand and rebuilt the walk of L13506 (b) in a
  program of its own.

Neither reading is a filed review, so they give no tier.

**What it says.** An orbit with few even steps grows almost like
`(3/2)^t`, and L13506 shows that its endpoint is then cheap in the
game: at most `M_k`, with k the number of even steps plus the number of
decimal digits of the seed. A walk of the game is a chain of L13511,
and L13511 says that k paid moves raise `ln ln` of the state by at most
`alpha k`, for every `alpha > 0`. So an orbit that has reached time t
has made more than `A ln t` even steps, for every A, up to a constant
and a term in the seed.

The term in the seed is needed. The seed `2^t - 1` makes t odd steps
before its first even one.

**Relation to the corpus.**

- [[theory/g2_divergence/L983_superlogarithmic_even_step_floor/_index|L983 proves, for each orbit, that the even steps outgrow every multiple of log t]],
  with a threshold that depends on the orbit in a way the proof does
  not control. Clause (b) gives that limit again, by another route, and
  makes the dependence on the seed explicit: one constant `C_A` serves
  every seed. It does not give L983 (i) or L983's statement on run
  starts.
- [[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534 (tier 0) gives orbits the best floor proved]]:
  `E_t(n) >= (log2 t)^2/800 - (1000 + log2(2 + b(n)))^2/400 - 1/100`
  for every seed and time, with every constant explicit. It concerns
  orbits and says nothing about the game, so clause (a) is not implied
  by it.
- [[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index|L13501 (tier 0), clause (i), also gives orbits a better floor than clause (b)]]:
  an orbit with at least half of its first t steps odd has at least
  about `(ln t)(ln ln t)/530` even steps before time t, with explicit
  constants, and the seed enters only through `ln ln n`. That rate is
  above `A ln t` for every A, at times with `ln ln t` above about
  `530 A`. So clause (b) is not the best floor proved for orbits.
  Clause (a) is not implied by L13501: it bounds every walk of the
  game, and L13501 concerns orbits.
- [[theory/g2_divergence/L984_no_odd_density_one_orbit/_index|L984, that no orbit has upper odd density one, stays open]].
  Its explicit form asks for a linear floor. Clause (b) is a
  logarithmic one, with every coefficient.
- [[theory/g2_divergence/L13506_paid_move_game_even_step_floor/_index|L13506 (d)]]
  shows that exponential growth of `M_k` is equivalent to power decay
  of one Fourier transform at the integers. Clause (a) is the first
  bound for `M_k` below the doubly exponential one of that claim's
  proof page. It is far from exponential growth.

**What must not be concluded.**

- **Not L984,** and no bound on the density of odd steps.
- **Not `M_k <= A^(k+1)`.** Assertion (iii) of L13506 (d) stays open.
- **No power of t.** The floor is `A ln t` for every A, not `t^c`.
- **No effective constant.** Nothing can be computed from clause (a)
  or (b) for a given seed and time.
- **Nothing for seeds that are not positive integers.**

**How to verify.** Read the [proof page](_proof.md), which is short,
together with the statements of the three claims it uses. Then rerun
the evidence from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13512_uniform_seed_even_step_floor/evidence/main.py

The run takes a few seconds. It checks the interfaces between the
three claims on data: that every move of the game is a step of a chain,
that the walk of L13506 (b) is a chain with at most as many non-zero
defects as the orbit has even steps, and the inequality of L982 (i).
The [evidence page](evidence/_index.md) says what the checks can and
cannot show.

## Roadmap

No mathematical gap is known in the proof as written. The claim stands
at tier 0 until an independent review of the proof page, read together
with L13511's, is filed. What stays open:

- an effective form of either clause;
- a bound `ln M_k <= C (k + 1)^D`, which would give a floor `t^c`;
- `M_k <= A^(k+1)`, which would give the explicit form of L984.
