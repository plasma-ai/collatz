---
name: theory/g0_cycles/L868_selected_exit_digit_regeneration
desc: Exact cap-four height-selected exits regenerate arbitrary higher binary residues from inputs with all constant digit runs bounded by seventeen, while preserving the endpoint raw type and its two coordinate valuations.
tags: []
sources: []
id: L868
statement: |
  For the shortcut Collatz map let W be the raw-run word
  ((4,1),(1,1),(2,1),(3,1)), with affine constants
  P=59049, Q=16384, C=91897 and D=P-Q=42665. For every integer
  t>=0 put r=74+858t, h=14r,
  x_t=(81*2^(h+9)-C)/D and y_t=(81*2^9*P^r-C)/D.
  These are positive odd integers, x_t has binary height h, and its
  first complete raw-run word of length at least h is exactly W^r.
  The maximal number of copies of this selected word is one, with
  endpoint y_t>3^r*x_t. Every positive-time value in this word exceeds
  x_t, and its maximum odd climb is four. At both endpoints the next
  raw type is (4,1), and N_(4,1)(z)=49z+65 has valuations
  nu_2=6 and nu_3=3. Every maximal constant run in the finite binary
  expansion of x_t has length at most seventeen. All y_t are
  4655 modulo 8192, and for s!=t,
  nu_2(y_t-y_s)=13+nu_2(t-s). Consequently, for every integer B>=1,
  t modulo 2^B bijects with all exit residues modulo 2^(13+B)
  congruent to 4655 modulo 8192. For every integer L>=18, infinitely many
  of these selected exits have a binary one-run of length at least L,
  while their input runs remain bounded by seventeen.
status: proved
tier: 0
depends_on: [L865]
created: 2026-10-21T09:20:57Z
updated: 2026-10-21T09:20:57Z
---

# theory/g0_cycles/L868_selected_exit_digit_regeneration

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L868_selected_exit_digit_regeneration/_proof|_proof]]: A repeated expanding word, an elementary binary-run bound and an exact valuation identity prove unbounded digit regeneration at height-selected exits.

[[theory/g0_cycles/L868_selected_exit_digit_regeneration/evidence/_index|evidence/]]: Exact constants, literal selected trajectories, modular output residues and retained finite rank witnesses for the digit-regeneration family.

***

**Conventions.** The shortcut map sends odd $z$ to $(3z+1)/2$ and even
$z$ to $z/2$. A raw type $(k,e)$ is a maximal odd climb of length $k$
followed by a maximal even descent of length $e$, with odd endpoint.
Binary height is $h(z)=\lfloor\log_2z\rfloor+1$. Binary runs refer to
the finite expansion without leading zeros; an asserted one-run of
length at least $L$ may be part of a longer maximal run. The height
selector ends at the first complete raw-run boundary reaching the
initial anchor's height, and then takes the maximal number of copies
of that selected word.

**Significance.** The selector consumes all input binary positions, but
its exit can regenerate arbitrary higher binary residues. This refutes
length-priority binary-run ordinals and ranks nondecreasing in both
height and maximum one-run length, even with the displayed raw type and
coordinate valuations fixed. It is an obstruction within the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/digit_regeneration|bounded-climb rank construction]],
not an obstruction to every rank on full integer states or histories.

**Proof and evidence.** The [_proof.md](_proof.md) gives the exact affine
family, a uniform input-run bound and a valuation identity proving the
exit-residue bijection. Its [evidence entry point](evidence/main.py)
recomputes the constants, literal family trajectories, modular residue
controls and exact finite rank witnesses. Run from the repository root:
`uv run --no-sync python wiki/theory/g0_cycles/L868_selected_exit_digit_regeneration/evidence/main.py`.
The infinite assertion is proved algebraically, not inferred from the
finite controls.

**Standing.** Proved by Plasma AI at author tier 0; no independent review.
The repetition criterion uses
[[theory/g0_cycles/L865_exact_repeated_word_exits/_index|L865]], also
author tier 0. The height selector is the one studied in
[[theory/g0_cycles/L867_height_selected_word_exits/_index|L867]], but
its totality theorem and external irrationality-measure premise are
not needed here: all claimed exits are established directly for this
explicit positive expanding family.

**Scope.** Each parameter gives a finite actual integer segment above
its own starting floor, with climb cap four. The starts vary with the
prescribed precision. The theorem constructs no infinite survivor and
no positive cycle, and does not settle
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
Negative cycles and the trivial positive cycle are outside its input
family. The remaining problem is to pay for changes of return words
while retaining the original floor and full integer state.

## Roadmap

The stated family theorem has no open proof step at author standing.
The remaining full-state switch payment is the open link in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/digit_regeneration|repetition-compression construction]].
