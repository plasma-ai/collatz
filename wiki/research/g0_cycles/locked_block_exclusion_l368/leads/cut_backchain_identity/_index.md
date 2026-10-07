---
name: research/g0_cycles/locked_block_exclusion_l368/leads/cut_backchain_identity
desc: |
  Open lead: L368's gamma-backchain of the block circle map and the div
  side's cut-set chain (L343's counting-law lemma, L413(b)) are the same
  backward chain of the cut gamma = (2^{j+2} - 1)/3 (plus side; +1
  twin), read by two areas for different verdicts: death = lock =
  unique attracting cycle (Theorems E/Lambda) versus |S_m| <= m + 1
  driving the dwell counting law. No card identifies the chains.
  Transport both ways: L413's certified integer chain walk versus
  L368's lock census and frontier.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-10-07T20:51:48Z
---

# research/g0_cycles/locked_block_exclusion_l368/leads/cut_backchain_identity

[[research/g0_cycles/locked_block_exclusion_l368/leads/_index|..]]

***

**Status: open.** A cross-area identification: two chains the corpus computes
under different names are one object.

**The observation.** This claim's circle-map theorems run the block circle map
f_j — seam s = 2^j, cut gamma = (2^{j+2} - 1)/3, f(x) = (3x+1)/2 on [s, gamma),
(3x+1)/4 on [gamma, 2^{j+1}) — and read one object: the gamma-backchain, the
unique f-preimage path gamma_0 = gamma, gamma_{-(k+1)} = f^{-1}(gamma_{-k}).
Death — the chain entering the width-1/4 image gap — is lock, with exactly one
attracting genuine cycle of period kd + 2 (Theorem E); an infinite aperiodic
chain makes the block cycle-free outright (Theorem Lambda). The dwell side of
g2_divergence reads the same object under another name:
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343, whose self-contained
counting-law proof builds the level-m cut set S_m = {seam} union {f^{-k}(gamma_j)
: 0 <= k <= m-1} in the same map at the same cut]], consumes only its
cardinality |S_m| <= m + 1 through law depth m <= L*(j) - 1 — the count that
drives N_j(L) <= 2^{j-E_min(L)} + L and hence the dwell cap 2 L*(j) - 1. The
cut-set chain is this claim's backchain shifted one step by the seam (gamma is
the unique f-preimage of s) — same map, same cut, same preimage walk.
[[theory/g2_divergence/div/L413_twin_dwell_cap/_index|L413 reads both signs of the
picture in one identity]]: inf f_s(R1) - sup f_s(R2) = s/4 makes the plus map a
width-1/4 GAP (free injectivity — cut chains can only die) and the twin, at cut
gamma- = (2^{j+2} + 1)/3, a width-1/4 FOLD (cut chains can only branch), the
twin chain's non-branching through law depth secured by Diophantine
input — exact integers to j = 4499, all j >= 95 via
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328, the named effective
irrationality measure whose provenance qualification travels with that leg]].
This claim's image gap of length 1/4 is L413(a)'s plus-side GAP verbatim, and
the death event where the div side's plus chain "can only die" is exactly the
lock event of Theorem E. The two cards already trade the twin rigidity
inventory ({1} in B_0, {5, 7} in B_2), but no card identifies the chains: each
area re-derives its own copy and never consults the other's certificates.

**Where it points.** Transport runs both ways, toward G0's exclusion front —
the lock frontier and the multi-block residual beyond the W92* crown — with
G2''s dwell instruments sharing one certified chain infrastructure.

- *Toward the cycle face.* L413's evidence walks the cut chain in exact integer
  form with a full-preimage-set cross-check and a j-uniform Diophantine table
  covering every block to j = 4499 — the same stepping machine the
  [[research/g0_cycles/locked_block_exclusion_l368/doors/lock_frontier/_index|lock_frontier
  door proposes for discovery past j = 25]] (an honest negative at a 2.5e8-step
  cap; the next cap estimated at ~4e8 steps, compiled big-integer arithmetic).
  The existing harness is aimed deep in j and shallow in depth (law depth
  ~ 2j/3); the frontier needs the opposite aim, deep in depth at fixed j — same
  stepper, different loop.
- *Toward the dwell face.* This claim's lock = death census — exact backchain
  death depths at j = 2..13, frontier locks j = 17-20/23 (exact grade on the
  cycle half, interval grade on the death half) and j = 24 interval — is
  chain data the counting side never consults: a chain dead at depth kd
  freezes S_m at kd + 2 points, so a locked block's cut-set cardinality sits
  strictly below m + 1 for every m >= kd + 2. The counting law reads S_m only
  through law depth m <= L*(j) - 1, and no recorded lock drops the count
  inside that range: at j = 2, kd = 1 gives the first drop at m = 3, past
  L*(2) - 1 = 2; at j = 3..13, kd = q - 2 >= 45 (L368's recorded lock table)
  against L*(j) - 1 <= 10; at the frontier kd exceeds 3e5. The census
  sharpens no count the dwell cap consumes; it is chain data past law depth.
- *One rung up.* The two multi-block doors extend the same single-block
  machinery from opposite faces:
  [[research/g0_cycles/locked_block_exclusion_l368/doors/multi_block_cycles/_index|multi_block_cycles
  works the cycle face's residual class]] (three letters, two cuts, the sandwich
  an interval-exchange order pattern), while
  [[research/g2_divergence/div/inblock_dwell_rigidity_l329/doors/multiblock_pinning/_index|multiblock_pinning]]
  on [[theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index|L329, whose block
  and run vocabulary the dwell chain is stated in]] counts position-tracked
  D-block words against the H(D) < 1 entropy gate — the spray residual, the
  sole remainder of the run-mass decomposition, which L325 records as an
  alternative route, the reciprocal-sum floor being supplied by L683. Neither
  door cites the other; both are the same
  single-block engine asked to survive a second binade.

**What it rests on.** The two proof pages as they stand: this claim's
[_proof.md](../../../../../theory/g0_cycles/L368_locked_block_exclusion/_proof.md) sections 7-10 and 12 (section 7's map conventions,
backchain, and image gap — the only map facts Theorems Lambda/E/S consume —
the theorems themselves, and the frontier's grade semantics) and L343's
counting-law lemma (the cut set S_m and its cardinality), plus L413's displayed
sign geometry and chain-avoidance lemma with its L328 leg. The identification is
convention-checking, not new mathematics: same map, same cut, the chain indexed
off by one seam step. Every citation is read at its recorded standing; nothing
here consumes any row beyond what its own page states.

**What would upgrade it.** A one-page identification lemma — the f_j
conventions fixed once (circle, seam, cut, branch intervals), the statement
backchain = cut-set chain (S_m = {s} union {gamma_0, ..., gamma_{-(m-1)}}), the
sign of the seam shift, both signs of the cut — filed so each area can cite the
other's chain certificates directly; that is what would make this observation a
route. The first proposed probe after it: re-aim L413's integer walk harness at
the lock_frontier door's blocks (deep-in-depth discovery at j = 25 under the
estimated ~4e8 cap, then the j = 21/22 credit runs), and feed this claim's death
census into the div side's cut-set bookkeeping as chain data past law depth.

**Fence.** Navigation and possibility only: nothing here moves standing,
asserts a tier, or weakens either area's fences. The frontier grades stay
exactly as this claim records them (j = 21/22 uncredited pending a PASS record,
j = 25 a negative, not a claim either way); the twin's j = 2 exception list
stays named by every consumer; L328's provenance qualification travels with any
leg that rides it.
