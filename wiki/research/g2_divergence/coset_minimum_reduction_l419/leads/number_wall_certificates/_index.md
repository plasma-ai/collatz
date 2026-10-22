---
name: research/g2_divergence/coset_minimum_reduction_l419/leads/number_wall_certificates
desc: |
  Open lead: the refuted t-adic Littlewood conjecture over
  F_3 is the one published theorem of exactly this
  weighted-windowed-repulsion shape, proved by number walls --
  finite local Hankel certificates propagated by a self-similar
  substitution rule; the transfer is a certificate FORMAT behind
  NW-CARRY-FRAME, NW-RUNG-SUB, NW-TO-WCM. Venue verified (Duke
  Math. J.). Low odds, high ceiling, cheap first test. Tier-0
  lead material.
tags: []
sources: []
research_state: ready
review_status: unreviewed
created: 2026-07-26T07:37:13Z
updated: 2026-10-19T20:48:29Z
---

# research/g2_divergence/coset_minimum_reduction_l419/leads/number_wall_certificates

[[research/g2_divergence/coset_minimum_reduction_l419/leads/_index|..]]

***

**Status: open.** Published anchor (venue verified against the
publisher's listing, discharging the recorded verify-before-leaning
caveat): the t-adic Littlewood conjecture is REFUTED over every
ground field of characteristic 3 -- F. Adiceam, E. Nesharim,
F. Lunnon, "On the t-adic Littlewood conjecture", Duke Math. J. 170
(2021), 2371-2419, DOI 10.1215/00127094-2020-0077
([[../library/adiceam_nesharim_lunnon_2021_t_adic_littlewood/_index|carded;
its card]] reads the result as Theorem 1.1 and Corollary 1.2, page 4)
-- by constructing a paperfolding-generated Laurent series whose
weighted windowed approximations are uniformly repelled -- certified
by NUMBER WALLS, a lattice of Toeplitz determinants whose non-vanishing
pattern is a finite, local, machine-checkable certificate: a
two-dimensional substitution tiling with a coding, extracted by
computer from a computed wall segment and checked on finite regions
(Theorem 5.1, page 21), which meets the paperfolding substitution
only on row 0 (Theorem 6.7, pages 27–28); the wall is identified with a
two-dimensional automatic tiling satisfying finitely many local
frame constraints (Corollary 6.6). It is the only located instance
in the literature where a statement of this shape is true, proved,
and proved by certificates of the kind this corpus already trades
in. Frontier since: Robertson (Mathematika, 2026; arXiv:2307.00955;
[[../library/robertson_2023_number_walls_pt_adic_littlewood/_index|held]])
proves a transfer theorem that induces from a t-counterexample one
for every irreducible P(t) over any field (Theorem 1.1.1, page 4),
proved without number walls (page 5), and separately develops the
theory/wall/approximation dictionary (Theorem 1.1.5, Corollary 3.2.2
and Section 7); the paperfolding method extends to further small odd
characteristics (arXiv:2405.14454); and the Lai-Sprang preprint
(arXiv:2606.00633) claims the conjecture fails for every irreducible
P(t) over every ground field of odd characteristic -- a preprint,
not a published result, its scope read from the abstract. All of it
works over fields, with no carries -- the counterexamples in
characteristic p, Robertson's transfer over any field: none of the
newer work supplies an integer/2-adic carry wall or a mediant-rung
substitution, so the bridge below is untouched -- and the model gap
(characteristic p versus Z, carries versus no carries) stays the
honest main risk.

**The transfer (format, not theorem).** The coset family is a
rational family along a self-similar recursion: rung recursion <->
substitution rule; windowed coset minima <-> windowed Hankel
non-vanishing (zero-run structure of -b/D is Pade/Hankel data of the
digit stream); the transport renormalization <-> the paperfolding
self-similarity. Recast the windowed minimum bound as size or
non-vanishing of a lattice of 2-adic Hankel determinants attached to
-b/D and hunt a local rule along the mediant recursion. A
full-period nonvanishing pattern is not enough: the certificate must
imply the offset-windowed, least-chain-head form at every wall
anchor, separately for both signs and both prime-side ledgers, and
retain ord_D(2) and the subgroup index. L568's anchored table pins a finite
convention-sensitive shape, not its uniqueness. L419 is refuted and is no
premise; the inventory and windowed-minimum bridge remain unproved.

**Implication direction: a sufficient certificate per rung, conditional on
the missing bridge.** **Bridge obligations (named,
with what each requires):**

- **NW-CARRY-FRAME (a local rule over a carry-sensitive ring).**
  Find a fixed radius R, a finite state alphabet retaining enough
  2-adic valuation/carry data, and local maps such that every wall
  entry in the required region is determined from its radius-R frame
  even when the pivot determinant is a nonunit. The known frame
  identities are FIELD identities: divisions by nonzero pivots are
  harmless over F_3 but can lose exactly the valuation information
  the integer conclusion needs over Z/2^q or the 2-adics; reduction
  mod 2 alone must be proved to retain it.
- **NW-RUNG-SUB (uniform substitution along the ladder).** Exhibit a
  finite alphabet, a local coding, an explicit affine reindexing of
  the wall coordinates, and a substitution, independent of the rung,
  carrying the certified patch of rung k's wall to rung k+1's, for
  every patch meeting an anchored window. A repeated-input/different-output
  witness rejects a specified coding and alignment. It does not quantify
  over extra substitution state or other affine maps, and one rung pair
  cannot establish rung independence. A growing lookup table is not a
  substitution law.
- **NW-TO-WCM (certificate-to-minimum implication).** Prove that the
  finite forbidden-wall patterns exclude a coset element below the
  windowed threshold at every offset in every wall-relevant window,
  after chain deduplication. Hankel nonvanishing by itself controls
  linear complexity and Pade approximation; the implication to a
  small residue at a prescribed offset is an additional theorem and
  must state its loss in the threshold.

**First informative test: declared coding rejected.** The live rung data
are in L568's anchored table. The informative pair is (8,5), D=13, to
(19,12), D=7153, with both signs; (5,3), D=5, is only a degenerate
control. The base returns at 4, 12 and 1705 are checked before periodic
extension. The known transport reindexing is a base change within modulus
13: at this turn the inverse-doubling digits shift by n+19. The proposed
cross-modulus map, source (m,n+19), sign -sigma, to target (m,n), sign
sigma, is an additional candidate, not a consequence of that identity.

The
[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/first_pair|canonical first-pair account]]
gives the exact anchors, finite alphabets, affine alignment and post-mortem;
its
[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/evidence/_index|single implementation]]
checks R_0=32, q=8,16,32, radii 1..8 and 2048 target columns. Every
declared coding fails separately for both signs and jointly without a sign
label, even over F_2. The interior row-8 witnesses reject the ring
alphabets but have equal parity; row 0 supplies the F_2 witnesses.

The source's period makes the exact patches repeat, so more of the same
data cannot repair this coding. A successor needs independently specified
state or coordinates that distinguish the control columns. This kills the
tested position-free direct coding only; it does not close this broad lead,
negate unrestricted NW-RUNG-SUB, or settle NW-CARRY-FRAME or NW-TO-WCM.
The sources remain claims checked, proofs unverified, and the result is
author-recorded finite evidence with no independent review.

**Sign-site.** The determinants are functionals of the digit stream
of -b/D -- the carry ledger itself; the +1 sits inside every entry.
