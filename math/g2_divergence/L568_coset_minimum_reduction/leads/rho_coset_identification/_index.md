---
name: g2_divergence/L568_coset_minimum_reduction/leads/rho_coset_identification
desc: |
  Open lead: the claim's ladder, reconstructed from the
  ladder_step_closure e'-sequence and its evidence's D_prev data,
  shares with L337's convergent ladder the rungs (3,2), (8,5),
  (19,12), (65,41), (84,53); there N5 makes the hover coset the
  <2>-coset of the rung word's cycle numerator rho, whose rotation
  orbit is a <2,3>-orbit -- a windowed floor at a shared rung also
  floors cycle-equation residues, paying G2' and G0 at once.
  Tier-0 lead material.
tags: []
sources: []
status: open
created: 2026-07-28T09:00:00Z
updated: 2026-07-28T09:00:00Z
---

# g2_divergence/L568_coset_minimum_reduction/leads/rho_coset_identification

[[g2_divergence/L568_coset_minimum_reduction/leads/_index|..]]

***

**Status: open.** The claim's nine-rung ladder and G0's necklace
ladder are two different ladders sharing five rungs -- and at the
shared rungs the hover coset is the <2>-coset of the cycle
equation's own numerator. Reconstructed exactly from the
[[g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure/_index|ladder_step_closure
lead's e'-sequence (+1, -1, -139, +13, -7153, -7153, -7153, e_6)]],
the (149,94) endpoint, and -- the sequence plus endpoint alone
admit two reconstructions -- this claim's own evidence D_prev data
(main.py's RUNGS: (8,5) carries D_prev = 5 = D(5,3), (5,3) carries
D_prev = 1 = D(3,2)), matching the transport spine of
[[g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/_index|the
transport_window_induction route's Rung convention (the list
carrying the step-error sequence)]], the rungs are (3,2), (5,3),
(8,5), (19,12), (27,17), (46,29), (65,41), (84,53), (149,94) -- a
mediant-generated, semiconvergent-bearing ladder ((149,94) =
(84+65, 53+41) is not a convergent of log2 3) -- whereas the
standard-word ladder of
[[g0_cycles/L337_necklace_gcd_package/_index|L337, whose closed
forms N1/N5/N5-general/N6 are proved in-tree at its recorded
standing (author's tier 0, adversarial pass owed)]] sits at the
convergents (1,1), (2,1), (3,2), (8,5), (19,12), (65,41), (84,53),
(485,306). Shared rungs: (3,2), (8,5), (19,12), (65,41), (84,53);
shared consecutive pairs: exactly ((8,5),(19,12)) and
((65,41),(84,53)).

**The identification, literal at the shared pairs.** At a shared
consecutive pair N5 reads rho_k == (-1)^k 2^{p_k+p_{k-1}-2}
D_{k-1}^{-1} (mod D_k): the RECURSIVE DOMAIN transport coset
+-3^b (D_{k-1})^{-1}<2> IS -- up to the explicit sign and the
3-power translate the ladder_step_closure lead records collapsing
into <2> at every computed rung -- the <2>-coset rho_k<2> of the
Bohm-Sontacchi numerator of the rung word. Author-checked in exact
integers at both pairs, in index-free form:
rho_k * D_{k-1} == +2^25 (mod 7153) at the (19,12) rung and
== +2^147 (mod 40432553845953101497907) at (84,53), the exponent
p_k + p_{k-1} - 2 in both cases. Extending the identification
across the semiconvergent rungs is the proposal, and N1 arms it:
the word-universal bilinear law
D(uv) = 3^{|v|} D(u) + 2^{E_u} D(v), instantiated at a rung's step
decomposition (u the step word with E_u = a, |u| = c; v the
previous rung word), is the conductor step identity
e_k = 2^a e_{k-1} + 3^{K_{k-1}} e' verbatim -- already recorded on
the ladder_step_closure lead -- so the mediant rungs' conductors
and numerators obey the concatenation calculus off the convergent
ladder too.

**Rotations land in the BOTH PRIMES cap.** rho obeys the same
bilinear law, whence rho(vu) == 3^{-|v|} 2^{E_v} rho(uv)
(mod D(w)) for any split w = uv (gcd(D, 6) = 1 on the family) --
consistent with
[[g0_cycles/L117_rotation_identity_catalog/_index|L117's (R1),
whose mod-D form makes the rotation orbit a multiplicative
<2,3>-orbit mod D (proved, tier 1)]] -- so every rotation of the
rung word's numerator lives in the single coset rho<2,3>,
precisely the joint <2,3>-coset-minimum cap the BOTH PRIMES clause
names. A windowed coset-minimum floor at a shared rung is
therefore simultaneously a floor on |cycle-equation residues| over
all rotations of the rung word: one repulsion increment pays the
[[g2_divergence/L568_coset_minimum_reduction/doors/windowed_minimum_bound/_index|windowed_minimum_bound
door]] and the cycle side at once --
[[g0_cycles/L367_rc0_statement/_index|RC-0's (U7) conductor sieve
clause consumes the same residue closed forms]] on the road to
[[spine_potential/L526_no_nontrivial_t_cycles/_index|the G0 kill
L526]]. For the door's opening move, N5-general -- rho at any
deeper level, reduced at a shallow conductor, is exactly linear in
rho_i with a pure 3-power coefficient -- is the general transport
form the door names, and N6's cross-level gcd law
gcd(D_i, D_j) | gcd(2^d - 1, 3^d - 1) is proved arithmetic for the
chain structure behind the pinned statement's chain-deduped pooled
null.

**Upgrade.** Check D_{k-1}^{-1}<2> = rho_k<2> against this claim's
evidence tables at all eight certified consecutive rung pairs
(exact integers, cheap) -- the first spine pair ((3,2),(5,3)) is
degenerate (D_{k-1} = 1, the coset check trivial) -- then file the
identification as the transport-recursion claim the
windowed_minimum_bound door requests, with N5/N5-general as the
cited engine. **Kill:** the shared-pair identification is checked
arithmetic (N5 plus the recorded 3-collapse); the lead dies in
relevance only if the windowed bound arrives by a mechanism blind
to the rung word's rotations, or if the semiconvergent extension
fails and no shared rung is wall-relevant.
