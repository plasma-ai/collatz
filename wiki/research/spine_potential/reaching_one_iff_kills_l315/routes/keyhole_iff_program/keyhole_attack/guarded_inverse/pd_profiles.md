---
name: research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/guarded_inverse/pd_profiles
desc: |
  Initial pd profiles coexist with arbitrarily deep ternary inverse
  obstructions or with an explicit successful multiblock merger.
  Finite profile information alone cannot fund inverse odd depth.
tags: []
sources: []
created: 2026-10-20T18:50:24Z
updated: 2026-10-20T18:50:24Z
---

# research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/guarded_inverse/pd_profiles

The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/guarded_inverse/_index|availability sketch]]
needs a link from the whole H1 tail to an actual contracting inverse
at \(E=4n+1\). One proposed intermediate law would assign sufficient
inverse odd depth from a finite initial pd profile. The construction below
rejects that law, even when each initial pd decision is certified against
the whole future.

## Prescribing the ternary phase independently

[[theory/g1_tower/L830_ternary_prescribed_pd_completion/_index|L830 realizes a fixed finite profile in every class modulo \(3^A\)]].
For a word \(v\) beginning with one and having \(O\ge3\) ones,
use \(3(O+A)\) appended zeros. A binary cylinder congruence and the
chosen ternary congruence determine a positive natural seed \(E\).
The post-padding endpoint is at most \(3^{O+A}\). This gives the
whole-future score bound
\[
2^{3d(T^kq)-2(3(O+A)+k)}
\le8(27/64)^{O+A}(27/32)^k<1.
\]
Hence the pd inventory through \(v\)'s end depends only on \(v\),
regardless of the prescribed ternary residue.

To impose the elementary minimum-seed restrictions, fix \(d\ge2\)
and choose
\[
v_d=100\,1^{d-1}\,0\,1^d.
\]
This is a word of length \(2d+3\) with \(2d\) ones. Its binary
cylinder has \(E\equiv5\pmod8\), so \(n=(E-1)/4\) is a positive
odd integer. The join \(T^3(E)=T(n)\) shows that the word of \(n\)
begins \(1^d0\,1^d\), followed by the certified padding.
Its initial depth is exactly \(d\), its first even gap is one, and
time zero is pd: the second peak has score \(d-2<3d\), and the
padding bound controls every later score.

For any \(A\ge1\), prescribe \(E\equiv1\pmod{3^A}\).
Then \(3^A\mid n\). The
[[theory/g1_tower/L827_positive_anchor_backtrace_bound/_index|positive-anchor bound of L827]]
gives, for every integral inverse word at \(E\) with at most \(A\)
odd steps, the stronger inequality \(m\ge4n+1\).
It allows any number of even steps and any number of odd blocks.

The chosen \(d\), word \(v_d\), and whole-future pd decisions within
that word do not change when \(A\) increases. Thus no finite integer
budget assigned solely to that fixed finite profile can guarantee a
smaller inverse. More generally, the same argument applies to any fixed
eligible word whose initial finite data a proposed budget reads.

This is not a new attempt within the already excluded fixed-depth
class. It is a test of the proposed adaptive budget's information:
after its finite profile has fixed its budget, the independent ternary
congruence can put the endpoint beyond that budget.

## The same profile also admits successful inverse phases

The exponent word in
[[theory/g1_tower/L831_greedy_inverse_trap/_index|L831's successful multiblock inverse]]
has \(a=12\), \(H=17\), and \(C=651089\). For
\(n=5871+531441t\), \(t\ge0\), it gives
\[
m=\frac{524288n-520017}{531441}
 =5791+524288t<n.
\]
Integrality and the positive endpoint give the actual word. If \(n\)
is odd, its endpoint \(4n+1\) has the required join with \(n\).
Prescribing \(n\equiv5871\pmod{3^{13}}\) also ensures
\(m\equiv1\pmod3\); every other odd state on the inverse path is
a ternary unit because it follows an actual odd branch.

Apply L830 to the same \(v_d\), now prescribing
\(E\equiv23485\pmod{3^{13}}\). The resulting \(n\) is odd,
has exactly the same specified pd profile, and belongs to this
successful merger class. This is an actual smaller-predecessor operation,
not a congruence without a height inequality.

Thus the initial profile can coexist both with a successful inverse and
with an obstruction through any assigned finite inverse odd depth.
The latter controls do not assert that all deeper inverses fail.

## Post-mortem and remaining obligation

The failed step was converting initial pd depths or their record times
into enough inverse odd depth without reading the ternary phase.
The forward parity cylinder is binary; coprime ternary information remains
free even after the infinite future comparisons defining those initial
pd decisions have been certified. Increasing a profile-dependent finite
budget does not fix this mismatch.

A policy may instead use the actual seed's height and ternary digits,
or continue consuming unbounded forward information. Those alternatives
are outside this obstruction. For a fixed natural seed,
\(v_3(n)\) is finite, so H1 might still force success after a genuinely
unbounded adaptive search. The construction supplies neither that
implication nor its negation.

These are author-recorded deductions by Plasma AI from L830, L827 and
L831, all at tier 0. The precise consumer obligation advanced is a
necessary information requirement for the availability argument; no
natural H1 seed has been excluded by the profile comparison.
