---
name: theory/g2_divergence/L883_bounded_lift_mechanical_powers/evidence
desc: |
  Exact finite controls for mechanical coding, carry and height bounds,
  primitive-root lifts, one-copy collisions, effective cutoffs and
  the multi-copy boundary. No orbit-inventory or window-floor check.
tags: []
sources: []
created: 2026-10-20T23:51:08Z
updated: 2026-10-20T23:51:08Z
---

# theory/g2_divergence/L883_bounded_lift_mechanical_powers/evidence

[[theory/g2_divergence/L883_bounded_lift_mechanical_powers/_index|..]]

[[theory/g2_divergence/L883_bounded_lift_mechanical_powers/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/theory/g2_divergence/L883_bounded_lift_mechanical_powers/evidence/main.py`.
The default and `--quick` domains agree. The driver uses exact integers,
stdlib and `tools.Checker`, writes no files, and should finish in seconds.
It also runs under `python -O` without losing checks.

The finite domain contains all 2,080 cells `1<=K<=A<=64` and three
positive realizers of each word. Actual shortcut branches corroborate
the lift, prefix height, and equal-factor collision statements. The
primitive-root test uses all nonzero-weight words of lengths one through
seven, copy counts two through five, and repetition counts one through
three. Exact cutoff searches include both parities of the length.

Controls detect the use of copy count in place of the geometric lift
factor, the mechanical factor cap on the unbalanced word `0011`, and
the misuse of total repeated length as parent length. The repeated-word
domain also checks the lift sign; the one-copy word `10101` at `x=1`
violates that sign rule when its repetition hypothesis is dropped.
For the length control,
`11010` actually repeats 201 times at parent lift one; its parent
length is five. The periodic `1,2` control exposes the distinctness
hypothesis. A phase-capacity check explains why the one-copy collision
argument does not automatically extend to long powers.

The proof supplies the universal conclusions. In particular the finite
gap comparisons are checks of consequences, not a reproduction of Rhin's
source theorem. No computation supplies an event on a divergent orbit,
the global forcing joint, or a lower bound in a physical conductor window.
