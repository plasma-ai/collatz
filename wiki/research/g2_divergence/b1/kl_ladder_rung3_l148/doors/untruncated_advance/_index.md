---
name: research/g2_divergence/b1/kl_ladder_rung3_l148/doors/untruncated_advance
desc: |
  OPEN. Keep the advanced s = 1 term instead of truncating it: the
  k = 3 system's untruncated supremum ~0.611262 agrees with
  Krasikov-Lagarias's printed gamma_3 = 0.6112620 to six decimals, as
  at k = 2, while L149's k = 4 value differs in the sixth decimal --
  the conjecture "untruncated C-native Perron value = K-L gamma_k" is
  a concrete provable-lemma target. Blocker: the monotone y-induction
  cannot consume advanced arguments; an ineffective-threshold format
  could.
tags: []
sources: []
status: open
created: 2026-07-23T21:00:00Z
updated: 2026-10-07T20:39:22Z
---

# research/g2_divergence/b1/kl_ladder_rung3_l148/doors/untruncated_advance

[[research/g2_divergence/b1/kl_ladder_rung3_l148/doors/_index|..]]

***

**Status: open.**

**The prize.** The dominant headroom over the certified
theta_3 = 149/256 is not the class system but the TRUNCATION of the
advanced term: the s = 1 branch node sits at retardation
1 - alpha < 0 (an advance), the monotone induction of Lemma H3
cannot consume arguments above its frontier, and the proof lowers
that term to a delta-retarded one. Keeping it untruncated lifts the
k = 3 spectral value by ~2.68e-2, the dominant part of the ~2.84e-2
gap from the J = 1 truncated frontier ~0.5828 to the untruncated
supremum ~0.611262; window tail ~4.1e-4 and delta lag ~1.2e-3 make up
the rest (floats, exploratory; L148's decomposition). At k = 2 the
truncation cost only ~1.6e-3 -- the k = 3 jump is structural: half of all
classes are k0 = 1 (they carry the advanced term), and their
children carry exact residues.

**The identity conjecture (a provable lemma target).** The
untruncated C-native Perron value of the k-level system matches the
gamma_k ladder of Krasikov-Lagarias 2003 (Bounds for the 3x+1
problem using difference inequalities, Acta Arith. 109; held
arXiv:math/0205002v1,
[[../library/krasikov_lagarias_2003_bounds_difference_inequalities/table_2|Table 2]],
page 16, map T) to six decimals at k = 2 and k = 3:
0.4365884 vs gamma_2 = 0.4365880 (k = 2), 0.611262 vs
gamma_3 = 0.6112620 (k = 3). At k = 4, L149's 0.689109 differs from
the printed gamma_4 = 0.6891080 in the sixth decimal place. The
printed decimals are numerical LP data, not exact suprema, so the
agreement is evidence for the conjecture, not a check of it. This is
unlikely to be numerology: both sides are Perron-type eigenvalue
problems over 3-adic class data at the same level,
and the min-over-lifts penalty is empirically ~zero at spectrum
level. Proving "untruncated C-native supremum = gamma_k" would (a)
give the C-native ladder K-L's asymptotic strength with C-native
quantifiers, and (b) localize the entire effectivity price of the
certified rungs in the truncation step alone.

**Why the door is not walled.** Nothing forbids an untruncated
format: the obstruction is the PROOF FORMAT (monotone induction on
[0, Y] windows), not the mathematics. Candidate route: replace the
sharp induction by an ineffective-threshold argument (a
Perron-Frobenius fixed point on the 18-class function system with
the advanced term kept, giving H^m(y) >= c(eps) lambda_u^{(1-eps)y}
for y >= Y_0(eps) with lambda_u the untruncated eigenvalue), then
pay the ineffectivity: the resulting floor holds for x above an
uncomputed threshold, losing K = 1. The two formats are
complementary, not competing -- the certified rung keeps effective
constants; this door trades them for exponent.

**Certificate-kill discipline.** Any claimed certificate NEAR the
untruncated supremum must survive independent sound-weight
re-derivation; a near-supremum vector is killed by any weight
perturbation (the attack that separates real feasibility from
copied tables). The certified 149/256 survives this -- see L148's
`evidence/main.py` frontier controls; a future untruncated-format
claim must ship the same control.
