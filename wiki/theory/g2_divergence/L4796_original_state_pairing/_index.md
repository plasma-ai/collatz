---
name: theory/g2_divergence/L4796_original_state_pairing
title: "Original-state pairing and guarded nonzero certificates"
desc: "An exact state pairing retains the integer modulus, bounds all real tails and certifies nonzero values only with actual future guards."
tags: []
sources: []
id: L4796
statement: |
  Let a>b=2^t with a odd and t>=1, and M a positive odd integer.
  Let y_0,...,y_m be ordinary integers with b y_(n+1)=a y_n+M e_n,
  e_n in {0,1}, and let 0<=d<m. For B=sum_(i=0)^d beta_i X^i in Z[X],
  put F=sum_(n=0)^(m-1) e_n X^n, A=(BF)_(<=d),
  E_n=sum_i beta_i e_(n-i), and S_n=sum_i beta_i y_(n-i).
  Then J=a^d(M A(b/a)+a y_0 B(b/a))=b^(d+1)S_(d+1).
  If E_n=0 for d<n<m, then b^(m-d-1) divides S_(d+1).
  If the same path is integral through m+q, define
  D_q=sum_(j=0)^(q-1) a^(q-1-j)b^j E_(m+j). Then
  b^q S_(m+q)=a^q S_m+M D_q; D_q not congruent to 0 modulo b^q
  implies J!=0. On an infinite integral extension these tests eventually
  certify every nonzero S_m.
  On an infinite positive path put x=b/a, r=a/b, c=M/(a-b),
  xi=y_0+(M/a)sum_(n>=0)e_n x^n. Then
  |S_(d+1)| <= |xi r^(d+1)B(x)-(c/2)B(1)|+(c/2)||B||_1
  <= xi r^(d+1)|B(x)|+c||B||_1.
status: proved
tier: 0
lean: Collatz.L4796.claim
depends_on: []
created: 2026-10-28T20:30:00Z
updated: 2026-11-23T20:33:20Z
---

# Original-state pairing and guarded nonzero certificates

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4796_original_state_pairing/_proof|_proof]]: Complete author proof of L4796, with its exact scope and integrality requirements.

***

**Standing.** Complete author argument by Plasma AI, tier 0. The
[proof](_proof.md) supplies the deductions. The declaration named in the
`lean:` field, `Collatz.L4796.claim`, exists in the Lean corpus and passes the
axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and no independent review is
retained, so the card stays author-recorded (tier 0).

**Research role.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/degree_filtration|degree-filtered construction]]
uses this intermediate result while retaining its original-source height gap.
Neither GE_bin nor L528 is settled.

**How to verify.** Read the full proof. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/evidence/filtered/_index|finite exact evidence]]
checks the retained instances and counterexamples; it is not an infinite
coefficient-height theorem.

## Roadmap

The exact identities, bounds and guarded certificate are closed at author
standing. Constructing a nonzero row below the forced modulus remains open.
