---
name: research/g2_divergence/gf/pinning_package_l180/leads/ap_branch_mod3_pinning
desc: |
  Open lead: two div-corridor clauses narrow the open AP branch of
  L180's Remark-I dichotomy. L325's mod-3 lemma plus forward
  closure kill every AP with 3 not dividing d -- the AP's multiples
  of 3 would force infinitely many distinct odd orbit values
  divisible by 3 against the lemma's at-most-one; L327's per-block
  capacity prices all-odd APs to d >= 3. Survivor class: 3 | d and
  offset prime to 3 (6 | d in the all-odd case). Narrowed, not
  closed; the door's no-D2-leverage fence stands.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-10-07T20:49:06Z
---

# research/g2_divergence/gf/pinning_package_l180/leads/ap_branch_mod3_pinning

[[research/g2_divergence/gf/pinning_package_l180/leads/_index|..]]

***

**Status: open.**

**Where it points.** The
[[research/g2_divergence/gf/pinning_package_l180/doors/ap_dichotomy_indicator/_index|ap_dichotomy_indicator
door]] records the AP branch of the Remark-I dichotomy as open with no
cheap exclusion known, and notes that forward closure "produces no
second constraint". Two clauses already proved in the div corridor do
combine with forward closure into constraints: they confine any AP
{a + dn} eventually contained in a divergent orbit's value set to
differences divisible by 3 with offset prime to 3, and to differences
divisible by 6 in the all-odd case. Map: T (Syracuse odd points), the
convention on which both consumed rows are stated.

**What it rests on.** Two consumed clauses, plus forward closure of
the orbit's value set under halving.

1. *The mod-3 kill (3 must divide d).*
   [[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]]'s
   mod-3 lemma (its clause (b)) -- at most one odd point of a
   positive orbit, necessarily the first, is divisible by 3 -- kills
   every AP with 3 not dividing d. Such an AP contains infinitely
   many multiples of 3. Each is an orbit value; halving inside the
   orbit reaches its odd part, an odd orbit value still divisible
   by 3. The lemma allows at most one such odd value m0, so every
   multiple of 3 in the value set has the form m0 * 2^t: O(log X)
   numbers below X, against the AP's ~X/(3d) multiples of 3 below X.
   Contradiction -- infinitely many distinct odd multiples of 3 would
   otherwise lie in the orbit. Hence 3 | d, and then 3 does not
   divide a (a multiple-of-3 offset makes every AP element divisible
   by 3 and the same cascade fires). The one delicate step is exactly
   this finitely-many-odd-parts counting.

2. *The capacity price (all-odd APs).*
   [[theory/g2_divergence/div/L327_occupancy_criterion_capacity/_index|L327]]'s
   capacity clause (its clause (b)) -- at most 2^j/3 + 3 distinct odd
   values per dyadic block [2^j, 2^{j+1}) on any positive orbit with
   pairwise distinct odd values, a hypothesis L325's clause (a)
   supplies for every divergent orbit -- prices the all-odd case
   (a odd, d even): the AP puts 2^j/d + O(1) odd values in each
   block, so eventual containment forces 1/d <= 1/3, i.e. d >= 3, a
   second pricing of the branch. It is not independent of (1): L327's
   capacity counts odd integers prime to 3, the same mod-3 fact, and
   it removes only d = 2, which (1) already excludes. With (1), 6 | d
   in the all-odd case, by (1) and the even difference alone.

**What it does not do.** The branch is narrowed, not closed: APs with
3 | d and offset prime to 3 (6 | d in the all-odd case) survive both
clauses. The door's own fence stands untouched -- chi_O forgets orbit
order, so no direct D2 leverage follows from the narrowing as stated.
What it buys toward G2' is marginal and navigational: any future
order-reinjecting use of the dichotomy's rational branch starts from a
3-adically pinned survivor class instead of an arbitrary AP.

**Upgrade condition.** Mint as a small claim row consuming L325's
mod-3 lemma and L327's capacity clause by name, with the
odd-part-cascade counting argument written out and adversarially
checked (the finitely-many-odd-parts count is the only delicate step);
author-recorded until a fresh-context pass.
