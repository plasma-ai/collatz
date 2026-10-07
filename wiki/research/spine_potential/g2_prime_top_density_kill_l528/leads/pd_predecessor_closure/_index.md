---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/pd_predecessor_closure
desc: |
  Open lead: the pd-predecessor closure. Three elementary laws make
  the immediate pd predecessor of every depth-<=V pd time a
  consecutive depth-<=V+1 pd time at distance <= floor((3V+2)/2);
  the bounded-odd-step hypothesis comes free on the closed set,
  without recurrence. Theorem C0: a divergent orbit with infinitely
  many depth-0 pd times has infinite prime support at its coasts
  (2X - 3Y = 1). Constrains the horn's object, does not kill it; the
  residual gap is the bounded-run recurrence. Tier 0.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T11:29:20Z
updated: 2026-10-07T20:55:18Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/pd_predecessor_closure

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/pd_predecessor_closure/evidence/_index|evidence/]]: One exact-arithmetic leg. main.py rebuilds the pd predicate from
L527's definition, then checks the per-step D3 recurrence, Lemma R,
the case split, Lemmas S and P with sharpness witnesses, Lemma C's
three closure properties at V = 0..4, and Lemma H's exact length
law -- over 20,012 orbits, 1,351,813 preperiod times and 799,368
consecutive pd pairs. It also prints the (BRR) quantity the route
avoids. Exits 0 iff RESULT GREEN.

***

**Status: open. Tier 0, author-recorded — lead language throughout;
nothing here is a claim of record; no id is minted.** The mathematics
below is a candidate proof awaiting non-author adversarial audit.

## Setting

[[theory/spine_potential/L527_g1_tower_kill/_index|L527]]'s vocabulary,
verbatim: for a positive shortcut orbit `x_t = T^t(n)` write
`d_t = v_2(x_t + 1)` and `D3(x_t) = max_{k >= 0} (3 d_{t+k} − 2k)`
(attained), and call `t` **pd** iff `D3(x_t) = 3 d_t`. Write
`A_V = {t pd : d_t <= V}`.
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]] asserts
that no divergent positive orbit has any `A_V` infinite; the
hypothesis side below is exactly the object L528 says cannot exist.

Two corpus facts are consumed, each one line from the definition and
each already recorded: the per-step recurrence
`D3(x) = max(3 v_2(x+1), D3(Tx) − 2)`
([[theory/wall/wallb/d1/L241_prepayment_ledger/_index|L241]] (W2i)), and
`D3 >= 3 d >= 0`.

## Statement

**LEMMA S (pd spacing).** If `t < t'` are consecutive pd times then
`2(t' − t) <= 3 d_{t'} + 2`. Sharp.

**LEMMA R (backward propagation).** If `j` and `j−1` lie in the same
maximal odd run and `j` is pd, so is `j−1`.

**LEMMA P (predecessor depth).** For consecutive pd times `t < t'`,
`d_t <= d_{t'} + 1`. Sharp, with equality on about half of all
consecutive pairs.

**LEMMA C (predecessor closure).** Fix `V >= 0`; put `M = floor((3V+2)/2)`.
Every `t' ∈ A_V` preceded by at least one pd time — all of `A_V` except at
most the orbit's first pd time, which can be positive and can lie in `A_V` —
has its immediate pd predecessor `u` in
`A_{V+1}`, consecutive to `t'` **inside** `A_{V+1}`, with `t' − u <= M`.
If the orbit is divergent and `A_V` is infinite, infinitely many of
those intervals `[u, t')` carry at least one odd step.

**THEOREM C0 (candidate proof).** A divergent positive `T`-orbit with
infinitely many depth-0 pd times has infinitely many primes dividing
the values at `B_0` — its depth-0 pd times together with their
immediate pd predecessors, each of depth `<= 1`.

**THEOREM C (candidate proof, conditional).** Write
`B_V = A_V ∪ {u : u is the immediate pd predecessor of some t ∈ A_V}`,
so `B_V ⊆ A_{V+1}` by Lemma C. If a divergent positive `T`-orbit has
`A_V` infinite for some `V >= 0`, the values at `B_V` have infinite
prime support — a fortiori so do the values at its pd times of depth
`<= V+1`. Conditional on the fixed-`k` selected-checkpoint S-unit
lemma (a candidate proof, recorded with its evidence at
[[research/g2_divergence/exact_factorization_l393/leads/wave_minima_sunit_count/_index|wave_minima_sunit_count]]:
`S`-smooth values at a cofinal
checkpoint sequence, with infinitely many consecutive intervals
carrying between 1 and `M` odd steps, are impossible on a divergent
orbit).

The `B_V` form is the sharp one and costs nothing: every pair the
proof uses is a pair of consecutive elements **of `B_V`**, since no pd
time at all separates `u` from its `t'`. The price of the closure is
therefore not a depth level of extra checkpoints but one attached
point per checkpoint — at `V = 0`, each coast together with the single
step before it.

**COROLLARY F (fresh primes).** Under either theorem's hypothesis,
infinitely many of those checkpoint values introduce a prime dividing
no earlier one — the argument consumes only a tail, so a stabilized
support would be a finite `S` on that tail.

**COROLLARY N (census).** In Theorem C0's setting the odd-step
predecessor pairs `(x_{t'}, x_{t'−1})` are distinct solutions of the one
two-variable S-unit equation `2X − 3Y = 1`, so among
the first `N` of them the support size obeys
`s_N >= (ln N / 12^6 − 1)/2`. Vacuous at any conceivable `N`, as every
ESS-lineage census on this ladder is; recorded for the shape, which an
effective input would replace.

## Mechanism

**Lemma S.** For `t < u < t'`, `u` is not pd, so `D3(x_u) > 3 d_u` and
the recurrence gives `D3(x_u) = D3(x_{u+1}) − 2`; iterating to `t'`,
`D3(x_u) = 3 d_{t'} − 2(t' − u)`. At `u = t+1`, `D3 >= 0` gives the
bound; `t' = t+1` is trivial. Sharpness: `n = 27` has consecutive pd
times `44 < 45` with `d_{45} = 0`.

**Lemma R.** Inside a run `d_{j−1} = d_j + 1`, so
`D3(x_{j−1}) = max(3 d_j + 3, D3(x_j) − 2) = 3 d_j + 3 = 3 d_{j−1}`.

**Case split.** For consecutive pd `t < t'` with `d_t >= 1`, either
`t' = t+1` or `t' >= t + d_t`: the interior positions
`t+1, …, t+d_t−1` lie in the run started at `t`, and if any were pd,
Lemma R would walk pd back to `t+1`.

**Lemma P.** `d_t = 0` is trivial; `t' = t+1` with `d_t >= 1` gives
`d_{t'} = d_t − 1` (one odd step halves `x+1`'s 2-part), the equality
case. Otherwise `t' >= t + d_t`; for `d_t >= 2`, `d_{t+1} = d_t − 1`
and `D3(x_{t+1}) = 3 d_{t'} − 2(t' − t − 1) >= 3 d_{t+1}`, so
`3 d_{t'} >= 3 d_t − 3 + 2(d_t − 1) = 5 d_t − 5`, i.e.
`d_t <= (3 d_{t'} + 5)/5 <= d_{t'} + 1`.

**Lemma C.** Membership and distance are Lemmas P and S at
`d_{t'} <= V`. Consecutiveness inside `A_{V+1}` is free: no pd time
whatever lies between `u` and `t'`. For the odd-step clause, an
odd-step-free interval consists of halvings, so `x_u` is even,
`d_u = 0`, `u ∈ A_V`, and `x_u > x_{t'}`; iterating backward inside
`A_V` from any late `t'` terminates below any fixed time `T_0` and
bounds `x_{t'}` by `max{x_s : s <= T_0}`, which
[[theory/wall/foundations/L29_divergence_dichotomy/_index|L29(i)]]'s
`x_t → ∞` allows for only finitely many `t'`.

**Theorem C0.** At `V = 0`: `M = 1`, so the predecessor is `u = t'−1`
with `d_u <= 1`, and infinitely many of those single steps are odd
steps — whence `x_u` odd, `v_2(x_u+1) = 1`, and `2 x_{t'} = 3 x_u + 1`.
If every `B_0` value has its primes in a finite `S`, these
pairs `(x_{t'}, x_u)` solve `2X − 3Y = 1` inside `<S>^2`. Two
variables, so nondegeneracy is automatic;
[[theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611]] at `n = 2`,
rank `2|S|`, bounds the solutions by `exp(12^6(2|S|+1))`, and L29(i)
makes the orbit's values distinct, so only finitely many such `u`
exist — contradiction. The finiteness input is the classical
two-variable S-unit theorem; L611 only supplies the count.

**Theorem C.** Same closure, with the fixed-`k` lemma consuming the
`M`-bounded consecutive intervals of `B_V` in place of the explicit
`k = 1` equation.

## Positioning

Implication direction: **weaker-but-informative**, feeding the L528
horn. It constrains the hypothetical divergent bounded-depth object —
such an object must keep introducing primes at its own shallow
checkpoints — and it does **not** kill the horn: killing it this way
would need the opposite implication (bounded-depth pd values forced to
finite support), which is not in hand.

What the closure buys, stated against the alternative: the direct
route through the same S-unit lemma needs a recurrence hypothesis —
infinitely many consecutive `A_V` intervals of bounded odd-run count —
for which no proof exists, and against which the many-run word family
`000 11 0^{g_1} 11 … 11 00` (`g_i ∈ {1,2}`) of
[[research/g2_divergence/exact_factorization_l393/leads/wave_minima_sunit_count/_index|wave_minima_sunit_count]],
each finite member completed to a convergent orbit by
[[theory/g2_divergence/div/L582_finite_word_convergent_completion/_index|L582]],
is an explicit word-level obstruction: bounded depth and pd status do not
locally bound the run count between consecutive depth-0 pd checkpoints. On
the evidence battery that run count reaches 31 at `V = 0`, against `M = 1`
for the closure route. The closure removes the hypothesis rather than
proving it.

Residual gap, exact and sharp: the conclusion is about `B_V`, the
hypothesis about `A_V`, and `A_V ⊆ B_V` runs the wrong way, so the
`A_V`-only statement stays open. Lemma P's equality case shows no
sharper predecessor bound can shrink `B_V` — a depth-`(V+1)` pd time
genuinely can be the immediate predecessor of a depth-`V` one. Within
this machinery the residue is *exactly* the bounded-run recurrence at
level `V`: the same-threshold statement needs two `A_V` checkpoints at
bounded separation infinitely often, which is what that recurrence
asserts and what the many-run family blocks locally. The closure does
not weaken the recurrence; it makes the inflated statement not need
it.

A structural by-product, since it re-prices (BRR): depths grow by at
most 1 per pd step walked backward, so a selected interval of length
`E` carries at least `c·sqrt(E)` intermediate pd times of steadily
growing depth. A (BRR) counterexample must be paved that way.

**LEMMA H (rigidity of odd-free returns; unconditional).** If
consecutive elements `u < t'` of `A_V` have no odd step in `[u, t')`,
then no pd time at all separates them, `x_u = 2^{t'−u} x_{t'}`, and
`t' − u = max(1, ceil(3 d_{t'} / 2))` **exactly**. The interval is all
halvings, so every position `i` back from `t'` has depth 0 and, by the
per-step recurrence, `D3 = max(0, 3 d_{t'} − 2i)`; such a position is
pd — hence in `A_0 ⊆ A_V`, breaking consecutiveness — iff
`2i >= 3 d_{t'}`, while `u` itself being pd forces `2(t'−u) >= 3 d_{t'}`
from the other side; the two thresholds pin the length.

**Excursion flight (conditional on the fixed-`k` lemma, like Theorem
C).** Suppose `A_V` is infinite on a divergent orbit and the values on
`A_V` have finite prime support. A consecutive `A_V` pair at
pd-distance `j` has, by Lemma S applied hop by hop under the iterated
predecessor bound (depth `<= V + i` at `i` hops back), interval length
at most `sum_{i=1..j} (3(V+i−1)+2)/2`; so for fixed `J` the
odd-carrying pairs at pd-distance `<= J` carry between 1 and a fixed
bound of odd steps, and `A_V` itself is a lawful selected sequence —
the fixed-`k` lemma leaves only finitely many of them. Odd-carrying
pairs recur regardless: were some tail of consecutive `A_V` intervals
all odd-free, those intervals would tile a tail of the time axis and
the orbit would halve strictly downward forever. Hence, under the
finite-support hypothesis, **the pd-distances of the odd-carrying
returns tend to infinity, and every bounded return is a rigid Lemma-H
halving hop** — on which the endpoint relation `x_u = 2^{t'−u} x_{t'}`
is homogeneous, the `+1` never enters, and S-unit counting is
constitutionally blind. This is the same residue as the bounded-run
recurrence read on the pd clock instead of the run clock: the
run-clock reading (via the fixed-run form of the same lemma) makes the
odd-run counts of those returns tend to infinity as well.

Read forwards, Lemma P says `D_{i+1} >= D_i − 1` along the pd depth
sequence: the checkpoint depth can jump up by any amount but falls
only one step at a time. Hence a pd descent from depth `>= D` to depth
`<= V` passes through every intermediate depth; the set of depths
occurring infinitely often along pd times is an interval of integers;
and a descent from `D` to `V` costs at least `D − V` pd steps; a
minimal one — one depth level per pd step — spans, by Lemma S, at most
`sum_{d=V}^{D−1} (3d+2)/2 = O(D^2)` time steps (a non-minimal descent
can rise first and take arbitrarily long). Unconditional, and consumed
nowhere above — recorded because the (G1) tower program reads exactly
this object.

Adjacent corpus rows this must be diffed against before any promotion:
[[theory/wall/wallb/d1/L296_recert_quantum/_index|L296]] RC0(a) (the pd cone
`3 v(x_{p+k}) <= 3 v(x_p) + 2k`) and RC0(b) (the complementary *lower*
bound `2g >= 3(v(x_{p'}) − v(x_p))`); L241 (OL0)(c)/(OL1); and the
anchor-form relation `3 δ_{i+1} = Q_i + 2 τ_i <= 5 δ_i + 2 τ_i` on
L427/L592's moving-threshold route (different variables — anchors and
clearances, not times and depths). A targeted sweep of `wiki/` found
neither Lemma S's upper bound, nor Lemma P, nor any predecessor-closure
construction; the corpus label sweep is owed.

## Scope fence

Ineffective on the S-unit side (no bound on the finite prefix, no
onset index, no location). Twin-blind at the counting step: the
`3n−1` lane replaces `2X − 3Y = 1` by `2X − 3Y = −1` and the count is
coefficient-uniform, so any plus-only force must enter elsewhere; the
twin's exact cycles from 5 and 17 are bounded-depth finite-support
controls that evade the divergence hypothesis, not counterexamples.
Ghost-immune: [[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]]'s
ghost points carry no integer value, no factorization and no
`v_2(x+1)` clock, so the instrument cannot be interpreted there.
Divergence is consumed in exactly two places, both named: L29(i)'s
`x_t → ∞` in Lemma C's odd-step clause, and L29(i)'s visit-once in the
injection. Lemmas S, R, P and the first three clauses of C are
unconditional — they hold on every positive orbit.

## Evidence

[evidence/main.py](evidence/main.py) re-derives the pd predicate from
the definition and checks, over 20,012 orbits and 1,351,813 preperiod
times: the per-step recurrence; Lemma R on 340,840 in-run pairs; the
case split on all 799,368 consecutive pd pairs (510,382 at `t' = t+1`,
288,986 at `t' >= t + d_t`); Lemma S with a slack-0 witness (`n = 27`,
`t = 44 → 45`) proving the constant sharp; Lemma P with 398,098
equality cases, proving `V+1` sharp; Lemma C's three properties at
`V = 0..4`; and Lemma H's three clauses — pd-distance 1, the exact
power-of-two value relation, and the exact length — on 902,053
odd-free consecutive `A_V` pairs, with the iterated depth bound and
summed spacing bound on 1,871,518 odd-carrying pairs.
Every test orbit is convergent, so the legs test the
unconditional lemmas and not the divergence-consuming steps — those
are argument, not evidence, and the leg says so.

## What would sharpen this

- [ ] The non-author adversarial audit; Lemma C's odd-step clause and
      the `B_V`-consecutiveness step are the two to attack.
- [ ] The `A_V`-only statement: the residue is the bounded-run
      recurrence at level `V`, nothing less and nothing more.
- [ ] The fixed-`k` lemma Theorem C rides on is recorded at candidate
      rung on the `wave_minima_sunit_count` lead; a non-author audit
      (or a refutation) settles Theorem C's standing at every `V > 0`.
- [ ] A literature pass on `2X − 3Y = 1` in smooth integers restricted
      to an orbit — the classical S-unit input is standard; the orbit
      restriction is what would have to be new.
