---
name: research/g2_divergence/gf/rational_genfun_periodicity_l172/leads/lagarias_1990_cor21a
desc: |-
  Open lead: directly above the sibling reading's p. 37 dichotomy,
  the same scan carries Cor. 2.1a (p. 37, proved from Thm 2.1, with
  a direct proof due to Coppersmith): for fixed k the integers
  sum_{i=0}^k 2^{a_i} 3^i with a_0 > ... > a_k >= 0 are pairwise
  distinct -- failing
  across k (2^4 + 3 = 2^2 + 2*3 + 3^2 = 19). Published prior art
  for the rho-peeling core of L212's determination, and
  across-word per-rung nondegeneracy for the rho numerators L120
  parametrizes and L135 differences within a cycle.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-10-07T21:04:50Z
---

# research/g2_divergence/gf/rational_genfun_periodicity_l172/leads/lagarias_1990_cor21a

[[research/g2_divergence/gf/rational_genfun_periodicity_l172/leads/_index|..]]

***

**Status: open.** A literature lead: the scan the sibling reading takes
to the claim's citation door carries, one page earlier, a published
injectivity theorem whose statement is the normal form of the corpus's
cycle and chain numerators and whose second, direct printed proof
(Coppersmith's) is the corpus's own peeling inverse. Literature is
tier-0 context throughout; nothing below asserts standing.

**The observation.** In the same openly served scan the
[[research/g2_divergence/gf/rational_genfun_periodicity_l172/leads/lagarias_1990_cor21b/_index|sibling
lead reads for the claim's back-half citation (J. C. Lagarias, "The
set of rational cycles for the 3x+1 problem", Acta Arith. 56 (1990),
no. 1, 33-53; scan served openly at
matwbn.icm.edu.pl/ksiazki/aa/aa56/aa5614.pdf; doi
10.4064/aa-56-1-33-53)]], Corollary 2.1a sits on p. 37, directly
above the trajectory dichotomy the sibling records: for fixed k, the
integers sum_{i=0}^{k} 2^{a_i} 3^i with a_0 > a_1 > ... > a_k >= 0
are pairwise distinct. The paper proves it from Theorem 2.1 (two
equal sums would give one rational periodic point two parity
vectors), then records "a simple direct proof due to Don
Coppersmith": a 2-adic peeling -- the exponents are recovered from
the sum by reading 2-adic valuations, smallest exponent first. The
paper notes explicitly that the assertion fails across different k:
2^4 + 3 = 2^2 + 2*3 + 3^2 = 19.

**Where it lands.** Three recorded objects carry exactly this normal
form. [[theory/wall/chains/L212_chain_structure_theorem/_index|L212's chain
calculus writes every INTO-1 chain word's affine constant as
rho(V) = sum_i 3^{r-1-i} 2^{E_{i-1}} over the strictly increasing
partial sums E_{-1} = 0 < E_0 < ..., and its part (D) proves the
determination -- fixed-r injectivity of chain -> (r, E, rho) with an
explicit 2-adic peeling inverse]]; reindexed by the 3-exponent this
is Lagarias's form with a_{r-1} = 0 pinned, so Cor. 2.1a, with
Coppersmith's direct proof, is published prior art for the rho-peeling
core of the
determination the corpus proves in-corpus at its recorded tier-0
standing -- an attribution no chain page records.
[[theory/g0_cycles/L120_achievable_set_parametrization/_index|L120's
evaluator writes every shape-(n, k) word's rho as
sum_t M_t 2^{u_t} = sum_t 3^{k-1-t} 2^{p_t + u_t} over the strictly
increasing shifted positions of a valid displacement]]; the same
reindexing puts a rung's numerators in Lagarias's form at his upper
index one below the rung's odd count, so Cor. 2.1a is published
across-word injectivity of the evaluator at a fixed rung: distinct
valid displacements have distinct rho, and the achievable rho-set
at a rung (n, k) has exact size C(n-1, k-1) with no repeats. Across
rungs the form forgets the word's length -- rho never reads trailing
even steps (rho = 1 at rungs (2, 1) and (3, 1) alike), so
same-odd-count ties across rungs live only in that degeneracy
Cor. 2.1a's tuples never see, exact ties between distinct exponent
tuples are impossible, and ties across different odd counts start
at the paper's 19 -- the minimal crossing. That exact-tie floor
sits under
[[research/g0_cycles/achievable_set_parametrization_l120/doors/mitm_many_move_hunt/_index|the
walled delta-lattice hunt, which optimizes |rho mod D|/D over
displacement boxes and finds only equidistribution]]: with exact
repeats within the rung impossible on published record, all collision
structure lives mod D, exactly where the hunt's calibrated negative
measured it. And
[[theory/g0_cycles/L135_difference_lattice_autocorrelation/_index|L135's
Part A separates the odd elements of one cycle 2-adically --
v_2(y_i - y_j) equals the rotation agreement length, all n elements
pairwise distinct mod 2^n]]; within the rotation class that dictionary
is strictly finer than plain distinctness, and Cor. 2.1a supplies the
complementary across-class fact: numerators of distinct words at a
common rung (n, k) never tie even between words sharing no cycle, by
the same valuation-reads-the-word mechanism run across words instead
of along prefixes.

**What it chains toward.** G0 through the rung and chain machinery's
ground truth: a published injectivity theorem under the
numerator calculus the ladder consumes -- prior-art positioning for
L212's determination and nondegeneracy context for L120's windows and
L135's difference bookkeeping -- plus, for this claim's own open door,
a second reading served by the same acquisition: one shelf copy of
Lagarias 1990 settles the sibling's citation task and pins this
corollary in the same motion.

**What it rests on.** The endpoint pages as they stand: L212's
statement part (D) at its recorded standing; L120's statement parts
(1)-(2) with the s[0] = 1 normalization; L135's Part A prefix
isometry at its recorded standing; the delta-lattice door's walled
record; the sibling lead's bibliographic record of the same scan.
Lagarias 1990 itself is tier-0 literature context, consumed by no
proof; the scan is held on the shelves at
[[../library/lagarias_1990_rational_cycles/_index|its library card]],
whose claims-checked read covers Theorem 2.1 and not Cor. 2.1a. On
2026-10-07 the proof attribution was corrected (the paper's own proof
runs through Theorem 2.1; Coppersmith's is the second, direct proof)
and the holding record brought to the shelf copy.

**What would upgrade it.** Extend the shelf card
lagarias_1990_rational_cycles so it pins Cor. 2.1a alongside
Cor. 2.1b: page (37), statement, the proof through Theorem 2.1 and
Coppersmith's direct proof, and the cross-k counterexample 19. Wire
the citation as prior-art context onto the pages that own the objects -- L212's
determination and L120's evaluator -- by those pages' own law,
deliberate edits never made from here. And if the across-word fixed-k
injectivity ever becomes load-bearing rather than context, mint it as
its own claim: the peeling induction is short and the evidence
contract cheap.

**Fence.** Navigation and possibility only: literature is tier-0
context, never verification; nothing here moves standing, asserts a
tier, or edits the G0 and wall pages it points at -- within-cycle
distinctness remains L135's at its own standing, the determination
remains L212's, and this lead adds attribution and context, never
strength.
