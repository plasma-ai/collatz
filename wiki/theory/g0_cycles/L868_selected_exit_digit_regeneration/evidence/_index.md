---
name: theory/g0_cycles/L868_selected_exit_digit_regeneration/evidence
desc: Exact constants, literal selected trajectories, modular output residues and retained finite rank witnesses for the digit-regeneration family.
tags: []
sources: []
created: 2026-10-21T09:20:57Z
updated: 2026-10-21T09:20:57Z
---

# theory/g0_cycles/L868_selected_exit_digit_regeneration/evidence

[[theory/g0_cycles/L868_selected_exit_digit_regeneration/_index|..]]

[[theory/g0_cycles/L868_selected_exit_digit_regeneration/evidence/main.py|main.py]]: ...

***

From the repository root, run
`uv run --no-sync python wiki/theory/g0_cycles/L868_selected_exit_digit_regeneration/evidence/main.py`.
The driver uses exact integers, exits nonzero on a failed check and keeps
checks active under `python -O`. It needs no external assets and takes
a few seconds in the repository environment.

The default run recomputes the affine constants and congruences in the
proof. For $t=0,1,2,3$ it constructs the actual integers and replays
every parity of the selected word, checks every intermediate value
against the original floor, verifies maximal copies and endpoint labels,
and measures finite binary runs. It also checks the following raw switch
and the frozen-word coordinate cost. The repetition compression rule
is reconstructed independently of the family's specified word and must
select that primitive word and its exact copy count. `--quick` retains $t=0,1$,
including the literal ordinal-rank counterexample.

Modular controls enumerate all $2^B$ parameter classes for
$1\leq B\leq12$ ($B\leq8$ with `--quick`). They also reconstruct the
symbolic long-run parameter $t=206324$ by bit lifting and check its
eighteen forced bits without constructing the multi-billion-bit input.
Finite continuation controls impose the thirteen-bit exit prefix
followed by $1,2,8,16$ copies of the raw type $(2,1)$, then prescribe
eighteen higher one-bits. Their huge family inputs are likewise kept as
exact parameters; the literal continuation is checked on a representative
of its parity cylinder. These are controls of the symbolic proof, not
a finite reduction of the unbounded claim.

The finite rank controls reproduce $47\to91\to175\to167$ at original
floor $47$, cap four, and the first two selected exits from $827503$
at original floor $827503$, cap five. They retain the binary suffix
witness, fixed observed-climb values and frozen-word coordinate failure.
The compressed selections from $31,121,175$ retain both moving-coordinate
rank failures with original floor $31$.
The trivial positive and a negative cycle are checked as excluded
controls, not purported counterexamples to the positive family.

All required constants and parameter values are in `main.py`. No cached
output is accepted as evidence. The all-parameter valuation identity and
uniform input-run bound are proved in the prose proof; this program does
not claim to prove them by enumeration.
