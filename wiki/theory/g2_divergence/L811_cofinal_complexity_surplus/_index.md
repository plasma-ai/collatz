---
name: theory/g2_divergence/L811_cofinal_complexity_surplus
title: Cofinal jump levels with difference-complexity surplus
desc: |
  L811: every aperiodic sign source has unbounded actual same-prime
  full and untrapped jumps with difference complexity at least6r/5-1.
  Under eventual low score, these levels have nonprincipal whole S0.
tags: []
sources: []
id: L811
statement: |
  Fix p in{5,23} and a sign sequence a_0,a_1,... that is not
  eventually periodic. Put g_j=a_j-a_(j-1) for j>=2, and let
  L_p(m) be its recurrence complexity on g_2,...,g_(m+1), with
  normalized constant coefficient and recurrence required from
  zero-based index equal to the order. Call r eligible if for
  some n>=1, L_p(n)>L_p(n-1) and r=ceil(n/2).
  There are unbounded eligible r with L_p(3r-1)>=6r/5-1.
  At each eligible r the matrix M_r[i,k]=a_(2r+1+i-k),
  0<=i<r,0<=k<=2r, has F_p rank r and has rank r+1 after
  appending its all-ones row. Define beta=log_2(243/128) and
  E_r as the maximum of 7t-beta(i+k) over i,k,t>=1 and
  sigma in{-1,1}, i+k+t-1<=3r, with
  a_(i+j)=sigma a_(i+k+j) for0<=j<t.
  If E_r<r/10 eventually, then unbounded such eligible r have
  S0={Q in Q[X]:deg Q<=2r, M_r Q=0,Q(1)=0} not equal to
  G Q[X]_(degree<=r-1) for any nonzero G in Q[X].
  More precisely, at any eligible low-score r>=3 with such a
  principal representation one has L_p(3r-1)=r; the next
  difference-complexity jump occurs at length n>=3r and yields
  an eligible t=ceil(n/2)>=ceil(3r/2) with L_p(3t-1)>t.
  If that successor is also low-score, its whole S0 is nonprincipal.
  No integral-height estimate is asserted.
status: proved
tier: 0
lean: Collatz.L811.claim
depends_on: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T12:37:18Z
---

# Cofinal jump levels with difference-complexity surplus

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L811_cofinal_complexity_surplus/_proof|_proof]]: A cross polynomial bounds each jump. A deficient post-window
complexity forces surplus at the next jump; principal whole
spaces have exact order r and therefore cannot occupy that subsequence.

***

**Standing.** Elementary author proof by Plasma AI, tier0. The
[proof](_proof.md) uses finite recurrence algebra and finite states,
without an imported recurrence-update or height theorem. The
declaration named in the `lean:` field, `Collatz.L811.claim`, exists
in the Lean corpus and passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit
of that declaration are retained, so the card stays author-recorded
(tier 0).

This supplies source-level occurrence of nonprincipal windows.
It does not bound integer kernel vectors or the degrees of a
rational order basis. The [discrepancy investigation](../../../research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/discrepancy_content/_index.md)
exhibits the latter distinction on the existing L808 window.

## Roadmap

The occurrence statement is complete at author tier0. A paid integral
selector or full short rational span on an unbounded subset of these
windows remains open. Principal rational-tail arguments remain a
separate sufficient route; this claim does not supply their noncancellation.
