---
name: theory/spine_potential/L13523_power_saving_run_slope_reduction/evidence
desc: |
  Exact checks for the reduction: the constants of clause (d) in ball
  arithmetic, the definition of the count in two forms, the start
  63,728,127, a census below 2^17, the inequality of one stretch on
  110,123 stretches of real orbits, and the padding and parents of
  section 3. Two Lean files are kept with Lean's output: clause (a) on
  Mathlib alone, and clauses (a), (b) and (d) on an outside
  development; the run compares their text and runs no Lean. The power
  saving cannot be tested.
tags: []
sources: []
created: 2026-12-01T07:38:08Z
updated: 2026-12-01T14:08:27Z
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
8. **The Lean file of clauses (a), (b) and (d).** In
   `assets/Joined.lean` the same nine definitions are the text of the
   tree; `assets/Slope.lean`, after its import line and its head
   comment and without its closing commands, is a prefix of the file
   after its own; the definitions of `assets/CountStatement.lean` are
   in the file verbatim, and its two theorems have the same signatures
   there; no line uses, outside a comment, `sorry`, `admit`, `axiom`,
   `native_decide`, `unsafe`, `implemented_by`, `extern`, `opaque`,
   `#eval`, `open Lean`, `elab` or `macro`; and the only options set
   are two limits on the number of elaboration steps, each on one
   theorem, and two printing options for the closing `#print`
   commands. The run compares text; it does not run Lean.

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

## A Lean check of clauses (b) and (d)

[`assets/Joined.lean`](assets/Joined.lean) proves clauses (b) and (d).
[`assets/joined_output.txt`](assets/joined_output.txt) is the record of
the run and Lean's whole output. Its statements of the two theorems
are:

    @Reduction.admissible_of_powerSaving : ∀ {A : ℝ} {L : ℕ},
      1 < A → A < 7 / 3 → 3 ≤ L → Reduction.PowerSaving A L →
        ∀ {a : ℝ}, Reduction.criticalSlope A L < a → Reduction.Admissible a
    'Reduction.admissible_of_powerSaving' depends on axioms:
      [propext, Classical.choice, Quot.sound]
    Reduction.l527_of_powerSaving :
      Reduction.PowerSaving (9 / 4) 32 → Collatz.L527.statement
    'Reduction.l527_of_powerSaving' depends on axioms:
      [propext, Classical.choice, Quot.sound]

The file was compiled on 2026-12-01 at 14:13 UTC, in 68 seconds, with
the Lean version and the Mathlib revision named on the
[[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/evidence/_index|evidence page of L13522]],
against the build of the outside development that the same page
records, without network and with writes confined to the build folder.
It imports Mathlib and that development. The command, run from the
development's folder, was

    sandbox-exec -f <build>/build.sb \
        <toolchain>/bin/lake env <toolchain>/bin/lean <file>

with `LEAN_NUM_THREADS=6`. Here `<build>` is the build folder,
`<toolchain>` the folder of the Lean version and `<file>` the path of
the file; the output is kept with these three names in place of the
local paths, and without its checksum line. `<build>/build.sb` is the
sandbox profile kept with L13522, `assets/sandbox_profile.sb` on that
claim, with the build folder written in. The head of the output has
the folder, the command, the Lean version, the revision of the
development and the state of its working tree, which had no changed
file. To replay the run, build the development as the evidence page of
L13522 describes and give the same command. It is an author check
outside the accepted Lean import closure: not an accepted kernel
landing, and not tier 2.

**What the file holds**, in order, in 6,451 lines:

- the text of `assets/Slope.lean`: clause (a), with the definitions of
  the counts and of an admissible slope;
- the definitions of the count, and the step from clause (b) to clause
  (d) with `a_c(9/4, 32) < 23/10`;
- section 1 of the proof page: the cylinders of exponents and their
  exact number in one bit shell, the large-deviation bounds as finite
  weighted sums over words, one block, the descent with its clock and
  its gap count, and the exceptional set as `C 2^((1 - delta) B)`;
- section 2, with the statement of L13522 as a hypothesis,
  `Reduction.Link D`, for a constant `D`;
- section 3: the odd sources of a prefix without repeat, the first
  maximizer, a parent that is not periodic, the padding to an exact
  bit length, the counted start of each retained source, the
  multiplicity, and the contradiction, which give clause (b) from the
  hypothesis (`Reduction.clauseB_of_link`);
- the namespace of the Lean file of L13522, and `Reduction.link`, which
  proves the hypothesis with `D = 2^2^2^163` from that file's last
  theorem: the accelerated map of the outside development and the map
  `syr` of this file have the same definition;
- the two theorems printed above;
- commands that print the seventeen definitions that the three final
  statements use, as Lean elaborated them, with the type of every
  numeral and of every coercion. They prove nothing. Their output is
  the end of `assets/joined_output.txt`.

Clauses (c) and (e) are not in the file. Lean reports the three
standard axioms, and nothing else, at each of the 74 places where the
file asks.

**The definitions of the count, as the file states them.**

    def syr (y : ℕ) : ℕ := (3 * y + 1) / 2 ^ padicValNat 2 (3 * y + 1)

    def expo (y i : ℕ) : ℕ := padicValNat 2 (3 * syr^[i] y + 1)

    noncomputable def gapCount (y i : ℕ) : ℕ :=
      Set.ncard {k : ℕ | k < i ∧ 1 < expo y k}

    def consumedTime (y q : ℕ) : ℕ := 1 + ∑ k ∈ Finset.range (q - 1), expo y k

    def bitLength (y : ℕ) : ℕ := Nat.log 2 y + 1

    def IsCounted (A : ℝ) (L y : ℕ) : Prop :=
      Odd y ∧ ∃ q : ℕ, L * bitLength y ≤ q ∧ q ≤ L * (bitLength y + 1) ∧
        NoRepeatBefore y (consumedTime y q) ∧
        ∀ i : ℕ, i < q →
          A * ((gapCount y (q - 1) : ℝ) - (gapCount y i : ℝ)) < (q : ℝ) - (i : ℝ)

    noncomputable def exceptionalCount (A : ℝ) (L H : ℕ) : ℕ :=
      Set.ncard {y : ℕ | y < 2 ^ H ∧ IsCounted A L y}

    def PowerSaving (A : ℝ) (L : ℕ) : Prop :=
      ∃ δ : ℝ, 0 < δ ∧ ∃ C : ℝ, ∀ H : ℕ,
        (exceptionalCount A L H : ℝ) ≤ C * (2 : ℝ) ^ ((1 - δ) * (H : ℝ))

    noncomputable def kappa : ℝ := 1 / (2 - Real.logb 2 3)

    noncomputable def criticalSlope (A : ℝ) (L : ℕ) : ℝ :=
      A * ((L : ℝ) - kappa) / ((L : ℝ) - kappa - kappa * max (A / 2 - 1) 0)

`syr` is the accelerated map S on odd numbers, `expo y i` is `e_i`,
`gapCount y i` is `G_i`, and `bitLength y` is `b(y)`.
`consumedTime y q` is the time just after the q-th odd term, so
`NoRepeatBefore y (consumedTime y q)` says that the first q odd terms
are consumed before any repeat. `exceptionalCount A L H` is
`E_(A,L)(H)`, and `criticalSlope A L` is `a_c(A, L)`. The line of
`IsCounted` that ends in `(q : ℝ) - (i : ℝ)` is broken here to fit the
page; the file has it on one line.

[`assets/CountStatement.lean`](assets/CountStatement.lean) is the
statement part: these definitions and the two theorems, with a
placeholder in place of each proof. It was compiled after the text of
`assets/Slope.lean` on 2026-12-01 at 08:04 UTC, before the proofs
existed, and Lean accepted it with its warning for each placeholder. It
does not compile alone, and it proves nothing. Check 8 holds its
definitions and its two signatures to `assets/Joined.lean`.

**Where the Lean proof takes another road than the proof page.** The
steps are the page's; these are the differences of form.

- Tolerances and thresholds are explicit. A block of a start of h bits
  has the tolerance `h/N` for an integer `N >= 64`, and the descent
  stops at `B/M` bits; the page has one `epsilon` for both. The
  correction factor of formula (4) is bounded in integers, with no
  logarithm before the clock.
- The exceptional set is counted by an injective code of each start
  with a failed block: the start of the first failed block, its
  position, the sum of the exponents before it, and the distance of
  the start below a quotient. The page encloses the start in a real
  interval.
- The record compares the prefix with its odd sources by inequalities
  only: at least as many odd sources as odd terms, and no more runs.
- A parent needs exponents up to 6 only, where the page goes to 12.
  Two periodic parents of one number are equal.
- The exponent of the padding comes from a finite check modulo 9,
  since 2 has order 6 there.
- The limits are thresholds: the proof fixes the constants, takes the
  failure of (1) with both constants equal to a large integer, and
  reaches `2^(delta B / 2) <= 2 C D (B + 2) t^(25/11) < 2^(delta B / 2)`.

**Source attribution.** The namespace `LinkDeduction` of
`assets/Joined.lean` is the text of the Lean file of L13522. That file
adapts lines of three files of the outside development, which is
Copyright (c) 2026 Axiom Math and released under the Apache License,
Version 2.0. The folder `assets/Attribution/` holds the terms:

- [`LICENSE`](assets/Attribution/LICENSE): the outside repository's
  `LICENSE` file at the revision named on the evidence page of L13522,
  unchanged. That repository has no `NOTICE` file.
- [`UPSTREAM_LICENSES/Apache-2.0.txt`](assets/Attribution/UPSTREAM_LICENSES/Apache-2.0.txt):
  the text of the license as the corpus holds it for its other adapted
  sources.
- [`license.json`](assets/Attribution/license.json): the license, the
  holder, the repository, the revision and the scope.

The table of the adapted declarations is in the section "Source
attribution" of the
[[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/evidence/_index|evidence page of L13522]].
One name differs from that file. With the whole of Mathlib imported,
the bare name `conductor` is ambiguous, since Mathlib has a `conductor`
of its own; so each bare `conductor`, in two places, is written
`CollatzPosDens.conductor`.

**How the file was put together.**
[`util/assemble_slope.py`](util/assemble_slope.py) and
[`util/assemble_joined.py`](util/assemble_joined.py) wrote it from the
corpus's Lean text, the proof parts and the Lean file of L13522. They
are kept as the record of what is copied and in what order; the proof
parts are not kept as separate files, so the run does not call them.
[`util/lean_text.py`](util/lean_text.py) holds the text comparisons of
check 8.

**What must not be concluded** from the two checks: that the corpus's
Lean tree proves clause (a), (b) or (d); that the copied definitions
mean the same on both Lean versions beyond what the card states under
"same meaning"; or that the definitions of the count say what the
card's statement says, beyond what the card states there.

**What the run cannot show.** The power saving is open, and no finite
computation bears on it. Clauses (b), (c) and (e) are asymptotic. The
real orbits of check 5 all reach 1, so none has the property H1 of
L527; the check is of the inequalities of one stretch, which hold on
every orbit. The census of the full reading, over every odd start
below `2^35`, is not rerun: the census here stops at `2^17`.
