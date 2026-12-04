---
name: theory/g2_divergence/L13506_paid_move_game_even_step_floor
desc: |
  A finite game on the positive integers, with a free move x -> 27x/8 and
  a paid move within 44 of 3^b x / 8, reaches the shifted endpoint of
  every orbit with at most as many paid moves as the orbit has even
  steps, plus the number of decimal digits of the seed. So exponential
  growth of the game's maximum gives a linear floor on even steps that
  is uniform in the seed, the explicit form of L984; and that growth is
  equivalent to power decay, at the integers, of one explicit Fourier
  transform. Neither is proved. Exact maxima through seven paid moves.
tags: []
sources: []
id: L13506
statement: |
  T is the shortcut map on the positive integers: T(x) = x/2 for even x
  and T(x) = (3x + 1)/2 for odd x. For n >= 1 and t >= 0, E_t(n) is the
  number of even terms among n, T(n), ..., T^(t-1)(n).
  The game. A state is a positive integer. A free move takes x to 27x/8
  when 8 divides x. A paid move takes x to any positive integer y with
  |8y - 3^b x| <= 44 for some b in {2, 3, 4}. R_k is the set of states
  reached from 1 by a finite sequence of moves of which at most k are
  paid, and M_k is its largest element.
  (a) Every R_k is finite and contains every integer from 1 to 10^k, and
  M_(k+1) >= 10 M_k.
  (b) For every n >= 1 and N >= 0, T^(3N)(n) + 1 lies in R_k with
  k = E_(3N)(n) + ceil(log10(n + 1)).
  (c) If A > 1 and M_k <= A^(k+1) for every k >= 0, then for every
  n >= 1 and t >= 0,
  E_t(n) >= ((t - 2) ln(3/2) - (1 + ceil(log10(n + 1))) ln A) / (ln 3 + ln A).
  If C > 0, D >= 1 and ln M_k <= C (k + 1)^D for every k >= 0, then for
  every n >= 1 and every 0 < delta < 1/D, E_t(n) > t^delta for all large
  t.
  (d) Let b_0, b_1, ... be independent with values 2, 3, 4 and
  probabilities 1/4, 1/2, 1/4, put g(z) = (3 + cos(2 pi z))/4, and for a
  real u put z_0 = u, z_(i+1) = 8 z_i / 3^(b_i) and
  phi(u) = E prod_(i>=0) g(z_i). The following four assertions are
  equivalent: (i) there are C, gamma > 0 with phi(m) <= C m^(-gamma) for
  every integer m >= 1; (ii) there are C, gamma > 0 with
  phi(M_k) <= C M_k^(-gamma) for every k >= 0; (iii) there is A > 1 with
  M_k <= A^(k+1) for every k >= 0; (iv) there are C, gamma > 0 with
  phi(M_(2^r)) <= C M_(2^r)^(-gamma) for every r >= 0. None of the four
  is proved.
  (e) M_0, ..., M_7 are 1, 27, 1458, 531441, 18160335, 704848230,
  80517031587 and 9286060974642. For k = 8, ..., 14, M_k is at least
  2033206935003873, 416859448439691900, 57897821691807866694,
  3118956667413107126283, 228177921466827504565065,
  70009623362344166281288449 and 3189582581688881313151055742. In
  particular (iii) fails for every A <= 70.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L982]
created: 2026-11-30T16:57:06Z
updated: 2026-12-04T02:20:51Z
---

# theory/g2_divergence/L13506_paid_move_game_even_step_floor

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13506_paid_move_game_even_step_floor/_proof|_proof]]: Proof that every orbit endpoint is reachable in a finite game with few
paid moves, that exponential growth of the game's maximum gives a
linear floor on even steps, and that this growth is equivalent to a
power bound for one Fourier transform: the sets, the inclusion, the
floors, the transform, a lower bound from a path, a short path from a
large value, the equivalences, the finite values, and what the proof
does not give.

[[theory/g2_divergence/L13506_paid_move_game_even_step_floor/evidence/_index|evidence/]]: Exact checks for the paid-move game: the reachable sets through six
paid moves and the maximum at seven, walks that reach the stated
values through fourteen, the walk of the inclusion on several thousand
seeds, rigorous enclosures of the transform, both constructions of
the equivalence on data, and controls.

***

## Statement

**The map.** On the positive integers, `T(x) = x/2` for even x and
`T(x) = (3x + 1)/2` for odd x. For a seed `n >= 1`, `E_t(n)` counts the
even terms among `n, T(n), ..., T^(t-1)(n)`: the even steps before
time t.

**The game.** A state is a positive integer.

- A **free move** takes x to `27x/8`, when 8 divides x.
- A **paid move** takes x to any positive integer y with
  `|8y - 3^b x| <= 44` for some b in `{2, 3, 4}`.

`R_k` is the set of states reached from 1 by a finite sequence of moves
of which at most k are paid, and `M_k` is its largest element.

**Claim.**

- **(a), the sets.** Every `R_k` is finite and contains every integer
  from 1 to `10^k`, and `M_(k+1) >= 10 M_k`.
- **(b), the inclusion.** For every `n >= 1` and `N >= 0`, the shifted
  endpoint `T^(3N)(n) + 1` lies in `R_k` with
  `k = E_(3N)(n) + ceil(log10(n + 1))`.
- **(c), the floors.** If `A > 1` and `M_k <= A^(k+1)` for every
  `k >= 0`, then for every `n >= 1` and `t >= 0`, `E_t(n)` is at least
  `((t - 2) ln(3/2) - (1 + ceil(log10(n + 1))) ln A) / (ln 3 + ln A)`.
  If `C > 0`, `D >= 1` and `ln M_k <= C (k + 1)^D` for every `k >= 0`,
  then for every `n >= 1` and every `0 < delta < 1/D`,
  `E_t(n) > t^delta` for all large t.
- **(d), the transform.** Let `b_0, b_1, ...` be independent with values
  2, 3, 4 and probabilities `1/4, 1/2, 1/4`, put
  `g(z) = (3 + cos(2 pi z))/4`, and for a real u put `z_0 = u`,
  `z_(i+1) = 8 z_i / 3^(b_i)` and `phi(u) = E prod_(i>=0) g(z_i)`. The
  following are equivalent:
  (i) there are `C, gamma > 0` with `phi(m) <= C m^(-gamma)` for every
  integer `m >= 1`;
  (ii) there are `C, gamma > 0` with `phi(M_k) <= C M_k^(-gamma)` for
  every `k >= 0`;
  (iii) there is `A > 1` with `M_k <= A^(k+1)` for every `k >= 0`;
  (iv) there are `C, gamma > 0` with
  `phi(M_(2^r)) <= C M_(2^r)^(-gamma)` for every `r >= 0`.
  None of the four is proved.
- **(e), the finite values.** `M_0, ..., M_7` are 1, 27, 1458, 531441,
  18160335, 704848230, 80517031587 and 9286060974642. For
  `k = 8, ..., 14`, `M_k` is at least the value in the table below. In
  particular (iii) fails for every `A <= 70`.

**Standing and dependencies.** Proved, tier 0 (author-recorded). No
independent review is on file, and no Lean declaration covers the
claim. Clauses (a), (b) and (c) are elementary. Clause (d) is an
equivalence between open statements. Clause (e) rests on one finite
computation, which the [evidence program](evidence/main.py) reruns.

**Dependency roles.**
[[theory/g2_divergence/L982_growth_exponent_odd_density/_index|L982 supplies, in its clause (i), the inequality 3^(O_t) (x_0 + 1) <= 2^t (x_t + 1) that turns an upper bound for the endpoint into a lower bound for the even steps]],
in clause (c) only. Nothing else of the corpus is used.

**What it says.** An orbit with few even steps grows almost as fast as
`(3/2)^t`. Clause (b) says that its endpoint is then cheap in the game:
three odd steps are one free move, and each even step is paid for once.
So the endpoint is at most `M_k`, with k the number of even steps plus
the number of decimal digits of the seed. If `M_k` grows only
exponentially in k, an orbit cannot have fewer than a fixed fraction of
even steps: clause (c). The constant does not depend on the seed.

Clause (d) says what exponential growth of `M_k` means. `phi` is the
Fourier transform of a self-similar measure on the line (Remark 5.3 of
the [proof page](_proof.md)), and `M_k <= A^(k+1)` holds exactly when
`phi` decays like a power at the integers. A walk with few paid moves
is a sequence of letters along which the frequency stays near the
integers, so the transform is large there; and a large value of the
transform forces such a sequence.

**Relation to L984.**
[[theory/g2_divergence/L984_no_odd_density_one_orbit/_index|L984, that no orbit has upper odd density one, is open]].
Under (iii), clause (c) gives its explicit form with the density
ceiling `1 - ln(3/2) / (ln 3 + ln A)`. The claim reduces that form to
the growth of one sequence of integers, or to one analytic estimate. It
does not prove either, and so it does not move the proved floor, which
is
[[theory/g2_divergence/L983_superlogarithmic_even_step_floor/_index|L983's: the even steps outgrow every multiple of log t]].
The only upper bound proved here for `M_k` is doubly exponential
(Remark 4.3 of the proof page) and returns a logarithmic floor.
[[theory/g2_divergence/L13512_uniform_seed_even_step_floor/_index|L13512 proves ln ln M_k = o(k), with constants that are not effective, and from it L983's floor with a constant that is uniform in the seed]].
That is still a multiple of `log t`, and (iii) stays open.
[[research/g2_divergence/growth_ceiling_l984/_index|The research page on L984 places this route among the others and says where it stops]].

**What must not be concluded.**

- **Not L984.** Clause (c) is conditional, and clause (d) is an
  equivalence between open statements.
- **No converse.** The explicit form of L984 is not known to give
  (iii). The game has many more walks than there are orbits, since a
  paid move may land on any integer of an interval; (iii) is a statement
  about all of them.
- **Nothing for other seeds or maps.** The inclusion uses a positive
  integer seed and the multiplier `27/8` of three odd steps; the proof
  page's section 10 says where each fails.
- **The values for k from 8 to 14 are lower bounds.** They are ends of
  walks that the program replays. Equality is not claimed.

**The finite values.** `ln M_k / (k + 1)` is rounded to three places.

| k | M_k | ln M_k / (k + 1) |
| ---: | ---: | ---: |
| 0 | 1 | 0.000 |
| 1 | 27 | 1.648 |
| 2 | 1458 | 2.428 |
| 3 | 531441 | 3.296 |
| 4 | 18160335 | 3.343 |
| 5 | 704848230 | 3.396 |
| 6 | 80517031587 | 3.587 |
| 7 | 9286060974642 | 3.732 |
| 8 | at least 2033206935003873 | 3.916 |
| 9 | at least 416859448439691900 | 4.057 |
| 10 | at least 57897821691807866694 | 4.137 |
| 11 | at least 3118956667413107126283 | 4.124 |
| 12 | at least 228177921466827504565065 | 4.137 |
| 13 | at least 70009623362344166281288449 | 4.251 |
| 14 | at least 3189582581688881313151055742 | 4.222 |

The sets `R_0, ..., R_6` have 1, 16, 184, 2097, 24153, 280639 and
3279963 elements. At the fifteen values of the table,
`-ln phi(m) / ln m` is least at `m = M_6`, where it is about 0.1507;
the evidence program encloses `phi` there rigorously. These numbers are
compatible with (iii) and with (i), and decide neither.

**Relation to the corpus.**

- [[theory/models_computation/tao_power_rate/_index|The claims on a power rate for the Syracuse offsets]]
  study the same kind of estimate for another object: exponential
  decay, in the number of ternary digits, of a characteristic function
  that is a mean of a positive product over a random sequence of powers
  of 2 and 3. There the power of 2 is random; here the power of 3 is.
  That line is open at
  [[theory/models_computation/tao_power_rate/L1152_sparse_crossing_budget/_index|L1152]],
  [[theory/models_computation/tao_power_rate/L1162_uniform_odd_core_decay/_index|L1162]]
  and
  [[theory/models_computation/tao_power_rate/L1177_composition_window_balance/_index|L1177]],
  and
  [[theory/models_computation/tao_power_rate/L1164_height_transfer_countermodel/_index|L1164 has a model that obeys the recursion of that line and decays faster than every power of the depth but not exponentially]].
  No claim of that line is used here, and no implication between its
  hypothesis and (i) is known.
- [[theory/g1_tower/L1457_positive_sunit_uniformity_obstruction/_index|L1457 shows that sums of few terms 2^a 3^b can be divisible by a high power of 2, so that a 2-adic inequality for general such sums cannot have a constant linear in the number of terms]].
  A walk of the game is a sum of that shape with an order and bounded
  defects, which the sums of L1457 lack. Assertion (iii) is the
  statement that the order and the bounds restore the linear constant.
  It is open.
- [[theory/g2_divergence/L13515_game_bound_digit_forms/_index|L13515 gives equivalent forms of (iii), and of the polynomial bound of clause (c), in terms of one integer recursion, of the digits of one division, and of 2-adic valuations of polynomials with few terms]].
- [[theory/g2_divergence/L13516_one_ratio_digit_hypothesis/_index|L13516 bounds phi at the shifted endpoint of an orbit from below by the number of even steps, with no game in between, and shows that (i) implies a hypothesis on the single ratio 2/3 that would give a floor of order sqrt(t)]].

**How to verify.** Read the [proof page](_proof.md): clauses (a) to (c)
are its sections 2 to 4, clause (d) its sections 5 to 8, clause (e) its
section 9. Then rerun the evidence from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13506_paid_move_game_even_step_floor/evidence/main.py

The run takes a few seconds. It builds the sets exhaustively, replays
the walks, builds the walk of clause (b) for several thousand seeds,
encloses the transform at the tabulated values, and runs both
constructions of clause (d) on data. The
[evidence page](evidence/_index.md) says what the checks can and cannot
show.

## Roadmap

No mathematical gap is known in the proof as written. The claim stands
at tier 0 until an independent review of this text is filed. What stays
open is the growth of `M_k`: a proof of (iii), a bound
`ln M_k <= C (k + 1)^D`, or a sequence of walks along which
`ln M_k / (k + 1)` is unbounded.

*Reported, not derived here: a ceiling for the exponent of (i).* A
working text states that if (i) holds with an exponent gamma, then
`(1 - a) ln E[3^(b gamma)] + a gamma ln 8 <= a ln 8`, where b is one
letter of clause (d) and `a = 0.22407965...` is the positive root of
`(3/4) E[(3^b/8)^a] = 1`; so `gamma <= 0.15232994...`. No second
reader has checked that argument. A reader of another text reports,
by an argument of the same kind, the ceiling `0.15247...`. The value
about 0.1507 at `M_6`, in the paragraph on the finite values, is close
to both.
