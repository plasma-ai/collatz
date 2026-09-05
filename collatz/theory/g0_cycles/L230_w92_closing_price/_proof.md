---
name: theory/g0_cycles/L230_w92_closing_price/_proof
desc: |
  Proof of L230 (Corollary 7): the closing floor price in closed form
  -- the width test at floor X kills the surviving cell exactly when
  1/X <= Lambda(q') - wsum(q'), so the least closing integer is
  X* = ceil(1/(Lambda(q') - wsum(q'))) = 17233559145553948757361, with
  the ceil-enclosure exact, the premise certified at X* itself, and
  the transition certified on both sides.
tags: []
sources: []
created: 2026-07-23T17:25:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/g0_cycles/L230_w92_closing_price/_proof

***

## Setting

Notation as in [[theory/g0_cycles/L227_w92_cor5_population/_proof|L227's proof]]:
the shortcut map C, exponent data (K, A = K + L), delta = log2(3),
Lambda = A ln2 - K ln3, and the corner cell (q', p') = (q_43, p_43)
with Lambda(q') in [8.900755224e-23, 8.900755225e-23]. Stated
hypotheses: C2, C7, C8 (as in L227) and Theorem 21' (claim L183; the
width test as restated in
[[theory/g0_cycles/L228_w92_width_kill/_proof|L228's proof]]). Write
wsum(q') = wsum(q', 91) for the survivor's window sum at the maximal
admissible window length, and W = Lambda(q') - wsum(q') for the
survivor's margin width.

## The closing condition in closed form

Suppose the verified no-cycle floor is raised to some integer X >= X0:
every element of any nontrivial cycle exceeds X. By
[[theory/g0_cycles/L229_w92_window/_index|L229]] (whose hypotheses are among
ours), every 92-cycle sits at the corner cell (q', p'). Invoking the
width test at floor xbar = X with m2 = 91 -- legitimate whenever its
premise S(91) log2((162/97) X) <= (91/92) q' holds -- yields the
necessary condition any such cycle must satisfy,

    Lambda(q') < 1/X + wsum(q'),

whose failure excludes the cell. The cell is therefore excluded, and
m = 92 closed by this machinery, exactly when

    1/X + wsum(q') <= Lambda(q'), i.e. 1/X <= W, i.e. X >= 1/W.

The least such integer is the closing price

    X* = ceil(1/W) = ceil(1/(Lambda(q') - wsum(q'))).

## The price integer, certified

The certified enclosure of W reproduces the print 5.80263190e-23, and
the enclosure of 1/W is narrow enough that BOTH endpoints have the
same ceiling:

    X* = 17233559145553948757361,

the ceil-enclosure EXACT -- the integer is pinned, not approximated.
Equivalently, in exact rational arithmetic on the certified enclosure
of W: 1/X* <= W (floor X* kills) while 1/(X* - 1) > W (floor X* - 1
stalls). X* is exactly the width-equals-margin transition integer of
the single surviving candidate.

Legitimacy at the closing floor: the m2 = 91 premise is certified at
xbar = X* itself (indeed with a 12.15 percent ceiling margin -- the
single-window analysis of L229 -- so the test is available at every
floor in [X0, X*]).

In context: X* = 2^73.8676 (certified log2 enclosure), a 7.30x raise
over the verified floor 2^71.

## Independent agreement

The same 23-digit integer is reproduced by implementations that share
no code and approach the transition differently: a bisected
repaired-mode ladder run (which brackets the stall/excluded transition
at 17233559145553948757360 / ...361), an exact wedge computation, and
a clean-room interval verification of the closed form above. This
claim's evidence re-derives the integer a further time from the
theorem statement alone (exact rational interval arithmetic, outward
rounding); the closed form explains WHY all implementations must
agree: the transition is the unique integer crossing of
1/X against the exactly-computed margin W. QED

## What the corollary does and does not say

It prices the closure: raising the verified floor to X* closes m = 92
outright, with no new mathematics. It does not perform the raise --
that is a real-world computation (recorded as priced on
[[theory/g0_cycles/L229_w92_window/obstruction_map|the obstruction map]]) --
and it does not assert any cycle exists below X*.
