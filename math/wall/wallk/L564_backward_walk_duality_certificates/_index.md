---
name: wall/wallk/L564_backward_walk_duality_certificates
desc: |
  L564 (backward-walk duality certificates): gamma_w = c_w 2^(-A)
  mod 3^tau maps {1,2}^tau bijectively onto the classes whose
  backward walk survives tau steps; least representatives are
  monotone under left extension, so threshold pruning is complete;
  off the stems 2^tau and 2^(tau-1)1, tau >= 55 forces
  minpos > 5*10^9, with 55 optimal (tau = 54: 971546410); exact odd
  off-stem minima tabulated for 2 <= tau <= 53. Proved, tier 0; map:
  M_{3,+1}, Syracuse block form, orbit-order words.
tags: []
sources: []
id: L564
statement: |
  Work in the charter family M_{3,c} at c = +1 (odd step x -> 3x + 1,
  even step x -> x/2), in Syracuse block form on odd x, ORBIT-order
  exponent words w = (a_1, ..., a_tau) listing successive exact
  valuations. Put A_i = sum_{h<=i} a_h, A = A_tau, and the affine carry
  c_w = sum_{i=1..tau} 3^(tau-i) 2^(A_{i-1}), so that the composite
  transfer is Phi_w(x) = (3^tau x + c_w)/2^A. Write gamma_w for the
  class c_w 2^(-A) mod 3^tau and rep_m(u) for the least positive
  representative of a nonzero class modulo m. For an integer z prime to
  3 set e(z) = 2 if z == 1 (mod 3) and e(z) = 1 if z == 2 (mod 3), and
  W(z) = (2^(e(z)) z - 1)/3; the walk dies on reaching a multiple of 3.
  Restrict to the binary alphabet w in {1,2}^tau. Then:

  (1) DUALITY. gamma maps {1,2}^tau bijectively onto the classes modulo
      3^tau whose walk survives tau steps; the walk reads the letters of
      w in reverse order. Equivalently, each surviving class modulo
      3^tau has exactly three lifts modulo 3^(tau+1), of which exactly
      one dies and the other two are the two left extensions.

  (2) COMPLETENESS. Left extension pins gamma: gamma_{as} == gamma_s
      (mod 3^|s|), hence rep_{3^(|s|+1)}(gamma_{as}) >= rep_{3^|s|}(gamma_s).
      Therefore a backward tree pruned above a threshold Y discards no
      class with representative at or below Y: the pruned enumeration is
      exhaustive.

  (3) STEMS. c(2^tau) = c(2^(tau-1) 1) = 4^tau - 3^tau for every tau,
      with rep_{3^tau}(gamma) equal to 1 and 2 respectively, so both
      stems stay below every threshold Y > 2 at every depth. Their two
      off-stem left extensions have the closed-form representatives
      rep(1.2^tau) = 1 + 3^tau and rep(1.2^(tau-1) 1) = 2 + 2*3^tau.

  (4) CENSUS CERTIFICATE. For every tau >= 55 and every
      w in {1,2}^tau other than 2^tau and 2^(tau-1) 1,
      rep_{3^tau}(gamma_w) > 5*10^9, a fortiori > 10^9. The threshold 55
      is OPTIMAL: at tau = 54 the word
      122112112112211112221211212211112122112121212212111122
      has rep_{3^54}(gamma_w) = 971546410 < 10^9.

  (5) MINIMA. The least positive odd representative, minimised over
      off-stem w in {1,2}^tau, is tabulated exactly with a word witness
      for every 2 <= tau <= 53 (evidence output; at tau = 1 the two
      stems exhaust {1,2}^1, so no off-stem word exists). Restricting further to
      prefix-drift-subcritical words at c_0 = 2 (A_i <= i log_2 3 + 2
      for every i) changes the value at exactly five of those depths,
      tau = 39, 40, 41, 42, 43; at every other tau <= 53 the two minima
      coincide. Both qualifiers are therefore load-bearing and are
      stated, not assumed: "off the two stems" is what makes the
      minimum nontrivial (the 2^tau stem gives 1 at every depth), and
      the drift stratum is not inert.

  [map: M_{3,+1}; odd Syracuse block form; words in orbit order, the
  backward walk reads them in reverse]
status: proved
tier: 0
depends_on: []
created: 2026-07-27T12:31:08Z
updated: 2026-07-31T08:33:57Z
---

# wall/wallk/L564_backward_walk_duality_certificates

[[wall/wallk/_index|..]]

[[wall/wallk/L564_backward_walk_duality_certificates/_proof|_proof]]:
Proof for L564: the left-extension pin and the walk inverse give the
duality and the monotone-pruning completeness lemma; telescoping
gives the stem carries 4^tau - 3^tau and the two off-stem closed
forms 1 + 3^tau, 2 + 2*3^tau; the closed forms plus an exhaustive
pruned enumeration to depth 56 give the census certificate for every
tau >= 55 with 55 optimal.

[[wall/wallk/L564_backward_walk_duality_certificates/evidence/_index|evidence/]]:
Machine evidence for L564: the walk bijection by brute force over
every residue class modulo 3^tau, the threshold-pruned census with
the left-extension pin and representative monotonicity asserted on
every edge, the retained counts and four per-depth minima with word
witnesses, and the stem/off-stem closed forms rebuilt from the
definition alone.

[[wall/wallk/L564_backward_walk_duality_certificates/leads/_index|leads/]]:
Leads of L564: the walk-survival reformulation — clause (5)'s
census minimum re-read as the survival record of the
minimal-exponent backward walk, the residual pointwise gap as
one orbit question; the F1 off-stem census floor — clause (4)
along L548's F1 identity, flooring the f=1 end-class object and
early positions of L561's coset walk; and the four-move supply
weld — prior-art rider, L557 any-defect identification, census
as floor generator, L543-to-L199 re-base, one line to the
center gate.

[[wall/wallk/L564_backward_walk_duality_certificates/routes/_index|routes/]]: The claim's route folder: researched, actionable approaches on
the backward-walk duality's ground — currently the minima growth
law (the 3-adic Lower Bound Hypothesis with its one-defect
proving ground and the Berg–Krüppel model check). Tier-0 by
construction; one directory per idea.

***

The 2-adic and 3-adic legs of one affine identity read who *enters* an exponent
word and who *exits* it. This claim is the exit leg: the end class
`gamma_w = c_w 2^{-A} mod 3^tau` is a complete invariant of a binary word, its
backward walk is the inverse map, and the least positive representative of the
class is monotone along left extension. Monotonicity is what makes a
threshold-pruned enumeration a *proof* rather than a sample, and the two stems
`2^tau` and `2^{tau-1}1` are the only classes that stay small forever.

**The sign-site.** The `+1` of the odd step enters as the affine carry `c_w`
and never disappears: it is `gamma_w` itself at the exit, and it is the `-1`
numerator correction in the backward walk `W(z) = (2^{e(z)}z - 1)/3`. Nothing
below is sign-blind, and the minus mirror `c = -1` is out of scope here.

**Why the finite census is a theorem.** Clause (3) is the load-bearing lemma.
Once a depth's retained set is exactly the two stems and `3^tau` exceeds the
threshold, the only four candidates one level deeper are the two stems (again
representatives 1 and 2) and the two off-stem left extensions, whose
representatives are `1 + 3^tau` and `2 + 2*3^tau` — both above the threshold.
So the exhaustive finite enumeration at depths up to 56 extends to every depth,
and clause (4) is unconditional in `tau`.

**Registry provenance.** The source-registry label `L405` is provenance only
and is not a claim id. L564 is a fresh filing by reconstruction: the source
records the `tau >= 55` threshold and the exception count but names neither
stem and exhibits no table. Clause (4) confirms the source's wording, names the
two stems, shows the threshold optimal, and strengthens `10^9` to `5*10^9`.

## Roadmap

- [x] Independent fresh-context adversarial verification ran
  (verify pool, lot 3): refuted-as-stated on clause (5)'s tau = 1
  boundary (no off-stem word exists at tau = 1) and a false
  3^19-vs-5e9 inequality in clause (4)'s proof (the corrected 3^21
  bound preserves the clause); repaired in place — clause (5) now
  starts at tau = 2, clause (3)'s threshold consequence is qualified
  to Y > 2, and the proof carries the corrected certificate. The
  REPAIRED statement's independent re-verification has not run; the
  row stays tier 0.
- [ ] Extend the certified odd-minima table past `tau = 53` (needs a higher
  threshold; `tau = 54`'s off-stem odd minimum already exceeds `5*10^9`).
- [ ] Settle the separate both-parity scan over `3 <= z <= 10^9` and its
  maximum-death-depth statement, which is not this claim.
- [ ] Extend the duality to wider alphabets, where `w -> gamma_w` is not
  injective and the repaired `(end class, excess pattern)` injection is needed.
