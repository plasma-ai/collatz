---
name: theory/g0_cycles/L2903_expanding_small_seed_returns
desc: "Literal positive integer small-seed returns can expand for any prescribed finite number of returns; a second return resets their valuation clock arbitrarily high."
tags: []
sources: []
id: L2903
statement: |
  Start two positive odd trajectories at (8Y+1,Y), with signed height h=3,
  update h by f-e at each simultaneous accelerated step, and put
  U=x-2^h*y for h>=0 and U=y-2^(-h)*x otherwise. A small seed means
  h!=0 and 0<3U<2^abs(h)-1. The paired words
  e_A=(2,1,2,1,2,3,1,3,1,1,2,1), f_A=(1,1,1,1,1,2,2,1,1,1,1,1)
  give a return A(Y)=(531441Y+607537)/131072 to the same oriented
  seed (abs(h),U)=(3,1), with the roles swapped and no intermediate
  small seed. Put N(Y)=400369Y+607537. Exactly the positive odd Y
  with 2^(17k+1) dividing N(Y) realize k consecutive ordinary A
  returns, for each k>=1; every noninitial physical value exceeds Y.
  At each A return v_2(N) falls by 17, so no single positive ordinary
  start realizes arbitrarily many A returns. The paired words
  e_B=(2,1,2,1,3,1,1,3,4,1), f_B=(1,1,1,1,2,2,1,2,1,1)
  similarly give B(Y)=(59049Y+70025)/65536 with no intermediate
  small seed. For every integer t>=18 there are arbitrarily large
  positive odd starts realizing B with v_2(N(Y))=5 and
  v_2(N(B(Y)))=t. Both blocks have abs(h)<=3 and integral U.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T08:54:00Z
updated: 2026-10-26T09:02:55Z
---

# theory/g0_cycles/L2903_expanding_small_seed_returns

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2903_expanding_small_seed_returns/_proof|_proof]]: Exact paired words, complete ordinary residue classes, arbitrary expanding lifts and CRT valuation resets.

***

The [proof](_proof.md) gives the exact residue classes and the reset by the
Chinese remainder theorem. The ordinary example Y=703 returns to 2855 and
never visits a value below 703. Thus neither next-small-seed descent nor a
uniformly bounded wait for an intermediate minimum follows from the local
small-seed condition.

**Standing.** Author-recorded proof, tier 0; no independent examination.
These are different finite integer trajectories as k varies, not one infinite
positive integer orbit. The result preserves the endpoint guard of the
small-reversal cone and does not refute that guarded theorem.

**Verification.** Read the proof and run
`uv run --no-sync python -O wiki/research/g0_cycles/small_seed_return_composition/evidence/main.py`.
The exact evidence checks the complete two words, five repetition lengths and
five clock resets, plus rational closures and the signed-map controls. It
takes seconds and writes no output files. The universal assertions use the
written congruence and affine arguments.

## Roadmap

The [[research/g0_cycles/small_seed_return_composition/_index|closed-return sketch]]
retains the full numerator divisibility missing from local composition.
[[theory/g0_cycles/L2904_bounded_height_rational_cycles/_index|L2904]] uses these
two literal blocks to construct primitive bounded-height rational cycles with
integral differences and arbitrarily large minima. Neither result supplies
ordinary periodic closure for the target
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
