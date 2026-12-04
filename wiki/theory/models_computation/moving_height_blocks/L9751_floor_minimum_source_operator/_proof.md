---
name: theory/models_computation/moving_height_blocks/L9751_floor_minimum_source_operator/_proof
desc: |
  Proof of L9751, with its precise native scope and remaining limitations.
tags: []
sources: []
created: 2026-10-28T09:45:00Z
updated: 2026-10-28T09:45:00Z
---

# theory/models_computation/moving_height_blocks/L9751_floor_minimum_source_operator/_proof

***

## Exact recursion

An admissible (j+1)-block history from x reaches some predecessor y,
with mu_j^R(y)<=x. Its appended block is legal precisely when its endpoint
z is at least x and m_B(y)>=x/R. Both requirements are monotone in the
original label. Therefore the attained smaller label mu_j^R(y) satisfies
them whenever x does. Conversely the least label has its own actual
j-block history; appending the deterministic block from y yields a valid
history exactly when the two displayed guards hold. Taking minima proves
the recursion. Infinity never supplies an attained label.

A contributing original is at most z. Starting from that original and
applying the endpoint cap j times bounds y by P_j(z). Thus every cell is
a finite exact question. L9749 gives a polynomial candidate cover for
fixed j,R at that endpoint. This does not bound all endpoints at once.

The same dominance proof applies to the native 3x-1 and 5x+1 maps when
their own blocks and pre-edge minima are used. Their cycle-minimum
originals are retained, so the recursion alone cannot prove exit.

## The ordinary-descent consumer

R=1 means no pre-edge iterate has fallen below the original. If a final
edge falls below it, either it is another pre-edge iterate or it is the
last boundary, which is also required to be at least the original. Thus
an R=1 history with J unpaid boundaries is exactly a history with no
ordinary descent through completion of block J. Absorption at 1 counts
as descent for every original x>1.

If all such cells are empty, strong induction on positive odd x proves
convergence: x has a smaller positive odd iterate by block J, and that
iterate reaches 1 by induction. Even originals reduce to their odd parts.
Equivalently, a least counterexample to convergence would have every odd
iterate at least itself and so would supply a nonempty R=1 cell at every
boundary. This uses the well ordering of actual positive integers.

D_J implies this ordinary-descent condition, but the reverse implication
is not asserted. In particular the fourteen-boundary witness has ordinary
descent on its first edge. The consumer does not delete that witness from
the boundary problem.

## Checks and remaining gap

The evidence compares compressed minimum labels with independently
retained per-original histories for all 511 odd originals through 1023,
at each boundary through sixteen, for R=1,2,4,16 on all three maps.
All compared frontiers agree. The 3x-1 R=1 frontier retains labels 5 and
17; the 5x+1 R=1 frontier retains 13 and 17. Its label 27 is correctly
dropped when its ordinary orbit descends to 17; R=16 retains that label.

A uniform lower envelope proving all R=1 cells empty at any fixed horizon
is open. Fixed-endpoint complexity does not prove it, and no strictly
weaker keystone claim is made. The recursion and conditional consumer are
author-recorded proofs, not a solution of that emptiness problem.
