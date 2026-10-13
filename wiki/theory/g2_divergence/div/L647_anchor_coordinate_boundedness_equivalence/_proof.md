---
name: theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/_proof
desc: |
  Candidate proof of L647: the ladder-stabilization direction (A1,
  cylinder nesting, bounded-infinitely-often to eventually-constant,
  the stabilized value in every cylinder), strict Phi monotonicity
  (no i.o./all slack), NT-to-divergence through the even-step bank,
  and the B1 converse -- each step extracted from the
  moved_corner_residue_pincer route page.
tags: []
sources: []
created: 2026-07-31T09:11:32Z
updated: 2026-10-07T20:25:31Z
---

# theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/_proof

[[theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/_index|..]]

***

Notation as in the statement. **Standing: author-recorded (tier 0);
the graded review filed on the claim card is out of force while L683
and L115 read tier 0.** Every step below is extracted
from the
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/moved_corner_residue_pincer/_index|moved_corner_residue_pincer]]
route page — the consequence paragraph of its audited item 4 and the
rows that paragraph consumes — where the equivalence was verdicted in
the batch identity audit (of 2026-07-31),
carried on that page. The consumed rows
keep their own standings: A1 and B1 are tier-0 candidates (A1's
boundary case — equality does not wrap, and both bad branches are
excluded on anchor words — is classified in the route page's fences);
(MASTER) and one-class-per-prefix rest on L10(a')/L115(i), L10(a')
tier 1 and L115(i) tier 0; the forced package is a tier-0 composition.

**(1) The ladder stabilizes (bounded infinitely often forces one
realizer).** The prefix cylinders nest: a seed following the
(j+1)-prefix follows the j-prefix, and each prefix's seeds form
exactly one residue class mod `2^{N_j}` (L10(a')/L115(i)). Hence
`n_min(j+1)` lies in the j-cylinder, so `n_min(j+1) >= n_min(j)`: the
cylinder minima form a nondecreasing integer ladder. Under A1,
`Phi_j = n_min(j) + Gamma_j` with `Gamma_j > 0` on the plus lane, so
`Phi_j <= B` gives `n_min(j) < B`. If `Phi_j <= B` infinitely often,
the ladder is bounded along an infinite index set; being nondecreasing
it is then bounded everywhere (every index has a later bounded index
above it), and a bounded nondecreasing integer ladder is eventually
constant, say `= m`. The stabilized value lies in every cylinder:
`m = n_min(j)` sits in the j-cylinder for all large `j`, and by
nesting in every earlier cylinder. Hence `m` follows the word at every
prefix — one positive integer realizes the whole word. [Page: "A1 plus
the nesting of the prefix cylinders makes `n_min(j)` a nondecreasing
integer ladder bounded along an infinite index set, hence eventually
constant, and the stabilized value lies in every cylinder."]

**(2) Strict monotonicity; the criterion carries no i.o./all slack.**
`Gamma`'s increments are exactly `2^{-rho_j}(1 - (2/3)^{d_{j+1}}) > 0`
(the A1 row's increment law), and `n_min` is nondecreasing by (1), so
`Phi_j = n_min(j) + Gamma_j` is strictly increasing on every word and
`liminf Phi_j = lim Phi_j` unconditionally. On NT words
bounded-infinitely-often and bounded-eventually therefore coincide (a
monotone sequence bounded along a subsequence is bounded): the
subsequence quantifier in the criterion costs nothing. [Page: "indeed
`Phi_j` is strictly increasing on every word (`n_min` nondecreasing,
`Gamma` strictly increasing), so `liminf Phi_j = lim Phi_j`
unconditionally"; "on NT words bounded-infinitely-often and
bounded-eventually coincide by the strict monotonicity — the criterion
carries no i.o./all slack."]

**(3) Forward direction: a bounded corner word populates the kill
set.** Suppose some corner word keeps `Phi_j` bounded along a
subsequence. By (1) one positive integer `m` realizes the whole word.
On a realized word the anchor factorization is the exact identity
`x_{r_j} + 1 = (m+1) 2^{rho_j} P_j` with the even-step bank
`P_j >= 1` (every factor `1 + 1/(x_i+1)` exceeds 1 on a positive
orbit), so NT (`rho_j -> infinity`) drives `x_{r_j} -> infinity` — in
the route page's words, "the even-step bank `P_j >= 1` turns NT into
divergence" (the +1's second entry at its sign fence). The realizer's
orbit is therefore divergent, and its block word is this corner word:
NT, convergent ledger, and H2_V hold on it. Hence
`{Div and NT and H2_V and sum 2^{-rho} < infinity}` is nonempty.
Contrapositive: if the kill set is empty, no corner word keeps `Phi_j`
bounded along a subsequence. [Page: "for any word, `Phi_j <= B`
infinitely often forces one positive integer to realize the whole word
...; under NT that realizer diverges."]

**(4) Converse: B1 bounds `Phi_j` on every realized divergent orbit.**
Let an orbit with seed `n` lie in the kill set. The forced package
holds on it — finite bank `P_inf < infinity`, NT, convergent ledger,
and the anchor factorization with `P_j` increasing to `P_inf` (the
route page's held row: tier-0 compositions riding L379's f-bracket and
L325 over L683 FLOOR, with L577(C)(D)) — and its block word is a
corner word a fortiori (L577(C)/the freeze's transfer). Past `J` with
`2^{N_J} > (n+1) P_inf` the B1 threshold `(n+1) P_j < 2^{N_j}` holds
for every `j >= J`, so `0 < x_{r_j} < 3^{D_j}` and the residue is its
own positive representative: `rep_{3^{D_j}}(c_j 2^{-N_j}) = x_{r_j}`,
whence
`Phi_j = x_{r_j}/2^{rho_j} = (n+1) P_j - 2^{-rho_j} < (n+1) P_inf`.
A corner word keeps `Phi_j` bounded eventually, in particular along a
subsequence. Contrapositive: the word law forces the kill set empty.
With (3), the two sides are equivalent. [Page: "conversely B1 keeps
`Phi_j <= (n+1) P_inf` on every realized divergent orbit."] ∎

**Rendering note (H2).** The route page writes the kill set with H2
unsubscripted while its corner-word convention fixes the parameter V;
the statement here carries V fixed throughout. Neither (3) nor (4)
consumes H2 — it rides both hypothesis banks at the same V — so the
equivalence is uniform in V.

**Scope.** Plus lane only (no twin FLOOR). The `+1` enters twice:
`Gamma_j >= 0` makes `Phi_j` an upper bound for the cylinder minimum
(step 1), and the even-step bank `P_j >= 1` turns NT into divergence
(step 3). Both fail on `3x-1` — the realized 3-cycle
`5 -> 7 -> 10 -> 5` is an NT word with a convergent ledger, negative
deposits, and bank `(8/9)^j < 1`, realized and non-divergent — the
route page's exhibited break sites, reproduced in the machine gate.
