---
name: theory/g0_cycles/L973_separator_clock_transfer
desc: |
  An exact change of shortcut word moves steps across an earlier separator
  at a displaced endpoint. Integer acceptance, a bound on intermediate
  values and a finite family at arbitrary depth are explicit; periodic
  continuation is not supplied.
tags: []
sources: []
id: L973
statement: |
  Let T(x)=x/2 for even positive integers and T(x)=(3x+1)/2 for odd
  positive integers. For a binary word u, F_u denotes the corresponding
  affine branch composition in forward order. Fix integers r>=2, b>=1,
  0<=t<b and positive integers x,n such that the actual shortcut word
  from x is w=1 0^(b-1) 1^(r-1) and F_w(x)=n. Let d be an integer with
  n-d>0, set v=1 0^(b-t-1) 1^(r-1) 0^t, B=b+r-1, and define
  D=2^(b-t)[2^(r-1+t)d-(2^t-1)(3^(r-1)-2^(r-1))]/3^r.
  There is a positive integer y with actual word v and T^B(y)=n-d
  if and only if D is an integer. In that case y=x-D>0, and y<x
  if and only if D>0. For an accepted transfer with D>0, every state on
  the changed block is at most (3/2)^r(x+1)-1. If d=1, a positive integral D occurs
  exactly when r=2 and t is congruent to 3 modulo 6; then
  D=2^(b-t)(2^t+1)/9 and v3(D)=v3(t)-1. For this r=2 unit case,
  if s>=0 further original odd inverse steps with integer reference
  boundaries are supplied, copying them gives an integral earlier boundary
  exactly when 3^s divides D, equivalently t is an odd multiple of
  3^(s+1). All those integer boundaries are positive.
  In particular, for every s>=0, set t=3^(s+1), Q=3^(s+2), B=s+t+2,
  D=2^(s+1)(2^t+1)/Q, N=2^B-1+3D and M=2^B-1+2D. These are
  positive integers, N>M, and the actual words 1^(s+1)0^t1 from N
  and 1^(s+2)0^t from M have length B and end at Q+2 and Q+1,
  respectively. None of these assertions supplies a periodic origin.
status: proved
tier: 0
lean: Collatz.L973.claim
depends_on: []
created: 2026-10-21T21:00:42Z
updated: 2026-11-05T19:35:16Z
---

# theory/g0_cycles/L973_separator_clock_transfer

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L973_separator_clock_transfer/_proof|_proof]]: Affine carry derivation, literal parity realization, unit-displacement
classification and positive integer witnesses for separator clock transfer.

[[theory/g0_cycles/L973_separator_clock_transfer/evidence/_index|evidence/]]: Exact finite checks of the separator carry, integer branch realization,
intermediate height, unit classification, copied-step divisibility and
explicit positive family.

***

This is a finite boundary-transport theorem for the literal shortcut map,
proved by Plasma AI at author tier 0. The [_proof.md](_proof.md) derives
the new word at its displaced endpoint, checks all integer parities, and
proves the statement for unbounded parameters. The declaration named in
the `lean:` field, `Collatz.L973.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit are retained, and there is no independent
review, so the card stays author-recorded (tier 0).

The operation transfers `t` shortcut steps across an earlier separator.
It preserves the block's total shortcut time and number of odd steps,
while changing the intermediate clocks. Divisibility gives actual integer
parities; the positive integer endpoint then forces positivity backward.
The explicit bound controls every intermediate value when the new origin
is smaller, even when it overshoots an intermediate reference phase.

For unit displacement, the two-odd-step block can create a difference
divisible by an arbitrarily large power of three. Thus the divisibility
required for earlier inverse steps is not a nonrenewable resource under
changed words. For `s` further copied odd steps the inverse exponent
must satisfy `b>=3^(s+1)+1`; the even separator therefore has
`b-1>=3^(s+1)` shortcut steps. Repeating an input period does not
lengthen any of its cyclic separators.

The two explicit paths end one unit apart; they are not asserted to meet
at the displayed time. A later coalescence, a bounded whole past, a
periodic integer boundary and a decrease of a cycle's global minimum are
additional obligations. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/periodic_coalescence/_index|periodic-coalescence sketch]]
uses this result as a conditional local operation and records the failed
renewal tests. No instance of L526 is concluded.

The [evidence index](evidence/_index.md) gives the full command and finite
coverage. Its exact arithmetic checks accompany the proof; they do not
replace its universal quantifiers.

## Roadmap

The stated finite boundary-transfer theorem has an author-recorded proof;
independent verification remains open. The linked periodic-coalescence
route still needs a construction supplying a bounded whole past, an
accepted periodic integer boundary and the required global-minimum
decrease. The local transfer theorem supplies none of those conclusions.
