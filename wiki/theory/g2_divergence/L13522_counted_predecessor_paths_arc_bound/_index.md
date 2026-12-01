---
name: theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound
desc: |
  For every t not divisible by 3 and every X >= 2^2^2^163 t, at least
  X / (t^(25/11) 2^2^2^163) odd starts in [X/32, X) reach the odd part
  of t by accelerated steps, and the value y that stands i steps before
  the end of each path has 2^(3i) <= y^202. Checked by Lean against the
  public formal development behind Lau's preprint; the statement names
  only the accelerated map. Tier 0: the check is outside the corpus's
  Lean tree.
tags: []
sources:
  - Kenny Lau, Explicit positive lower density for the Collatz Conjecture,
    Hexagon preprint hexagon:2610.00249, version 2, Theorem 1.3 and
    Appendix C.
  - https://github.com/AxiomMath/CollatzPositiveDensity
id: L13522
statement: |
  S is the accelerated map on the positive integers:
  S(n) = (3n + 1) / 2^(v_2(3n + 1)). For every positive integer t not
  divisible by 3 and every real X >= 2^(2^(2^163)) t there is a finite
  set of at least X / (t^(25/11) 2^(2^(2^163))) odd positive integers
  x with X/32 <= x < X, each with an integer p >= 0 such that
  S^p(x) = t / 2^(v_2(t)) and 2^(3 (p - s)) <= (S^s(x))^202 for every
  0 <= s <= p. [map: Syr]
status: proved
tier: 0
depends_on: []
created: 2026-12-01T07:38:08Z
updated: 2026-12-01T14:08:27Z
---

# theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/evidence/_index|evidence/]]: Record of the Lean check of the counted paths and their arc bound: the
outside development and its revision, the build without network, the
two Lean files compiled against it and their outputs, the statement
as Lean prints it, and an exact replay of the arithmetic. The check
is outside the corpus's Lean tree and confers no tier.

***

## Statement

`S(n) = (3n + 1) / 2^(v_2(3n + 1))` is the accelerated map on the
positive integers; on odd n it is the Syracuse map. Put
`D = 2^(2^(2^163))`.

**Claim.** Let t be a positive integer not divisible by 3 and X a real
number with `X >= D t`. There is a finite set of at least
`X / (t^(25/11) D)` positive integers x such that

- x is odd and `X/32 <= x < X`;
- `S^p(x) = t / 2^(v_2(t))` for some integer `p >= 0`, the odd part of
  t, which is t itself when t is odd;
- for every `0 <= s <= p`, the value `y = S^s(x)` satisfies

      2^(3 (p - s)) <= y^202.

**Reading.** The value y stands `i = p - s` accelerated steps before
the end of the path, and the inequality is `i <= (202/3) log2 y`. So at
every value of every one of these paths, the end included, the number
of steps still to go is at most 67.4 times the binary logarithm of the
value.

## Proof

The claim is the theorem `LinkDeduction.exists_odd_starts_arc_bound` of
the Lean file kept with the
[[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/evidence/_index|evidence]].
That file is compiled against the public formal development that
[[../library/lau_2026_explicit_positive_lower_density/_index|Lau's preprint]]
names in its Appendix C, and Lean's kernel accepts it on the axioms
`propext`, `Classical.choice` and `Quot.sound`. The argument of the
file, in words:

1. **The paths.** The development counts, for a seed `t_1` with
   `3 t_1 + 1 = 2^a t`, the sources of pairs made of a history of n
   blocks and a terminal word. Read backwards from `t_1`, a path is the
   concatenation of the blocks and the word. Block j has size `b_j`,
   with `b_0 = 16544` and `b_(j+1) = b_j + ceil(b_j / 100)`; the
   terminal word counts as block n.
2. **One block.** Block j has at most `b_j + floor(3 b_j / 5)` steps
   and is entered at a value at least `16^(b_j)`. One inverse step
   loses at most a factor 2. So every value y of block j has
   `y >= 2^(4 b_j - 8 b_j / 5)`, that is `y^5 >= 2^(12 b_j)`.
3. **The steps to the seed.** A value of block j stands at most
   `(8/5) (b_0 + ... + b_j)` steps from the seed, and
   `b_0 + ... + b_(j-1) + 100 b_0 <= 100 b_j`. So its number i of
   steps to the seed has `5 i <= 808 b_j - 800 b_0`.
4. **The bound.** From 2 and 3, `15 (i + 1) <= 2424 b_j` and
   `y^1010 >= 2^(2424 b_j)`, so `2^(3 (i + 1)) <= y^202`. The term
   `100 b_0` pays for the one further step from the seed to the odd
   part of t, so no constant is added.
5. **Forward.** The accelerated map sends each value of the path to the
   one before it, and the seed to the odd part of t. At the end of the
   path the inequality reads `1 <= y^202`.
6. **The count.** The development's count of the sources, at least
   `X / (t^(25/11) D)` of them in `[X/32, X)`, all odd, is proved again
   in the file in a form that keeps the set of sources, from the
   development's public lemmas.

Steps 2 to 5 are the content added here. The development proves the
weaker fact that every value of a path is at least 4096, with the same
induction on the blocks.

## Standing

Proved, tier 0: author-recorded. No independent review is filed. No
Lean declaration of the corpus covers the claim: the file is checked
against an outside development on another Lean version, and it is not
part of the corpus's Lean tree.

- **What was checked, and how.** On 2026-12-01 the development was
  built at one fixed revision, with no network and with writes confined
  to the build folder, and then the file was compiled against that
  build. The build ended without error, and Lean reports that the last
  theorem depends on the three standard axioms and on nothing else. The
  [[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/evidence/_index|evidence page]]
  has the revision, the versions, the commands and the outputs.
- **Derived for this card and checked by Lean.** The thirteen theorems
  of the file: the bound of one block, the induction on the blocks, the
  forward path, the count with its set of sources, and their
  combination. Four of them repeat private lemmas of the development,
  and the file names at its head the files it adapts.
- **Used through Lean's check and not read.** The development itself,
  1,050 files. The file calls its public lemmas, among them the
  existence of the seed, the lower bound for the mass of the counted
  pairs, the bound of the mass by the number of sources, the window of
  the sources, the entering values `16^(b_j)` and the sum of the block
  sizes. Nobody here read their proofs. They are covered by the same
  report on axioms.
- **The statement against the Lean statement.** The author compared
  them term by term; the Lean statement is printed on the evidence
  page. It uses the development's `collatzAccel`, which is the map S
  above, and otherwise only Mathlib: a finite set of natural numbers,
  its cardinality, a real power, the 2-adic valuation and iterates. No
  independent audit of this comparison is filed.

**What it says.** Lau's Theorem 1.3 gives the count and a clock for the
whole path, at most `3.4881 ln(x/t)` accelerated steps. That clock says
nothing about the time left at a small value met late on the path. The
claim bounds the time left at every value by the size of that value. It
holds because the construction is made of blocks whose sizes grow by
the factor `101/100`, each entered at a value far above its length.

**The statement stands apart from the construction.** It names no
object of the development except the accelerated map. So its truth
does not depend on whether the development's inner objects mean what
the preprint's text means. Those objects decide only whether the paths
are the paths of the preprint, which the claim does not assert.

**Relation to the corpus.**

- [[../library/lau_2026_explicit_positive_lower_density/theorem_1_3|Theorem 1.3 of Lau's preprint is the count without the bound along the path]].
  The same build checked its formal statement; the library card
  records that.
- [[theory/g2_divergence/L715_explicit_positive_density_log_time/_index|L715 (tier 2) is the count for the target 1 with Mazur's constants]],
  in the corpus's own Lean tree. It has no bound along the path and no
  other target.
- [[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523 uses this claim]]
  to give one long orbit segment many true predecessors whose incoming
  paths are short where their values are small. The Lean statement of
  this claim is used there by a second Lean file:
  `evidence/assets/Joined.lean` of L13523 contains the text of this
  claim's Lean file, with one name qualified in two places, and proves
  clauses (b) and (d) of L13523 from its last theorem.

**What must not be concluded.**

- **No second kernel.** The check is one run of Lean's own kernel on
  one machine. The development's comparison tool and the independent
  checkers shipped with the Lean version were not run.
- **Nothing about the preprint's proof.** The claim is about the
  formal development. It does not say that the preprint's written
  proof is correct, or that the development follows it.
- **Nothing below the threshold.** The count is empty of content for
  `X < D t`, and D is a tower of three exponents.
- **Not a tier of the corpus.** The development is not held here and
  is not in the accepted import closure. If its public repository were
  withdrawn, the check could not be repeated from this tree.

**How to verify.** Follow the replay on the
[[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/evidence/_index|evidence page]]:
build the development at the named revision and compile the two Lean
files kept there. Without Lean, rerun the arithmetic from the
repository root:

    uv run --no-sync python \
      wiki/theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/evidence/main.py

It replays steps 2 to 5 in exact integers, on the block sizes of the
development and on real orbits at a small scale. It does not replace
the Lean check.

## Roadmap

Nothing is open in the claim. To raise its standing, the development
would have to enter the corpus's Lean tree, or be checked there by the
corpus's own gate, with an independent audit of the statement; neither
has been decided. A second kernel on the same files is a smaller step.
