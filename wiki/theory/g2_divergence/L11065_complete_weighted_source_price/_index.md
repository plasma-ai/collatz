---
name: theory/g2_divergence/L11065_complete_weighted_source_price
title: "Complete weighted price for one ordinary source"
desc: "The full contact tail and the same ordinary source are charged together; an actual complete-digit counterexample refutes omitting the tail."
tags: []
sources: []
id: L11065
statement: |
  Let a>b=2^t, t>=1, with a,M positive odd integers, and let
  b y_(n+1)=a y_n+M e_n be one infinite positive ordinary integer path,
  e_n in {0,1}. Put x=b/a, r=a/b, c=M/(a-b), and
  xi=y_0+(M/a)sum_(j>=0)e_j x^j. For B=sum_(i=0)^h beta_i X^i,
  set E_k=sum_i beta_i e_(k-i), S_n=sum_i beta_i y_(n-i), and
  Q=max(sum_(beta_i>0)beta_i,-sum_(beta_i<0)beta_i).
  If E_k=0 for h<k<ell and K=ell-h-1>=0, then b^K divides S_(h+1) and
  |S_(h+1)|<=xi r^(h+1)|B(x)|+c x^K Q.
  For q=a^h B(x), the sufficient price for S_(h+1)=0 is
  xi a |q|/b^ell+c Q/a^K<1. The centered price is
  |xi a q/b^ell-c B(1)/(2a^K)|+c ||B||_1/(2a^K)<1.
  The bare inequality xi a |q|/b^ell<1 is insufficient even at an
  odd-prime-selected row of the actual complete-digit source y_0=1.
status: proved
tier: 0
lean: Collatz.L11065.claim
depends_on: ["L4796"]
created: 2026-10-29T00:42:18Z
updated: 2026-11-23T20:33:20Z
---

# Complete weighted price for one ordinary source

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11065_complete_weighted_source_price/_proof|_proof]]: Complete author proof with full content, source and scope qualifications.

***

**Standing.** Complete author argument by Plasma AI, tier 0. The
[proof](_proof.md) states the exact hypotheses and establishes the result. The
declaration named in the `lean:` field, `Collatz.L11065.claim`, exists in the
Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound;
no sorry, no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, and no
independent review is retained, so the card stays author-recorded (tier 0).

**Dependency roles.** [[theory/g2_divergence/L4796_original_state_pairing/_index|L4796 supplies the integral state-pairing identity]]. The Lean proof uses L4796 for the divisibility and the tail-series solution.

**Research role.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/_index|weighted-content sketch]]
uses this result while retaining its same-source selection gap. GE_bin, both
additional literal exclusions and unrestricted L528 coverage remain open.

**How to verify.** Read the complete proof. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/evidence/_index|finite exact evidence]]
regenerates its witnesses and controls. Finite checks do not prove the missing
infinite source-selection statement.

## Roadmap

The stated identities and conditional implications are closed at author standing.
The research sketch records the separate unresolved suppliers.
