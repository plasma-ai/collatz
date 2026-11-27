---
name: theory/g2_divergence/L805_long_prefix_first_failure_selector
title: A long exact recurrence prefix suffices for first-failure selection
desc: |
  L805: a first unit discrepancy after a sufficiently long exact
  recurrence prefix gives an actual complexity jump and an integral
  modular escape of height at most 2^((9/2)r), without minimality.
tags: []
sources: []
id: L805
statement: |
  Let p be5 or23, L>=1, N>=2L+2, r=floor(N/2), and let
  a_0,...,a_(3r) be signs. Set F=sum_(j=0)^(3r) a_j X^j and
  g_j=a_j-a_(j-1), j>=2. Write L_g(m) for the least order of a
  normalized linear recurrence over F_p on g_2,...,g_(m+1);
  an order-h recurrence is required from its h-th zero-based term.
  Suppose G in Z[X] has 1<=deg G<=L+1, G(1)=0, p does not divide
  G(0), [GF]_j=0 for L+2<=j<N, and p does not divide [GF]_N.
  Put s=2r+1-N, W=||G||_1, d_i=[GF]_(N+i)/2 for0<=i<r,
  d=d_0, D_0=|d|, and D[i,j]=d_(i-j) for i>=j and0 otherwise.
  The d_i are integers and d is a unit modulo p. Suppose either
  (A) W<=16, or (B) r>=4, 1<=D_0<=16, W^2<=2^r and the
  integers T_0=0, T_i=16T_(i-1)+|d_i|D_0^(i-1) satisfy
  T_i<=16^i-D_0^i for every1<=i<r.
  For M_r[i,k]=a_(2r+1+i-k), 0<=i<r, 0<=k<=2r,
  put h=M_r e_0, v=adj(D)h and
  Q=2d^r-X^s G sum_(j=0)^(r-1) v_j X^j.
  Then Q is integral, deg Q<=2r, M_r Q=0,
  ||Q||_infinity<=2^((9/2)r), and Q(1)=2d^r is nonzero modulo p.
  Moreover L_g(N-2)<=L<N-1-L<=L_g(N-1), so N_1=N-2 is an actual
  jump with prescribed level ceil((N_1+1)/2)=r, and M_r and its
  appended all-ones row have F_p ranks r and r+1 at this same level.
  No minimality of the supplied recurrence or equality between its
  degree and the difference complexity is required.
status: proved
tier: 0
lean: Collatz.L805.claim
depends_on: []
created: 2026-10-21T01:10:15Z
updated: 2026-11-05T19:35:16Z
---

# A long exact recurrence prefix suffices for first-failure selection

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L805_long_prefix_first_failure_selector/_proof|_proof]]: A cross polynomial turns a long exact prefix and a unit discrepancy
into an actual jump without minimality. An integer triangular pivot
constructs the same-level escape and bounds every coefficient.

[[theory/g2_divergence/L805_long_prefix_first_failure_selector/evidence/_index|evidence/]]: Check long-prefix selection without minimality, a sharp length
control, a qualifying transient obstruction at r=8192, and its
later actual integral selector of height383 at r=12288.

***

**Standing.** Elementary author proof and exact finite controls by
Plasma AI, tier 0. No independent verification is recorded. The proof
is self-contained; it uses no external recurrence-update theorem or
geometry-of-numbers estimate. The declaration named in the `lean:`
field, `Collatz.L805.claim`, exists in the Lean corpus and passes the
axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit are retained, so the tier stays as
recorded.

The first-failure construction in
[[theory/g2_divergence/L804_first_failure_modular_selector/_index|L804]]
is a special case. Here L is an order allowance, not necessarily the
minimal order or deg G-1. The prefix may contain a finite transient,
and G may be a nonminimal integer multiple. The exact zero equations,
the length threshold and both modular unit hypotheses remain essential
inputs. A modular recurrence alone is not an exact integer recurrence.

For an infinite source that is not eventually periodic, suppose inputs
(L,G,m) with m>=2L and [GF]_j=0 for L+2<=j<=m+1 occur at unbounded
lengths m. Each G has a finite first later failure N. If its discrepancy
is a unit modulo the specified prime and either (A) or (B) holds there,
the theorem selects unbounded actual levels with this single c=9/2.
If E_r<r/10 eventually, those selected levels are also low-score.
The theorem does not assert that these inputs occur for every source.

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/transient_selection|transient
investigation]] gives a literal qualifying r=8192 window with an
unavoidable direction above2^(5r), complexity8192 but minimal connection
degree8191, and a later qualifying r=12288 selector of height383.
Its whole integer quotient and all qualifications are reconstructed by
the evidence entry point. These finite tests do not prove the universal
unbounded-level hypothesis.

## Roadmap

The conditional selector is complete at author tier0. The remaining
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/first_failure_selection|source-arithmetic
alternative]] must force long exact recurrence inputs meeting the
first-failure budget, or short full rational spans, at unbounded levels.
