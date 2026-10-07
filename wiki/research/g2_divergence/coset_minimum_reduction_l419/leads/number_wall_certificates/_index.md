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
updated: 2026-10-07T21:06:02Z
---

# research/g2_divergence/coset_minimum_reduction_l419/leads/number_wall_certificates

[[research/g2_divergence/coset_minimum_reduction_l419/leads/_index|..]]

***

**Status: open.** Published anchor (venue verified against the
publisher's listing, discharging the recorded verify-before-leaning
caveat): the t-adic Littlewood conjecture is REFUTED over every
ground field of characteristic 3 -- F. Adiceam, E. Nesharim,
F. Lunnon, "On the t-adic Littlewood conjecture", Duke Math. J. 170
(2021), 2371-2419, DOI 10.1215/00127094-2020-0077 -- by constructing
a paperfolding-generated Laurent series whose weighted windowed
approximations are uniformly repelled -- certified by NUMBER WALLS, a
lattice of Hankel determinants whose non-vanishing pattern is a
finite, local, machine-checkable certificate propagated by the
sequence's substitution self-similarity (the wall is identified with
a two-dimensional automatic tiling satisfying finitely many local
frame constraints). It is the only located instance in the
literature where a statement of this shape is true, proved, and
proved by certificates of the kind this corpus already trades in.
Frontier since: Robertson's transfer theorem (Mathematika, 2026;
arXiv:2307.00955) induces from a t-counterexample one for every
irreducible P(t) and develops the theory/wall/approximation dictionary;
the paperfolding method extends to further small odd
characteristics (arXiv:2405.14454); and the Lai-Sprang preprint
(arXiv:2606.00633) claims the conjecture fails for every irreducible
P(t) over every ground field of odd characteristic -- a preprint,
not a published result, its scope read from the abstract. All of it
is characteristic p: none of the newer work supplies an
integer/2-adic carry wall or a mediant-rung substitution, so the
bridge below is untouched -- and the model gap (characteristic p
versus Z, carries versus no carries) stays the honest main risk.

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
retain ord_D(2) and the subgroup index -- the shape L419's SHAPE
UNIQUENESS clause records as surviving (unique only among tested
forms; L419 is refuted as written, and its successor L568 asserts no
uniqueness).

**Implication direction: stronger per rung** (a certificate proves
the bound at its rung outright). **Bridge obligations (named,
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
  every patch meeting an anchored window. If no bounded-radius rule
  survives already at the first three rungs of the live evidence,
  this lead meets its recorded kill condition; a growing lookup
  table is not a substitution law.
- **NW-TO-WCM (certificate-to-minimum implication).** Prove that the
  finite forbidden-wall patterns exclude a coset element below the
  windowed threshold at every offset in every wall-relevant window,
  after chain deduplication. Hankel nonvanishing by itself controls
  linear complexity and Pade approximation; the implication to a
  small residue at a prescribed offset is an additional theorem and
  must state its loss in the threshold.

**First test (cheap, posed exactly).** Compute the 2-adic number
walls of -b/D at the first three rungs of L419's live evidence,
whose digit streams are purely periodic with period ord_D(2) = 4,
12, 1705: build wall rows to a fixed test depth R_0 over both F_2
and Z/2^q, and search for a single radius-R patch map between
consecutive rungs after the known transport reindexing, printing the
finite parameters (R_0, q, R). It tests NW-RUNG-SUB at those rungs;
it cannot establish a uniform substitution -- and if no
bounded-radius rule survives there, the kill lands.

**Sign-site.** The determinants are functionals of the digit stream
of -b/D -- the carry ledger itself; the +1 sits inside every entry.
