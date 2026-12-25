---
name: theory/spine_potential/L13530_no_long_core_above_half_floor
desc: |
  It is open whether an odd y has a core of at least 16 b(y)
  odd terms with 16 G <= 7 j all above half the bit length of y.
  Nonexistence would give slope 16/7 and L527 by L13529. By L15000
  an exponent below 1/2 in the count by bit length suffices for
  L527 and every slope strictly above 16/7. The proved upper
  exponent is 0.96446, below the 0.96664 limit of separate
  fourth moments. One free block gives a limit near 0.95.
  Independent parities predict no large y. None occurs below 2^40.
tags: []
sources: []
id: L13530
statement: |
  T is the shortcut map on the positive integers: T(x) = x/2 for even x
  and (3x + 1)/2 for odd x. For odd y, y_0 = y, y_1, ... are the odd
  terms of its orbit in order, e_i = v_2(3 y_i + 1), G_i is the number
  of k < i with e_k > 1, and b(y) is the bit length of y. There are no
  odd y >= 1 and integer j >= 16 b(y) such that: the first j odd terms
  of y are consumed before any state of the orbit of y repeats;
  j - i > (9/4)(G_(j-1) - G_i) for every 0 <= i < j;
  16 G_(j-1) <= 7 j; and y_i >= 2^(floor(b(y)/2)) for every 0 <= i < j.
  [map: shortcut T]
status: open
depends_on: []
created: 2026-12-01T15:03:21Z
updated: 2026-12-24T11:12:54Z
---

# theory/spine_potential/L13530_no_long_core_above_half_floor

[[theory/spine_potential/_index|..]]

***

## Significance

In the words of
[[theory/spine_potential/L13529_core_above_floor_slope/_index|L13529]],
the claim says that `D_(1/2)(h) = 0` for every h: no odd y has a core
above the half floor of length `j >= 16 b(y)` with `16 G_(j-1) <= 7 j`.
By clause (a) of L13529 it gives
`O_t(n) <= (16/7) N_t(n) + 32 b(n)` on every orbit before its first
repeat, so the slope `16/7` is admissible, and
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]] follows by
clause (a) of
[[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523]].

The claim concerns one start at a time. It asks that an orbit cannot
keep 16 odd terms per bit of its start, with a surplus over its gaps
on every suffix, without losing half of its bits.

## Known partial results

**The exponent of the count, five figures side by side.** Write
`D(h)` for the number of odd y of h bits with such a core, and take
the upper limit of `log2(1 + D(h)) / h`. The claim says `D(h) = 0`.

| The exponent of `D(h)` | Value | What kind of statement |
|---|---|---|
| Proved, with no hypothesis | at most `0.96446`; at most `0.97518` by an elementary argument | theorems: L13537; clause (d) of L13533 for `0.9654`; clause (b) of L13532 for `0.96928`; and clauses (c) and (b) of L13531 for `0.9739` and `0.97518`; only the last has an effective constant |
| The least that separate fourth moments of chunks can give | `(1 + 2E)/3 = 0.96663...`, with `E = 0.94995...` | the ceiling of the calculation of L13532, in outline on its card; the first row is below it |
| Enough for every slope above `16/7` and L527 | any value below `1/2` | a threshold: clause (b) of L15000; that of clause (b) of L13529 is `21/64 = 0.328125` |
| The least that one block of free parities can give | about `1 - eta = 0.9499...` | the ceiling of the method of one window |
| The model of independent parities | no such y at large size: a cost of about `1.062... h` bits against the h bits of the start | a heuristic |

- **The first row.** A start counted by `D(h)` keeps its first 16h odd
  terms above the floor. So at some new minimum of its orbit the word
  of parities of that minimum has too many odd letters, such words are
  rare, and few starts lie behind one minimum.
  [[theory/spine_potential/L13528_starts_above_floor_counts/_index|L13528, clause (d),]]
  does this with the fixed threshold `3/5` and gets `0.98547...`
  [[theory/spine_potential/L13531_two_parity_windows_half_floor/_index|L13531, clause (b),]]
  tunes the threshold at each stage, to the current height and to the
  initial one, and gets `0.97518`, with an effective constant. Its
  clause (c) reads a second window, longer than the bit length of the
  minimum, and gets `0.9739`; that step uses a published Subspace
  theorem, and its constant is not effective.
  [[theory/spine_potential/L13532_block_energy_half_floor/_index|L13532, clause (b),]]
  keeps the second window, takes the energy of the parity words on
  blocks of 16 letters, starts the last chunk at the bit length and
  trims the others, and gets `0.96928`, again with a constant that is
  not effective.
  [[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533, clause (d),]]
  reads `5/3` of the bit length, cuts the word into many pieces,
  separates them all at once and charges them together through
  projections, with moments of several orders, and gets `0.9654`; its
  constant is not effective either.
  [[theory/spine_potential/L13537_guarded_count_horizon_171/_index|L13537]]
  runs the same estimate at the horizon `171/100`, with the moments of
  blocks of 8, 14 and 16 letters and a finer clock, and gets
  `0.96446`.
- **The row of the ceiling.** In L13532 the second window is paid by
  the additive energy of four chunks, each bounded apart from the
  others. A bound of that form cannot give less than `(1 + 2E)/3`,
  whatever the chunks and the tilts; L13532 is about `0.0026` above
  it. L13533 is about `0.0012` below it, because it keeps what the
  pieces do together.
  [[research/g1_tower/mixed_mass_past_bit_length/_index|A bound for the whole sum over the interval at three bit lengths would give `0.94685...`]].
- **The row of the threshold.** If a slope above `16/7` fails, `D(h)` is at
  least `2^((1/2 - o(1)) h)` along a sequence of h, by
  [[theory/spine_potential/L15000_depth_count_threshold_one_half/_index|L15000, clause (b) (tier 0)]].
  The predecessor count that it uses, of
  [[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795 (tier 0)]],
  has the exponent 1, and the factor `1/2` is the floor. The `21/64`
  of clause (b) of L13529 comes in the same way from the exponent
  `21/32` of the predecessor count of
  [[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_index|L5432]].
- **The row of one block.** The method of one window charges one block: the
  word of parities of one term of the orbit, which is free because
  the terms of one bit length realise every word equally often. A word
  on which the orbit does not descend has more than `1/log2 3` of odd
  letters, and such words are a proportion `2^(-eta q)` of the words of
  length q, with `eta = 1 - H_2(1/log2 3) = 0.05004...`
  [[../library/lagarias_1985_generalizations/_index|Theorem D of Lagarias's 1985 survey is this count]],
  and the survey shows that the proportion is at least
  `2^(-(eta + eps) q)` for large q. So one block cannot save more than
  about `eta h` bits. An argument that reaches below `1 - eta` must
  charge several blocks of one orbit, whose parities are fixed by the
  start and no longer free. This is an assessment of a method, not a
  theorem. The second window of L13531 is the first proved count that
  uses letters which are not free, so this ceiling does not bind it.
  For `D(h)` it gains `0.0013` and stays far above the ceiling. For
  another count, the terms of one orbit below a bound, it does pass
  the same value: clause (d) of L13531 has the exponent `0.94932`,
  against `0.94995...`
- **The row of the model.** Treat the parities of the orbit as independent
  fair bits. To take 16h odd steps while losing at most `h/2` bits the
  orbit takes at most `(16 log2 3 + 1/2) h = 25.859... h` steps, with a
  proportion `0.6187...` of odd ones, and that many steps with that
  proportion cost `1.062... h` bits of probability. The start has h
  bits. So the model expects about `2^(-0.062 h)` such starts of h
  bits, a convergent total: none at large size, by a thin margin, and
  the suffix tests cost more. The same model gives the conjectured
  ceiling of about `17.6` odd terms per bit for an orbit that reaches
  1, which is
  [[../library/lagarias_weiss_1992_stochastic_models/_index|the random-walk model of Lagarias and Weiss]];
  [[research/g1_tower/power_saving_count_l13523/_index|the research page of L13523's count]]
  compares it with a census. The model is a heuristic and proves
  nothing.

**No such y below `2^40`.** A core at y has at most as many terms as
the orbit of y has odd terms before its first 1, when the orbit
reaches 1. The census retained with the research page of L13523's
count covers every odd start below `2^40`, and the largest number of
odd terms per bit in it is `358/26 = 13.76...`, at 63,728,127. So
`D(h) = 0` for `h <= 40`. This is a statement about short orbits. It
says nothing about the claim, which concerns starts with at least 16
odd terms per bit.

**Longest cores found.** On whole shells of 18 to 32 bits, the longest
core above the half floor with `16 G <= 7 j` has between 119 and 328
terms, fewer than 11.2 per bit in each shell. The closest start
reported, of 53 bits, has 683 terms, `12.88...` per bit.
[[research/g1_tower/starts_above_floor_l13528/_index|The research page]]
has the table and says which rows the corpus has recomputed.

**Two routes to a bound that are closed.**
[[theory/spine_potential/L13528_starts_above_floor_counts/_index|L13528]]
shows that no single target, and no single orbit met at any of its
terms, receives more than a power-saving number of the starts that are
still above the floor. So many such starts cannot be produced by
copying one orbit. The research page records the other direction: the
arrivals at one target above the floor, even with a short word
prescribed after the arrival, reach `2^((1/2 - o(1)) h)` in number.
So counting them gives no exponent below `1/2`, and a bound for `D(h)`
has to use the score of the core. With a prescribed stretch of
`h/100` letters the same argument gives a lower exponent of
`0.34926...`. It leaves open whether the count reaches exponent
`1/2` in that case.

## Current standing

Open. Nothing proved excludes one start, and nothing proved brings the
exponent of `D(h)` below `0.96446`. The implication from the claim to
L527 is proved, at tier 0, on the cards of L13529 and L13523. The
partial results above are author-recorded.

A y of the claim cannot have an orbit that reaches 1 with fewer than
`16 b(y)` odd terms. Every start in the confirmed tables of delay
records has fewer; the conjectured ceiling of `17.6` per bit does not
exclude more.

## Roadmap

Either bound the surplus of odd terms over gaps on a stretch that
stays above half the bits of its head, or bring the exponent of
`D(h)` below `1/2`. For the second, the first row of the table
cannot be pushed below about `0.95` by charging one block; how far
the letters beyond the bit length can take it is not known. A search
for a y of the claim is a search for an orbit with at least 16 odd
terms per bit of which the first `16 b(y)` stay above half the bits;
the delay records are the natural candidates, and none is close.

*Reported, not derived here.* A statement that asks less and still
gives L527, `W'(L)`, is on
[[research/g1_tower/starts_above_floor_l13528/_index|the research page on starts above a floor, under "A weaker statement that still gives L527"]].
A second reader judged the reduction behind it right. The form
`W'(L)`, which this claim implies at `L = 16`, was written for that
page and has had no second reader. Nothing is proved toward it.
