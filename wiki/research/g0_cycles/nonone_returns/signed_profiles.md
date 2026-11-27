---
name: research/g0_cycles/nonone_returns/signed_profiles
desc: "A paired-rank consumer for full-conductor signed heights, with complete rational tests and an exact binary restriction."
tags: []
sources: []
created: 2026-10-28T03:49:12Z
updated: 2026-10-28T03:49:12Z
---

# research/g0_cycles/nonone_returns/signed_profiles

***

Let $e$ be the primitive exponent word of one positive paired source,
with counts $(K,A)$ and full cancellation divisor
$G=\gcd(\Delta,\rho(e))$. For a cyclic integer height profile H
normalized to minimum zero, require

$$
f_i=e_i+H_{i+1}-H_i\ge1.
$$

The exact numerator identity is

$$
2^{H_0}(\rho(f)-\rho(e))
=C_H=\sum_i3^{K-1-i}2^{B_i}(2^{H_i}-2^{H_0}).
$$

Thus $G\mid C_H$ is full target admission. For an ordinary source
$G=\Delta$, and the target is an ordinary positive native cycle.
This last use of one complete ordinary source cannot be replaced by
an open prefix, rational calibration or separate prime choices.

## Rank consumer

The paired source is binary and has $b(e)=A-K$. At the same counts,

$$
b(f)=A-K-\sum_{f_i\ge3}(f_i-2).
$$

An exponent at least three therefore gives strict block loss when the
target is primitive. A proper target period already lowers its
primitive excess. The source has $A<2K$, excluding a target which
is merely a presentation of the trivial ordinary cycle.
This consumer does not require $C_H<0$: that inequality controls
the starting value at a chosen cut, which is a different comparison
from the original primitive rank.

Put $H_q=2$, $H_0=1$, and initially $H_i=1$ elsewhere. Choose
$q\ge1$ with $e_{q-1}=e_q=2$, so the upward pulse forces
$f_{q-1}=3$. Keep $H_{q+1}=1$. Later use $H_i=1-V_i$ with
$V_i\in\{0,1\}$; a transition $V_i=0,V_{i+1}=1$ is legal only
when $e_i\ge2$. The signed charge is

$$
C_H=2W_q-\sum_iV_iW_i,\qquad W_i=3^{K-1-i}2^{B_i}.
$$

Constructing a legal tail with the specified residue $2W_q$ modulo
the full G would give a strict rank target. A suffix with weight
greater than $2W_q$ can additionally force a smaller starting value,
but it cannot force the residue. The tested finite construction keeps
the last bit and the accumulated residue; transitioning to a chosen
bit adds its full weight modulo G, and illegal transitions are removed.
Backtracking yields the complete target word, which is replayed
independently from its full numerator.

## Complete rational first tests

The retained negative-charge witnesses have the following ranks:

| Paired source | Full G | Source rank | Target primitive rank |
|---|---:|---|---|
| S2 | 2435041 | (34,34) | (34,29) |
| V7 | 7 | (34,34) | (34,31) |
| $0^2 2^5 11$ | 931 | (18,18) | (18,15) |
| $0^4 2^8 11$ | 7 | (28,28) | (28,26) |
| $0^5 2^{11}11$ | 7 | (36,36) | (36,34) |

The source words, profiles and full target words are retained in
`evidence/assets/signed_profile_words.json`, including variants
without the charge-sign condition. S2 and V7 refer to the complete
labels stated in the
[[research/g0_cycles/nonone_returns/repayment_limits|calibration account]].
Their success here does not alter V7's rejection by the two original
dictionaries.

A simpler binary profile gives a strict target on source20: at source
word $(2,2,2,2,1,1)$, heights $(0,1,0,1,0,0)$ yield target
$(3,1,3,1,1,1)$, starting751/59 and rank $(4,2)$ instead of
$(4,4)$. The starting value increases at that cut, illustrating why
the rank construction need not impose negative charge.

The complete
[[theory/g0_cycles/L8617_binary_height_selector/_index|binary-profile counterexample and three-height repair]]
uses source011211 with full $G=91595$, not a square-free or
selected-prime substitute. All admitted binary profiles have equal
primitive rank, including possible repeated-target checks. The
explicit height-two repair has target rank $(12,9)$.

## Scope and controls

The full-conductor and rank implications are author-recorded proofs;
the displayed rational witnesses and finite binary classification are
exact author computations. There is no coverage theorem for any fixed
height range, no ordinary countercycle and no proof of the paired win.
The full source must force an admitted profile, or a different complete
return must construct the target. The consumer alone supplies neither.

The strict block identity assumes a binary source, multiplier three,
positive unit forcing and $\Delta>0$. The native positive3x-1
cycles through5 and17, positive5x+1 cycles through13 and17, and
negative3x+1 cycles through-1,-5,-17 retain their own forcing and
word data. They are replayed explicitly and are excluded by none of
these conditional statements. Enlarging a finite profile range does
not establish a uniform supplier for ordinary sources.
