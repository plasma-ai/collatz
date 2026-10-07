---
name: research/models_computation/carry_language_nonregular_l114/doors/refute_nonregularity
desc: |
  Walled door: the refutation program against non-regularity —
  lemma-by-lemma re-derivation hunting a quantifier or boundary
  hole, an independent third implementation of the separation
  matrices from the raw carry definition, extension of the fooling
  mechanism beyond the shipped horizon, and a certificate-free
  short-suffix experiment. Walled by the claim's own _proof.md: every
  prong re-derives the same lemmas, and the short-suffix experiment
  is predicted by the indistinguishability depth bound.
tags: []
sources: []
status: walled
created: 2026-07-23T17:20:00Z
updated: 2026-10-07T21:08:44Z
---

# research/models_computation/carry_language_nonregular_l114/doors/refute_nonregularity

[[research/models_computation/carry_language_nonregular_l114/doors/_index|..]]

***

**Walled** (by the claim's own [_proof](../../../../../theory/models_computation/L114_carry_language_nonregular/_proof.md):
each attack prong terminates in a re-derivation of the lemma it
targets).

**The attack design.** Refute the theorem — or its "every rig,
every C" quantifiers — where a hand proof is weakest, in four
prongs. (i) Lemma-by-lemma re-derivation hunting boundary holes:
the t = 0 vs t >= 1 boundary and the m | 2^{k+1} N possibility in
the exact-denominator induction; the integer-1 prelude boundary;
the lo = 1/2 case split of the pullback; vacuity, quantifier
order, and the prefix-closure semantics (is the dead class
nonempty?). (ii) An independent implementation of the separation
matrices written from the raw carry recurrence alone (no interval
recursion, no pullback, no shared code), required to reproduce
every accept/reject verdict by direct integer walks. (iii) Extend
the mechanism beyond the shipped horizon: if "arbitrarily large
fooling families" is real, an independent implementation must
produce strictly larger pairwise-separated families on demand —
at roughly 59 classes the separating suffixes reach length ~280,
so any hidden finite-index collapse would surface as a failed
separation. (iv) A certificate-free experiment: enumerate ALL
suffixes up to a short length over reachable carries and count the
Nerode classes they distinguish; a small count would be adverse if
the proof predicted short separators.

**Why it is walled.** Prong (i) terminates in re-derivations: the
denominator induction survives its boundaries because m is an odd
prime dividing neither 2^{k+1} nor N; the pullback case split is
exhaustive including lo = 1/2; the sign-frame lemma extends the
theorem to (5, -1) rather than weakening it. Prongs (ii) and (iii)
reproduce and extend the certificates — larger families separate
cleanly, exactly as the orbit induction demands. Prong (iv)'s
small short-suffix count is not adverse but expected: the
indistinguishability depth bound
([[theory/models_computation/L128_carry_bounded_atoms/_index|L128]],
Lemma C, two-sided-margin form, tier 0) forces a separator of two
close carries to be long wherever its two-sided margin hypothesis
holds, so shallow enumeration sees few classes. Reopening this door
requires a defect in the Myhill-Nerode assembly itself; the
assembly is three inequalities from (*) and the gap choice, and
all three have been re-derived independently. No record of this
program is retained in this repository: it is research narrative
and warrants no tier, and L114 stands author-recorded at tier 0.
