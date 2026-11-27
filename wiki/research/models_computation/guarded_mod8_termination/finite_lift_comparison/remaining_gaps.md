---
name: research/models_computation/guarded_mod8_termination/finite_lift_comparison/remaining_gaps
desc: "Actual wall supply, accepted boundaries and the direct positive-integer recurrence remain open."
tags: []
sources: []
created: 2026-10-25T02:32:00Z
updated: 2026-10-25T02:32:00Z
---

# research/models_computation/guarded_mod8_termination/finite_lift_comparison/remaining_gaps

The exact finite test covers four walls
sigma_K=(110)^K 10, K=3,4,5,7. Each has a>2^m, cyclic 111 avoidance,
gcd(D,6)=1, and b nonzero modulo 3. The script constructs a finite positive
unit numeral and verifies four complete parity periods and their guards,
computes the exact binary period of -b/D, checks the common reset Q occurs,
and enumerates the complete joint period. Logarithm bounds are certified
by integer powers. Each binary period is below 10^7.

| K | Binary period | Joint period | Negative 1->2 cells | Negative pooled 2->1 cells | Maximum f/a, 1->2 | Maximum f/a, 2->1 |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 138 | 828 | 564 | 498 | 350/23 | 735/46 |
| 4 | 3298 | 19788 | 846 | 606 | 7875/3298 | 11025/3298 |
| 5 | 720 | 2160 | 855 | 525 | 175/24 | 49/4 |
| 7 | 594604 | 1783812 | 360 | 252 | 174825/148651 | 174195/148651 |

Here “negative” is certified at the UPPER logarithm bound, not merely
nonpositive at a lower bound. The allowed ratios range only from about
1.0086 to 1.0337. All four fail. K5 is especially instructive: its
denominator 46075 has a much shorter actual binary period, 720. Increasing
the parity-word length does not by itself improve a reader's statistics.

These four failures do not refute an asymptotic averaged-discrepancy
theorem. They do refute any assertion that the named small-wall sample
already supplies a generally positive bracket or that larger K monotonically
repairs it. K8 remains the demonstrated wall for Proposition J.

The exact remaining claim needed for a class-wide obstruction is:

    For every fixed finite family of the allowed diagonal readers,
    there is a cyclic 111-free expanding Collatz parity wall whose
    actual binary tail reaches each minimum ideal and, at its actual
    compatible configurations, satisfies all relevant pooled brackets

        log2(3^k) a_d - m f_(eta,d) > 0.

This claim is **unknown here**. Proving it requires control of the actual
numerator cosets and periods of b/(3^k-2^m), together with the specified
finite reader, not just density of unrestricted words or separate
unweighted digit frequencies. The theorem needed by the proposed averaging
route is an averaged bound which yields at least one simultaneous positive
margin; no unconditional estimate supplying such walls is proved here.

[[theory/models_computation/guarded_mod8/L1236_fixed_denominator_joint_bracket_failure/_index|L1236 exhausts the fixed-denominator numerator test at (16,25)]]. Parity rotations must be retained until their actual <2>-cosets have been classified. [[theory/models_computation/guarded_mod8/L1235_large_order_finite_reader_normality/_index|L1235 replaces full-order prime normality by a sufficient large-order condition on reduced composite denominators]]. The remaining arithmetic input is an admissible sequence satisfying that order condition and a fixed growth allowance.

The other open interfaces have not disappeared behind this reduction:

* For GAP K/GAP 1, the missing input is an allowed endpoint and an accepted
  free template whose coefficient remains nonzero after the SAME common
  leading and low boundary words. An unrelated accepted path, or a
  syntactically nonzero crossing matrix, does not supply it. The zero
  value is an immediate counterexample to an unqualified relevance claim;
  the retained arithmetic masks provide nonzero but irrelevant examples.
* For GAP 2, L1217's killed interior has H0=2S and H1=0. The word
  1 0^ell 1 has weight 2^ell and iid probability 2^(-ell-2), so for
  a prescribed S3 state its expected contribution is 1/24 for EVERY
  ell. The infinite weighted wait sum diverges. The missing replacement
  is a comparison that controls these accumulated contributions without
  invoking the bounded-product resolvent. The new Rees proof does not do so.
* For GAP 3, a natural or ordinal upper outside the proved class still
  needs exact boundedness on the selected support or an effective bound
  on its available drops. The family (1,0)>lex(0,N)>...>lex(0,0)
  shows why arbitrarily long finite lower chains are insufficient.
* For GAP 4, the exact remaining arithmetic problem is to exclude an
  infinite positive odd-integer path

      nu_(j+1)=(3^(2a_j+1) nu_j+1)/2^(3a_(j+1)+2),
      a_j in {5,6}.

  Every indicated quotient must be a positive odd integer. Periodic
  block codings give negative rational fixed points, but this imposes
  no proved obstruction on an aperiodic positive integer path. In the
  corresponding expanding real recurrence the positive initial-value
  boundary term cannot be dropped. This input is unknown here, not
  refuted by the periodic calculation.

Every comparison here consumes L1222's finite positive integer numerals,
prime to three, with every required intermediate guard outside E4. The
negative rational center only prescribes finitely many low digits. The
tail counts are those of that actual center, not an unrelated multiplicative
coset. Return-word insertions concern coefficient positivity, never the
existence of an infinite positive orbit.

The finite-automaton contraction theorem applies to arbitrary bit words,
including control encodings. Its application to Collatz uses the specified
positive expanding walls and their strict brackets. No termination
certificate is produced for 3x-1 or 5x+1. The positive control cycles
5->7->10 and 17->43->108->54->27->68->34 remain uncertified.

The whole target still needs a sound successful deletion sequence (or a
different direct proof). The implications held here are obstructions to
specified potential classes, not the conjecture and not its negation.
