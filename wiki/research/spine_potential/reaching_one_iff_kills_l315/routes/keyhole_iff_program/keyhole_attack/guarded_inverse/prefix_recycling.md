---
name: research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/guarded_inverse/prefix_recycling
desc: |
  Replaying an actual forward prefix as an inverse word turns
  availability into an exact moving-modulus congruence with a height
  window. It gives real smaller mergers, but pd supplies no proved hit.
tags: []
sources: []
created: 2026-10-20T18:50:24Z
updated: 2026-10-20T18:50:24Z
---

# research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/guarded_inverse/prefix_recycling

This replacement for local branch selection uses the actual ordered
forward word at the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/guarded_inverse/_index|guarded endpoint \(E=4n+1\)]].
The candidate inverse is generated from a forward pd record, rather
than by enumerating a two-choice tree. The missing availability theorem
remains explicit.

## The operation and its exact test

Let \(v\) be the actual forward prefix of \(E\) through time \(h\).
Write \(a\) for its one-count, \(C\) for its literal positive carry,
and \(x=T^h(E)\). Thus
\[
3^aE+C=2^h x.
\]
For \(s\ge0\), try the inverse word \(v0^s\) at the original
endpoint \(E\):
\[
m_{h,s}=\frac{2^{h+s}E-C}{3^a}.
\]
By
[[theory/g1_tower/L827_positive_anchor_backtrace_bound/_index|L827's integer-endpoint branch lemma]],
integrality gives positivity and the actual word, with
\(T^{h+s}(m_{h,s})=E\). If the construction requires a ternary
unit at its final leaf, also check \(3\nmid m_{h,s}\).
All subsequent odd states are then ternary units.

The exact integrality and contraction conditions are
\[
2^sE\equiv x\pmod{3^a},\qquad
0<2^{h+s}E-C<3^a n.                         \tag{1}
\]
The allowed height window can equivalently be written
\[
2^sE<x-\frac{3^a}{2^h}(E-n).                \tag{2}
\]
No carry term has been omitted.

For \(a\ge1\), both \(E\) and \(x\) are ternary units.
The powers of two traverse the units modulo \(3^a\), so the
congruence in (1) gives one class of exponents modulo
\(2\cdot3^{a-1}\). The
[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_proof|terminal-completion proof in L825 supplies this elementary order calculation]].
If \(s_0\) is the least nonnegative representative, every other
representative has larger inverse height. For the unrestricted positive
predecessor problem, a prefix succeeds if and only if that least
representative passes the exact height test. With the additional
terminal-unit restriction, a divisible-by-three first value does not
license discarding later representatives inside the height window.
One can test all the finitely many \(s\) in (2), with any required
unit filter, without computing a large discrete logarithm.

The case \(a=0\) supplies no contraction: it is just an inverse
power of two. It is kept separate from the order formula.

## A successful actual pd record

Take \(n=241663\), \(E=966653\), and the actual prefix
\[
v=100111111,\quad h=9,\quad a=7,\quad C=6049.
\]
It ends at \(x=4129055\), a pd state of depth five. The whole
future pd decision is certified by the retained terminating
continuation, not by a finite unqualified lookahead.
The unpadded choice \(s=0\) gives
\[
m=\frac{512\cdot966653-6049}{2187}
 =226301<241663.
\]
Its full inverse word and the join \(T^3(E)=T(n)\) are actual.
This is a positive multiblock operation, with no unproved branch guard.

## Two different failures on the natural controls

At \(n=5871\), the successful inverse in L831 exists, but no
recycled forward prefix, with any \(s\ge0\), gives \(m<n\).
Over every prefix before \(E=23485\) first reaches 1, even the
unguarded rational value \(m_{h,0}\) is greater than \(n\).
Its minimum is
\[
\frac{48074461}{6561}>5871,
\]
at \(h=11\). Increasing \(s\) only increases it.
After the first visit to 1, the endpoint \(x\) is always 1 or 2,
and (2) is impossible because its right side is less than
\(x<E\). This proves failure over the entire forward future,
with no prefix-length or padding cutoff.

The initial controls \(25839\) and \(492783\) fail differently.
Their forward excursions create nonempty rational height windows
in (2), but no exponent inside a window satisfies the residue
condition in (1). The finite checks cover every prefix before 1
and every exponent in its exact height window; the same argument
for the later two-cycle covers all remaining prefixes.
The smaller control \(7\) has no rational height window at all.

The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/guarded_inverse/evidence/_index|evidence retains the exact words and checks both kinds of failure]].
It tests all forward prefixes, which includes every pd-record prefix.
The terminating controls fail H1 and are not counterexamples to a
whole-H1 hitting theorem.

## Post-mortem and the precise gap

This operation retains actual ordered carry, ordinary height and all
inverse guards. It therefore fixes the information loss of a depth-only
budget, but it restricts the inverse word to one harvested from the
endpoint's own future. A smaller incoming branch need not have any such
word: \(5871\) is an exact witness.

The proposed coupling would need H1 to force a pd-record prefix for
which the moving-modulus class in (1) meets the short height window
in (2). The pd score inequalities control future binary run depths.
They do not supply this congruence modulo \(3^a\), and the order
of two supplies residue access only after a potentially excessive
padding cost. The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/guarded_inverse/pd_profiles|residue-preserving profile controls]]
also prevent inferring enough inverse depth from a fixed finite profile.

No argument currently turns failure of all these exact tests into a
recurrent bounded pd depth on every tail. The remaining hitting assertion
is a sufficient condition for availability, not an established reduction
in its difficulty. It is not presented as progress merely by naming it.
Retrying this operation would need a new arithmetic law comparing its
ternary phase and height window; longer blind prefix searches would not
provide that law.

All derivations and checks are author-recorded by Plasma AI. No external
theorem carrying the H1 coupling is assumed.
