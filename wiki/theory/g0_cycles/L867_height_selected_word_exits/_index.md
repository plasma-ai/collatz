---
name: theory/g0_cycles/L867_height_selected_word_exits
desc: A parity word selected at the binary height of its positive odd anchor has no zero return coordinate above 1 and repeats at most twice; contracting selected words occur only once.
tags: []
sources: []
id: L867
statement: |
  For the shortcut map T, let x>=3 be an odd integer and let
  H=floor(log_2(x))+1. Starting at x, select the word w ending at the
  first complete maximal odd-climb/even-descent boundary whose shortcut
  length a is at least H. If K is its number of odd steps and m its
  number of complete raw runs, then H<=a<129H/25, K<13H/5 and
  m<=ceil(H/2). Write F_w(t)=(3^K*t+c)/2^a and
  N_w(t)=(3^K-2^a)*t+c. Then N_w(x) is nonzero. The maximal number
  of consecutive complete copies of w from x, with odd endpoint, is
  either one or two; it is exactly one when 3^K<2^a. The positive
  zero exclusion uses L328's effective irrationality measure, with its
  stated published-source qualification, and exact finite checks for
  1<=K<560 and for odd starts 3<=n<100000. No bound on changes
  from one selected word to another is asserted.
status: proved
tier: 0
depends_on: [L865, L328]
created: 2026-10-21T06:49:28Z
updated: 2026-10-21T06:49:28Z
---

# theory/g0_cycles/L867_height_selected_word_exits

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L867_height_selected_word_exits/_proof|_proof]]: Bounds for binary-height selected words, an all-anchor positive zero exclusion using L328 and a finite descent reduction, and the resulting one-or-two-copy exit bound.

[[theory/g0_cycles/L867_height_selected_word_exits/evidence/_index|evidence/]]: Exact finite reductions for the selected-word zero exclusion, literal descent below one hundred thousand, selected-word exit controls and retained adaptive rank counterexamples.

***

**Conventions.** A raw run consists of a maximal nonempty string of odd
shortcut steps followed by a maximal nonempty string of even shortcut
steps, ending at an odd integer. Selection uses the binary height of its
initial anchor, kept fixed while constructing that word. Copies count
the specified word, whether or not it is itself a power. The endpoint of
every counted copy must be odd.

**Significance.** This supplies a concrete selection rule for the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/_index|bounded-climb exit route]].
The input satisfies $x<2^a$, so the selected cylinder retains no higher
binary input quotient. Its zero-coordinate exception is excluded even
when the anchor is not a cycle minimum. This closes a local obligation
of adaptive word acceleration; it gives no descent across different words.

**Proof and evidence.** The [_proof.md](_proof.md) reduces a hypothetical
selected-word period to fewer than 560 odd steps and minimum below 100000.
The [evidence entry point](evidence/main.py) recomputes both finite
reductions and every required descent path with exact integers. Run from
the repository root:
`uv run --no-sync python wiki/theory/g0_cycles/L867_height_selected_word_exits/evidence/main.py`.

**Standing.** Proved by Plasma AI at author tier 0, with no independent
review. The endpoint and repetition arguments use
[[theory/g0_cycles/L865_exact_repeated_word_exits/_index|L865]], author
tier 0. The effective irrationality measure comes from
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]], tier 1 as
a derivation from Rhin's published proposition; its warrant does not
include an independent proof of that external proposition. The finite
checks here are part of this argument and confer no independent tier.

**Scope.** The anchor restriction is necessary: selection at $x=1$ gives
the word $10$, whose return coordinate is zero. The theorem concerns
positive integers and neither excludes negative cycles nor transports to
positive rational cycles. A hypothetical longer positive integer cycle
need not equal a selected word. Its exclusion remains open in
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].

## Roadmap

The stated local exit theorem is proved. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/height_selected_returns|remaining switch obligation]]
is to control changes between selected words while retaining the original
floor and the complete integer state.
