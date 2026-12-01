---
name: theory/spine_potential/L13523_power_saving_run_slope_reduction
desc: |
  A bound of slope at most 7/3 for the odd terms per maximal odd run,
  on every orbit segment without repeat, gives L527; and any power
  saving for the count E_(9/4,32)(H) of exceptional odd starts below
  2^H gives such a bound with slope 23/10, while a slope below
  2.27313... gives the saving back. The count itself is not estimated:
  the power saving is open.
tags: []
sources: []
id: L13523
statement: |
  T is the shortcut map on the positive integers: T(x) = x/2 for even x
  and (3x + 1)/2 for odd x. For n >= 1 and x_s = T^s(n): O_t(n) is the
  number of odd x_s with s < t; N_t(n) is the number of maximal odd
  runs that start before time t; rho(n) is the least t >= 1 with x_t
  among x_0, ..., x_(t-1), and infinity if there is none. A real
  a >= 0 is admissible if there are real Lambda, B_0 with
  O_t(n) <= a N_t(n) + Lambda log2(n + 1) + B_0 for every n >= 1 and
  every finite 0 <= t <= rho(n). For odd y, let y_0 = y, y_1, ... be the
  odd terms of its orbit in order, e_i = v_2(3 y_i + 1), G_i the number
  of k < i with e_k > 1, and b(y) the bit length of y. E_(A,L)(H) is the
  number of odd y < 2^H for which some integer q with
  L b(y) <= q <= L (b(y) + 1) has its first q odd terms consumed before
  any repeat and q - i > A (G_(q-1) - G_i) for every 0 <= i < q. Put
  kappa = 1/(2 - log2 3) and, for real 1 < A < 7/3 and an integer
  L >= 3, a_c(A, L) = A (L - kappa) / (L - kappa - kappa max(A/2 - 1, 0)).
  (a) If some a <= 7/3 is admissible, then L527 holds. (b) If
  E_(A,L)(H) = O(2^((1 - delta) H)) for some delta > 0, then every
  a > a_c(A, L) is admissible. (c) If some a < a_c(A, L) is admissible,
  then E_(A,L)(H) = O(2^((1 - delta) H)) for some delta > 0.
  (d) a_c(9/4, 32) = 2.27313634... < 23/10 < 7/3, so a power saving for
  E_(9/4,32) makes 23/10 admissible and gives L527. (e) For
  2 < A < 7/3, E_(A,2)(H) = O(2^((1 - delta) H)) for some delta > 0,
  with no hypothesis. [map: shortcut T]
status: proved
tier: 0
depends_on: [L118, L13522]
created: 2026-12-01T07:38:08Z
updated: 2026-12-01T07:38:08Z
---

# theory/spine_potential/L13523_power_saving_run_slope_reduction

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13523_power_saving_run_slope_reduction/_proof|_proof]]: Proof of the reduction: the setting and the count, the clock and the
gap count down to a small odd value, the counted incoming paths from
L13522, the record and its true predecessors, the opposite
inequality, the passage from a slope at most 7/3 to L527, the numbers
at A = 9/4 and L = 32, what was checked by program, and what the
argument uses.

[[theory/spine_potential/L13523_power_saving_run_slope_reduction/evidence/_index|evidence/]]: Exact checks for the reduction: the constants of clause (d) in ball
arithmetic, the definition of the count in two forms, the start
63,728,127, a census below 2^17, the inequality of one stretch on
110,123 stretches of real orbits, and the padding and parents of
section 3. The asymptotic statements and the power saving cannot be
tested.

***

## Statement

`T(x) = x/2` for even x and `T(x) = (3x + 1)/2` for odd x, on the
positive integers; `x_s = T^s(n)`.

- `O_t(n)` is the number of odd `x_s` with `s < t`.
- `N_t(n)` is the number of maximal odd runs that start before time t.
- `rho(n)` is the first time at which the orbit repeats a term, and
  infinity if it never does.

**Admissible slopes.** A real `a >= 0` is admissible if there are real
`Lambda` and `B_0` such that, for every `n >= 1` and every finite
`0 <= t <= rho(n)`,

    O_t(n) <= a N_t(n) + Lambda log2(n + 1) + B_0.

**The count.** For odd y, let `y_0 = y, y_1, ...` be the odd terms of
its orbit, `e_i = v_2(3 y_i + 1)`, `G_i` the number of `k < i` with
`e_k > 1`, and `b(y)` the bit length of y. `E_(A,L)(H)` is the number
of odd `y < 2^H` for which some integer q with

    L b(y) <= q <= L (b(y) + 1)

has its first q odd terms consumed before any repeat, and

    q - i > A (G_(q-1) - G_i)    for every 0 <= i < q.

So every suffix of the first q odd terms has more odd terms than A
times its number of gaps. Each y is counted once.

**Claim.** Put `kappa = 1/(2 - log2 3) = 2.40942...`, and for real
`1 < A < 7/3` and an integer `L >= 3`

    a_c(A, L) = A (L - kappa) / (L - kappa - kappa max(A/2 - 1, 0)).

- **(a)** If some `a <= 7/3` is admissible, then
  [[theory/spine_potential/L527_g1_tower_kill/_index|L527]] holds.
- **(b)** If `E_(A,L)(H) = O(2^((1 - delta) H))` for some `delta > 0`,
  then every `a > a_c(A, L)` is admissible.
- **(c)** If some `a < a_c(A, L)` is admissible, then
  `E_(A,L)(H) = O(2^((1 - delta) H))` for some `delta > 0`.
- **(d)** `a_c(9/4, 32) = 2.27313634... < 23/10 < 7/3`. So a power
  saving for `E_(9/4,32)` makes `23/10` admissible and gives L527.
- **(e)** For `2 < A < 7/3`, `E_(A,2)(H) = O(2^((1 - delta) H))` for
  some `delta > 0`, with no hypothesis.

Nothing is asserted at the slope `a_c` itself. The proof is on the
[proof page](_proof.md).

## Standing

Proved, tier 0: author-recorded. No independent review is filed, and no
Lean declaration covers the claim. The power saving of clause (d) is
not proved: the claim is a reduction, and L527 stays open.

**Dependency roles.**

- [[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/_index|L13522 supplies the counted incoming paths]]:
  for an odd target t prime to 3 and `X >= D t`, at least
  `X / (D t^(25/11))` odd starts in `[X/32, X)` reach t, with at most
  `(202/3) log2 v` accelerated steps left at every value v of the path.
  It is used in section 2 of the proof, for clause (b) only. It is at
  tier 0, checked by Lean against an outside development and not in the
  corpus's Lean tree, so clause (b) and clause (d) rest on that check.
- [[theory/g0_cycles/L118_joint_local_blindness/_index|L118, clause (A), supplies the bijection between parity words and residue classes]],
  at tier 0. It is used in section 1 to pass from independent geometric
  letters to the odd starts of one bit length.
- [[theory/spine_potential/L527_g1_tower_kill/_index|L527]] enters only
  through its statement, as the conclusion of clauses (a) and (d).
  Clauses (c) and (e) use neither L13522 nor L527.

**Derived again for this card.**

- Clause (a), in full, in section 5 of the proof page: the scores, the
  successive pd run starts, the inequality of one stretch and its value
  `(Q - 5)/3` at the slope `7/3`.
- The numbers of clause (d): `kappa`, `a_c(9/4, 32)`, the threshold
  `L >= 11` at `A = 9/4`, and the margin at the slope `23/10`.
- Section 2, which now cites L13522 in place of a deduction from the
  preprint's printed proof.
- On real orbits: the definition of the count in two forms, the start
  63,728,127, a census below `2^17`, the padding and the parents of
  section 3.

**Read once and not derived again.** Sections 1, 3 and 4 of the proof
page: the clock down to a small odd value with its exceptional set, the
record and the attachment of its predecessors, and the opposite
inequality.

**On record.** Three readings by one outside model, each in a fresh
session, on 2026-12-01. None is a filed review, so none gives a tier.

- **A short reading at the end of the step** judged what the step
  changed. Its finding: the sufficient condition on the same count went
  from a linear allowance in H to any power saving in `2^H`; the bound
  proved for every orbit did not change.
- **A full adversarial reading** of clauses (b) to (e), charged to
  assume the argument broken. Its verdict was that the implications
  stand. It checked the proof line by line, recomputed the constants,
  ran the argument on five families of controls and found for each the
  line where it fails, and computed the count exactly for every odd
  start below `2^35`: `E_(9/4,32)(35) = 0`. It read section 2 as it
  then stood, deduced from four places of the preprint's printed proof,
  and confirmed that deduction; L13522 has since replaced it. The
  constants it fixed are listed in section 6 of the proof page.
- **An earlier adversarial reading** of clause (a). It confirmed the
  inequality of one stretch after a repair, the split at `A = 1`, and
  the step from a bound on orbits without repeat to L527, and it found
  that a bounded surplus at the slope `7/3` already suffices.

**What it says.** Suppose the slope `23/10` fails. Then some orbit
segments have a surplus of odd terms over runs that no multiple of the
bit length of their start pays for. Take the long final part of such a
segment and one small odd value t at its head. L13522 gives t at least
`2^B / (D t^(25/11))` true predecessors below `2^B`, which is
`2^(B - o(B))` when the bit length of t is `o(B)`, and bounds the steps
left on each incoming path where its values are small. Almost all of those paths
have the generic clock and gap count, so each attaches to the segment
and gives one start counted by `E_(9/4,32)`, after a padding of two
steps that sets the bit length. The count then has exponent one. A
power saving for the count therefore makes the slope `23/10`
admissible.

**The corpus's own route, for comparison.** The corpus has a
predecessor count of its own, with exponent `21/32` in place of one:
[[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_index|L5432 gives at least `2^(-46) (X/b)^(21/32)` predecessors of every fertile odd b, with a clock]].
On it,
[[theory/models_computation/moving_scale_hubs/L5440_polynomial_climber_consumer/_index|L5440 turns a count `o(R^(21/32))` of the starts that climb to a polynomial height into a bound for every orbit]],
and
[[theory/models_computation/moving_scale_hubs/L5448_quantified_record_transfer/_index|L5448 shows that a fixed power saving below `R^(21/32)` is equivalent to a polynomial bound on records]].
That route needs a saving that beats the exponent `21/32`. The present
claim needs any saving at all, because one offending segment receives
`2^(B - o(B))` predecessors. The price is the input: a predecessor
count of full exponent with a clock along the path, which only L13522
supplies. Section 1 of the proof discards `2^((1 - delta) B)` starts,
which a family of exponent `21/32` cannot afford, so L5432 cannot stand
in for L13522 here. The two routes also count different things: starts
that reach a height there, starts with a surplus of odd terms per run
here. If L13522 were withdrawn, clause (a), clause (c), clause (e) and
the corpus's route at `21/32` would all remain.

**Relation to the corpus.**

- [[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453 has the inequality `3d' > 2G` for selected pd run starts]],
  and a conditional passage to L527 from a hypothesis on selected
  chains. Clause (a) is that passage for every started run, with an
  explicit slope, from a bound on orbits without repeat.
- [[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index|L13501, clause (i), gives the best bound of this kind proved for every orbit]]:
  it bounds the bit heights of the run starts, and with them `O_t`,
  subexponentially in the number of runs. No slope is known to be
  admissible.
- [[theory/g2_divergence/L984_no_odd_density_one_orbit/_index|L984 would follow from any admissible slope]]:
  the runs before time t number at most one more than the even terms.

**What must not be concluded.**

- **L527 is not proved.** Clause (d) is conditional on a power saving
  for `E_(9/4,32)`, and no estimate of that count is proved for large
  H.
- **The census is not evidence of the saving.** The count is zero
  below `2^35` at `L = 32`, because no start that small has `32 b(y)`
  odd terms before a repeat. At `L = 13` the census is also zero, and
  a search beyond it found four counted starts.
- **Clause (e) does not feed clause (b).** The saving at `L = 2` is
  outside `L >= 3`.
- **No slope is shown admissible**, and nothing is said at `a_c`.

**How to verify.** Read the [proof page](_proof.md), with
[[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/_index|L13522]]
and its record for section 2. Then rerun the evidence from the
repository root:

    uv run --no-sync python \
      wiki/theory/spine_potential/L13523_power_saving_run_slope_reduction/evidence/main.py

The
[[theory/spine_potential/L13523_power_saving_run_slope_reduction/evidence/_index|evidence]]
checks the constants in ball arithmetic and the items listed above on
real orbits. It does not test the asymptotic statements.

## Roadmap

The open step is the power saving: prove
`E_(9/4,32)(H) <= C 2^((1 - delta) H)` for some fixed `C` and
`delta > 0`, or exhibit, for a sequence of H, more than
`2^((1 - 1/j) H)` counted starts below `2^H`. Any pair `(A, L)` with
`a_c(A, L) < 7/3` serves in place of `(9/4, 32)`; at `A = 9/4` these
are the `L >= 11`. To raise the standing of the reduction itself,
sections 1, 3 and 4 need an independent review under the corpus's
rules, or a formal proof.
