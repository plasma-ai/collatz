---
name: theory/g0_cycles/L901_inverse_transfer_potential_obstruction
desc: |
  A positive odd inverse-transfer operator cannot have the required
  contraction with a power weight and finitely many residue or rational
  pole labels. The exact lower threshold exceeds the coarse consumer's
  exponent; this obstructs the certificate class, not the cycle target.
tags: []
sources: []
id: L901
statement: |
  For 0<p<1 let b=1-p, sigma=-log_2(b), and define on positive
  odd integers (P_p V)(n)=sum_{a>=1, 3 divides 2^a n-1}
  3p b^(a-1) V((2^a n-1)/3). Let M>=1 be an integer,
  c_0,...,c_(M-1)>0, s real, and let a finite list of distinct
  rational numbers rho_j with denominator prime to 3 contain no
  positive odd integer. For d_j,tau_j>0 put
  V(n)=(n+1)^s c_(n mod M)(1+sum_j d_j 3^(tau_j v_3(n-rho_j))),
  allowing the list to be empty. If a finite lambda>0 satisfies
  P_p V(n)<=lambda V(n) for every positive odd n, then the list
  does not contain -1, s<sigma, and
  lambda>3p(2/3)^sigma=3^beta(p), where
  beta(p)=1+log_3(p)+(log_2(3)-1)log_3(1-p).
  For p=1/(log_2(3)+1/(600000 ln(2))) and
  alpha=1-h_2(p)/(p log_2(3)), one has
  beta(p)-alpha=-ln(1-p)/(600000 ln(2) ln(3))>0.
status: proved
tier: 0
lean: Collatz.L901.claim
depends_on: []
created: 2026-10-21T05:29:39Z
updated: 2026-11-05T19:35:16Z
---

# theory/g0_cycles/L901_inverse_transfer_potential_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L901_inverse_transfer_potential_obstruction/_proof|_proof]]: Large inverse jumps impose an upper power exponent, while positive
integers approaching -1 impose a conflicting contraction threshold.
A pole at -1 propagates to infinitely many other rational addresses.

***

**Statement and scope.** The frontmatter specifies the complete
certificate class. The valuation is the usual exponent of three
in a nonzero rational number; the exclusion of positive odd poles
makes `V` finite on its domain. Every summand uses an actual
positive odd predecessor of the literal map
`U(x)=(3x+1)/2^(v_2(3x+1))`. Infinite sums may equal infinity,
in which case the hypothesized finite upper bound fails.

**Standing.** This is a complete author-recorded proof by Plasma AI,
tier 0, with no independent verification. The declaration named in the
`lean:` field, `Collatz.L901.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
card stays author-recorded (tier 0). It does not refute the
coarse BULK estimate, a general positive potential, or L526.

**Significance.** The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/inverse_renewal|inverse-trajectory
attempt]] would exclude cycles from a positive potential at a
factor below `3^alpha`. This theorem decides that its finite
residue/pole ansatz cannot supply such a factor. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/coarse_bulk|coarse
consumer]] explains the exponent and its full-target role.

**How to verify.** Read the elementary
[proof](_proof.md), particularly the positive integer sequences
approaching the negative rational poles and the separate convergence
requirement from arbitrarily large inverse exponents. The argument
has no external theorem, census, or cached computation as a premise.

## Roadmap

The stated obstruction is proved at author standing. An unrestricted
potential or a conditioned first-return estimate remains open and
is not excluded by this result.
