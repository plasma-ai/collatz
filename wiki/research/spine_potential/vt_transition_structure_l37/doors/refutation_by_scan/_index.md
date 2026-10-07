---
name: research/spine_potential/vt_transition_structure_l37/doors/refutation_by_scan
desc: |
  Door (walled): refute the claim by independent re-implementation
  and exhaustive congruence scan -- both signs, forward and converse
  landing classes, the exception set, partition uniqueness. The
  design is preserved as the evidence legs; it cannot succeed while
  the congruence proofs stand.
tags: []
sources: []
status: walled
created: 2026-07-23T12:04:02Z
updated: 2026-10-07T21:11:59Z
---

# research/spine_potential/vt_transition_structure_l37/doors/refutation_by_scan

[[research/spine_potential/vt_transition_structure_l37/doors/_index|..]]

***

**The approach.** Refute the claim mechanically, with no reliance on this
tree's code: re-implement t, v, Syr, and the landing-class formula
independently, then hunt for counterexamples over both signs -- (i)
forward and uniqueness for all odd |m| in range and a wide t' window;
(ii)+(iii) over all odd |n| in range; (iv) forward for every odd n
against its own (v, t') and converse over every class member in range;
(v) partition uniqueness of every n against ALL classes up to a depth
bound, exact per-period counts, and the negative-side exception set
(is -1 in some reading class? does some -1-preimage sneak into a landing
class? is any non-exceptional negative odd missed?). The attack surface
is real: an off-by-one in the modulus, a sign error at negative
arguments, or a mis-stated exception set would each produce a concrete
integer witness.

**The wall.** Honest judgment, not a theorem-brick: the hunt cannot
succeed while the arguments in [_proof.md](../../../../../theory/spine_potential/L37_vt_transition_structure/_proof.md) stand, because
every statement is a short exact congruence whose two directions are both
derived -- there is no asymptotic or generic-case gap for a counterexample
to hide in. The design is therefore kept alive rather than discarded:
`evidence/main.py` legs 1-6 ARE this attack, re-runnable by any reader
(in this tree's own code, so not the independent re-implementation the
approach describes), and leg 8 proves the harness would catch a false structure
(a shifted class formula and a false spine are both detected). A red run
of any leg reopens this door immediately.

**What survives.** The one hit this program ever produced was out of scope of
the claim as stated here and is absorbed as the
[[research/spine_potential/vt_transition_structure_l37/doors/general_map_transfer/_index|general
map transfer door]]: the scan style (systematic (a,b)-sweep) is what found that
the spine characterizes a - b = 2, which the converse half of (ii) in _proof.md
proves.
