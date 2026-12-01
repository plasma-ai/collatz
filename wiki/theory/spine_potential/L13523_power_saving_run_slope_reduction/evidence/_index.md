---
name: theory/spine_potential/L13523_power_saving_run_slope_reduction/evidence
desc: |
  Exact checks for the reduction: the constants of clause (d) in ball
  arithmetic, the definition of the count in two forms, the start
  63,728,127, a census below 2^17, the inequality of one stretch on
  110,123 stretches of real orbits, and the padding and parents of
  section 3. The asymptotic statements and the power saving cannot be
  tested.
tags: []
sources: []
created: 2026-12-01T07:38:08Z
updated: 2026-12-01T09:38:07Z
---

# theory/spine_potential/L13523_power_saving_run_slope_reduction/evidence

[[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|..]]

[[theory/spine_potential/L13523_power_saving_run_slope_reduction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/spine_potential/L13523_power_saving_run_slope_reduction/evidence/main.py

Exit status 0 means every check passed. The constants are computed in
ball arithmetic at 200 bits; everything else is exact, in integers and
rationals. With `--quick` the ranges are smaller and the census stops
at `2^13`.

**What the run checks.**

1. **The constants of clause (d).** `kappa = 2.409420839653...`,
   `a_c(9/4, 32) = 2.273136341992... < 23/10`; `a_c(9/4, L) < 7/3`
   exactly for `L >= 11`, for every L up to 200; `(7/6) kappa < 3`; and
   at the slope `23/10` the margin `0.342095855...` of section 3.
2. **The definition of the count, two ways.** On 113,626 endpoints of
   the odd starts below 4,000, at `A = 9/4` and `A = 2`: the test in
   the form "`q - A G_(q-1)` exceeds every `i - A G_i`" agrees with a
   direct count, on the orbit, of the odd terms and gaps of every
   suffix.
3. **The start 63,728,127.** It has 26 bits and 358 odd terms before a
   repeat; the largest q passing every suffix test at `A = 9/4` is 322;
   it is counted at `L = 11` and `L = 12` and not at `L = 10`, 13 or
   32. These agree with the figures of the full reading named on the
   card, which this program does not use.
4. **A census below `2^17`.** At `A = 9/4` no start is counted at
   `L = 10`, 11, 12, 13 or 32; 9,273 are counted at `L = 2` and 6,605
   at `L = 3`; the largest ratio of odd terms to bit length is `42/5`,
   at the start 27.
5. **Section 5 of the proof page.** For every start below 3,000, at
   every pd run start whose exit is not pd, 110,123 stretches in all:
   the first maximizer of the score after the exit is a pd run start;
   `Q = 3d' - 2G > 0`; the pd time of least depth in the run has depth
   `ceil(Q/5)`; `G >= o + r + 1 >= 2r + 1`; and `O - A N` grows by at
   least `d' - A - (A - 1)(G - 1)/2` at five slopes, which at `7/3` is
   `(Q - 5)/3`.
6. **The padding and the parents of section 3.** 19,000 pads: for odd
   v prime to 3 below 3,000 and each h from `b(v) + 12` to
   `b(v) + 30`, an odd u of exactly h bits with `S(S(u)) = v`, of the
   stated form; and two parents prime to 3 within 12 more bits for
   every such v.

7. **The Lean file of clause (a).** The nine definitions that
   `assets/Slope.lean` copies from the corpus's Lean tree are the same
   text as in the tree, and the file has no `sorry`. The run compares
   text; it does not run Lean.

## A Lean check of clause (a)

[`assets/Slope.lean`](assets/Slope.lean) proves that an admissible
slope at most `7/3` gives the corpus's formal statement of L527.
[`assets/slope_output.txt`](assets/slope_output.txt) is Lean's output:

    @Reduction.l527_of_admissible :
      ∀ {a : ℝ}, a ≤ 7 / 3 → Reduction.Admissible a → Collatz.L527.statement
    'Reduction.l527_of_admissible' depends on axioms:
      [propext, Classical.choice, Quot.sound]

It was compiled on 2026-12-01 at 08:01 UTC, with
`leanprover/lean4:v4.35.0-rc2` and Mathlib at the revision named on the
[[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/evidence/_index|evidence page of L13522]],
without network and with writes confined to the build folder. The file
imports Mathlib only. To replay it, run `lake env lean` on the file in
any project that has that Mathlib. It is an author check outside the
accepted Lean import closure: not an independent audit of the statement,
not an accepted kernel landing, and not tier 2.

**The first part of the file is the corpus's own text**, copied
verbatim: the shortcut map with its two unfolding lemmas, the definition
of a divergent orbit, and the whole statement file of L527 with its
lemmas. Check 7 holds the nine definitions to the tree.

**The hypothesis, as the file states it.**

    noncomputable def oddCount (n t : ℕ) : ℕ :=
      Set.ncard {s : ℕ | s < t ∧ Odd (collatzT^[s] n)}

    def IsRunStart (n s : ℕ) : Prop :=
      Odd (collatzT^[s] n) ∧ (s = 0 ∨ ¬ Odd (collatzT^[s - 1] n))

    noncomputable def runCount (n t : ℕ) : ℕ :=
      Set.ncard {s : ℕ | s < t ∧ IsRunStart n s}

    def NoRepeatBefore (n t : ℕ) : Prop :=
      Set.InjOn (fun s => collatzT^[s] n) (Set.Iio t)

    def Admissible (a : ℝ) : Prop :=
      ∃ Λ B : ℝ, ∀ n : ℕ, 1 ≤ n → ∀ t : ℕ, NoRepeatBefore n t →
        (oddCount n t : ℝ) ≤ a * runCount n t + Λ * Real.logb 2 (n + 1) + B

`oddCount n t` is `O_t(n)`, `runCount n t` is `N_t(n)`, and
`NoRepeatBefore n t` says that `x_0, ..., x_(t-1)` are distinct, which
is `t <= rho(n)`.

**The route of the Lean proof** is shorter than section 5 of the proof
page and builds no sequence of pd run starts. Write
`phi(t) = 3 O_t - 7 N_t`. The potential `phi(t) + 2t` moves by 2 at an
even time, by -2 at a run start and by 5 at any other odd time. From a
late exit e, the time before it is odd with depth 1, so by H1 it is not
pd, so some later score exceeds the score at e by at least 6. A
maximizer of the score from e on is a run start, and from e to the end
of its run `phi` grows by at least `6 - 5 = 1`. Induction on the number
of exits contradicts the bound that an admissible slope gives.

**What must not be concluded** from the check: that the corpus's Lean
tree proves clause (a); or that the copied definitions mean the same on
both Lean versions beyond what the card states under "same meaning".

**What the run cannot show.** The power saving is open, and no finite
computation bears on it. Clauses (b), (c) and (e) are asymptotic. The
real orbits of check 5 all reach 1, so none has the property H1 of
L527; the check is of the inequalities of one stretch, which hold on
every orbit. The census of the full reading, over every odd start
below `2^35`, is not rerun: the census here stops at `2^17`.
