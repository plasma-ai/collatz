---
name: g2_divergence/L419_coset_minimum_reduction/leads/ladder_step_closure
desc: |
  Lead (worth a note): the exact conductor step identity
  e_k = 2^a e_{k-1} + 3^{K_{k-1}} e' explains the ladder's observed
  recurrences as step data and gives family closure across step
  changes, including the first irregular step -- deprecating the
  13-recurrence in favor of the law. Tier-0 lead material.
tags: []
sources: []
status: open
created: 2026-07-26T07:37:13Z
updated: 2026-07-26T07:40:35Z
---

# g2_divergence/L419_coset_minimum_reduction/leads/ladder_step_closure

[[g2_divergence/L419_coset_minimum_reduction/leads/_index|..]]

***

**Status: open. Grade: worth a note.** Author-recorded, exact at all
eight consecutive certified rung pairs: with
(a, c) = (A_k - A_{k-1}, K_k - K_{k-1}) and e' := 2^a - 3^c, the
signed errors satisfy **e_k = 2^a e_{k-1} + 3^{K_{k-1}} e'**, with
gcd(D_k, D_{k-1}) = 1, gcd(D_k, 6) = 1, gcd(e', D_{k-1}) = 1
throughout. The e' sequence along the ladder is +1, -1, -139, +13,
-7153, -7153, -7153, e_6: the skip step uses the omitted
semiconvergent's error (-139 = e(11,7)); three consecutive steps share
e' = -7153 -- so any minima recurrence with those constants (the
observed 13-recurrence) is STEP DATA, not law -- and the step changes
to (a, c) = (65,41) exactly at rung (149,94), the first structural
break, precisely where the source program records the observed
recurrence and collapse lemma dying.

**Closure.** The descent's e'-twist stays inside the ± family
wherever e' equals an earlier error, and was author-verified at the
one irregular computable step: e' * e_{k-2}^{-1} lies in <2> mod
1738366812781 (discrete log found by baby-step giant-step over order
36215055468). Also structural: the order of 3 in (Z/D)*/<2> divides K
always (2^A ≡ 3^K puts 3^K in <2>), and gcd(K, I) = 1 forces 3 into
<2> -- at every computed rung the family's 3-index collapses to an
anchor translation.

**Upgrade.** Run the closure check at the (84,53) and (149,94) steps
(needs factoring 60- and 75-bit integers -- cheap); a closure failure
there forces the family to carry the e'-index explicitly, which the
pinned statement shape already permits (index-carrying). **Kill:**
none at the identity level (it is checked arithmetic); the lead dies
only in relevance if the transport route dies.

**Sign-site.** The identity is conductor arithmetic among realizer
denominators |2^A - 3^K| -- the +1's shadow -- and is the algebraic
carrier of the transport law's recursion.
