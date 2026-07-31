---
name: g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence
desc: |
  L647 (anchor-coordinate boundedness equivalence): the moved-corner
  kill {Div and NT and H2 and convergent ledger} = empty is
  EQUIVALENT to the computable word law "no corner word keeps the
  anchor coordinate Phi_j bounded along a subsequence" -- Phi_j <= B
  infinitely often stabilizes the cylinder-minimum ladder n_min(j)
  to one positive realizer of the whole word, which NT drives
  divergent; conversely B1 pins Phi_j <= (n+1) P_inf on every
  realized divergent orbit. Free of the coherence lemma; Phi_j
  strictly increasing, so the criterion carries no i.o./all slack.
  Candidate proof, tier 0. Map: T, anchor-block coordinates; plus
  lane only.
tags: []
sources: []
id: L647
statement: |
  CONVENTIONS (the moved-corner residue pincer's anchor-block frame,
  L577's coordinates, restated in-statement). Positive shortcut
  orbit T(x) = (3x+1)/2 (x odd), x/2 (x even); plus lane. A block
  word is a sequence of blocks (d_j, g_j), d_j >= 1 odd steps then
  g_j >= 1 even steps (j = 1, 2, ...); D_j = sum_{i<=j} d_i,
  N_j = sum_{i<=j} (d_i + g_i); 2^{rho_j} = 3^{D_j}/2^{N_j} exact.
  The word constant c_j -- the compounded +1 carries, c <- 3c + 2^k
  at the odd step at elapsed time k -- obeys the deposit recursion
  c_{j+1} = 3^{d_{j+1}} c_j + 2^{N_j}(3^{d_{j+1}} - 2^{d_{j+1}}),
  c_0 = 0. If a positive integer n follows the word for j blocks
  then, exactly (Terras vocabulary; L10(a')/L115(i), tier 1 read
  live), (MASTER) 2^{N_j} x_{r_j} = 3^{D_j} n + c_j at the odd
  anchors x_{r_j}, and the seeds following the j-prefix form exactly
  one residue class mod 2^{N_j} -- the prefix CYLINDER, one class
  per prefix, nested in j. n_min(j) is the least positive member of
  the j-prefix cylinder. The ANCHOR COORDINATE is
  Phi_j := rep_{3^{D_j}}(c_j 2^{-N_j}) / 2^{rho_j}, rep the least
  positive representative at the power-of-three conductor. CORNER
  WORD (V >= 0 fixed throughout) = NT (rho_j -> infinity) +
  convergent ledger (sum_j 2^{-rho_j} < infinity) + H2_V-word
  (cofinally 3 d_{j+1} <= 2 g_j + 5V). HYPOTHESES BANK, carried at
  the cited live tiers: (A1, storage identity, tier-0 candidate)
  rep_{3^{D_j}}(c_j 2^{-N_j}) 2^{N_j} = 3^{D_j} n_min(j) + c_j,
  equivalently Phi_j = n_min(j) + Gamma_j with Gamma_j = c_j/3^{D_j}
  > 0, increments exactly 2^{-rho_j}(1 - (2/3)^{d_{j+1}}) > 0;
  (FORCED PACKAGE, tier-0 compositions riding L379's f-bracket and
  L325, both tier 1 read live, and L577(C)(D), tier 0, over L683
  FLOOR, tier 1) on every divergent positive T-orbit: finite bank
  P_inf < infinity, NT, convergent ledger, and the exact anchor
  factorisation x_{r_j} + 1 = (n+1) 2^{rho_j} P_j with P_j the
  even-step bank product, prod over even steps of (1 + 1/(x_i+1)),
  increasing to P_inf; (B1, pinch, tier-0 candidate, conditional on
  the finite bank) (n+1) P_j < 2^{N_j} with the anchor factorisation
  gives 0 < x_{r_j} < 3^{D_j}, so the residue is its own positive
  representative -- past J with 2^{N_J} > (n+1) P_inf the threshold
  holds for every j >= J, no asymptotics. CLAIM (the equivalence, in
  the anchor coordinate and free of the coherence lemma): the kill
  {Div and NT and H2_V and sum_j 2^{-rho_j} < infinity} = empty is
  EQUIVALENT to "no corner word keeps Phi_j bounded along a
  subsequence". Mechanisms, part of the claim: (a) for any word,
  Phi_j <= B infinitely often forces ONE positive integer to realize
  the whole word -- A1 plus the nesting of the prefix cylinders
  makes n_min(j) a nondecreasing integer ladder bounded along an
  infinite index set, hence eventually constant, and the stabilized
  value lies in every cylinder; indeed Phi_j is strictly increasing
  on every word (n_min nondecreasing, Gamma strictly increasing), so
  liminf Phi_j = lim Phi_j unconditionally, and on NT words
  bounded-infinitely-often and bounded-eventually coincide -- the
  criterion carries no i.o./all slack; under NT that realizer
  diverges (the even-step bank P_j >= 1 turns NT into divergence);
  (b) conversely B1 keeps Phi_j <= (n+1) P_inf on every realized
  divergent orbit, whose word is a corner word a fortiori (L577(C)/
  the freeze's transfer, tier 0). SCOPE: plus lane only (no twin
  FLOOR) -- the deposit stream is strictly positive on the plus lane
  and FLOOR's calibration is plus-lane-only; on the twin the
  deposits alternate and the bank runs below one (the realized 3x-1
  cycle 5 -> 7 -> 10 -> 5 is an NT word with a convergent ledger,
  bank (8/9)^j < 1, realized and non-divergent) -- both break sites
  named with exhibits. [map: T, shortcut clock; anchor-block
  coordinates (L577); q = 3^{D_j} conductor face; plus lane only]
status: proved
tier: 0
depends_on:
  - L10
  - L115
  - L325
  - L379
  - L577
  - L683
created: 2026-07-31T09:11:32Z
updated: 2026-07-31T09:11:32Z
---

# g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence

[[g2_divergence/div/_index|..]]

[[g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/_proof|_proof]]: Candidate proof of L647: the ladder-stabilization direction (A1,
cylinder nesting, bounded-infinitely-often to eventually-constant,
the stabilized value in every cylinder), strict Phi monotonicity
(no i.o./all slack), NT-to-divergence through the even-step bank,
and the B1 converse -- each step extracted from the
moved_corner_residue_pincer route page.

[[g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/evidence/_index|evidence/]]: Machine evidence for L647: A1, cylinder nesting, the
nondecreasing n_min ladder, and strict Phi monotonicity
exhaustively on 28,602 block-word prefixes; the CA/CB corner
grammar (256 codes, 4,096 prefixes, NT + H2_2, Thue-Morse ledger
calibration); ladder stabilization on 12 realized words (206
blocks) with the stabilized integer in every prefix cylinder; the
B1 converse display on all 147/140 transient blocks; two mutation
controls, all counts pinned. Exact int/Fraction arithmetic; stdlib
only; exit 0 = green.

***

**Author-recorded (tier 0); the whole statement is a candidate proof
awaiting adversarial audit.** The equivalence is extracted from the
[[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/_index|moved_corner_residue_pincer]]
route page (item 4's consequence paragraph), where it was verdicted in
the pooled identity audit of the routes crew (main.collatz.g2p.routes,
merged at commit 1e7a8618) — an author-side pooled audit carried on
that route page, not independent fresh-context verification, so the
tier stays 0. Dependencies ride at their live tiers: (MASTER) and
one-class-per-prefix through L10(a')/L115(i) (tier 1 read live); A1
and B1 are tier-0 candidates audited at the route's pooled gate (A1's
thin wrap margin and its excluded boundary branches are part of that
record); the forced package is a tier-0 composition riding
[[spine_potential/L683_garcia_tal_floor/_index|L683]] (tier 1),
L379's f-bracket and
[[g2_divergence/div/L325_divclose_equivalence_package/_index|L325]]
(tier 1 read live), and L577(C)(D) (tier 0). The claim's standing is
its weakest dependency's: tier 0 throughout.

**Significance.** The corner kill becomes a computable word law with
no orbit quantifier remaining: boundedness of one word-computable
functional, on one word class, decides the face — and the criterion
carries no i.o./all slack because Phi_j is strictly increasing on
every word. The row is free of the route's coherence lemma (iii),
which is refuted as stated and open for the corner class. Rendering
note: the route page writes the kill set with H2 unsubscripted; V is
carried here as the fixed corner-word parameter, and neither direction
of the equivalence consumes H2 — it rides both hypothesis banks at the
same V.

**What this claim does NOT assert.** No repulsion: it does not prove
`Phi_j -> infinity` (equivalently `n_min` unbounded) on any corner
word — that is the route's open gap 5, untouched, and
[[spine_potential/L528_g2_prime_top_density_kill/_index|L528]] is not
advanced at the ledger level. No mantissa-scale statement: the
equivalent mantissa criterion and the RATE lever stay on the route
page. The twin is out of scope by construction (both break sites are
named in-statement with the 3x-1 cycle exhibit); the constant-stride
ghost (L34, bare id) has no residues and no FLOOR — the chain consumes
exact plus integrality at every hop.

## Roadmap

- [x] Minted from the moved_corner_residue_pincer route page's audited
  equivalence paragraph; the cited audit is the routes crew's pooled
  identity audit (main.collatz.g2p.routes, commit 1e7a8618), carried
  on the route page. Tier 0; machine gate green.
- [x] Composition recorded on
  [[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/_index|moved_corner_residue_pincer]]:
  that route's item-5 DICT dictionary (tier 0, candidate proof)
  proves the bounded-depth IFF in this claim's coordinate — at
  globally bounded depth Phi_j -> infinity iff Z_j -> infinity — with
  the exact caution that the route's augmented minimum n_min^+(j)
  differs from this claim's plain n_min(j) by exactly t_j 2^{N_j}.
  The composition does not discharge the verify debt below, which
  stands (docket lot staged).
- [ ] VERIFY DEBT: independent fresh-context adversarial verification
  owed — staged as an explicit debt line for the front's next pooled
  verify docket; tier 0 until that pass lands.
