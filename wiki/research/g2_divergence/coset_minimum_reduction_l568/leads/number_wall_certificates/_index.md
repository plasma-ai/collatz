---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates
desc: |
  Open number-wall certificate lead: the first informative rung pair
  rejects the specified position-free, transport-aligned wall-patch coding
  over F_2 and three finite valuation alphabets, with exact witnesses and
  field-frame checks. A growing arithmetic carry strip now separates the
  collision and evaluates finite determinant halos at author tier 0.
  Fixed ordinary-wall substitution and uniform physical-window coverage
  remain open; the external source supplies a certificate format only.
tags: []
sources: []
research_state: ready
review_status: unreviewed
created: 2026-07-26T07:37:13Z
updated: 2026-10-21T02:00:28Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates

[[research/g2_divergence/coset_minimum_reduction_l568/leads/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/evidence/_index|evidence/]]: Deterministic integer digit and Toeplitz-wall checks for D=5,13,7153;
boundary-aware ANL frame checks over Q and F_2; and witnessed rejection
of the explicitly aligned finite patch coding at every declared radius.
Includes a reduced quick mode and exact collision inputs.

[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/first_pair|first_pair]]: Exact first-pair diagnostic rejects the specified position-free patch
coding from D=13 to D=7153 for both anchors, over F_2 and three finite
valuation alphabets. Periodic source collisions explain the failure;
independent substitution state, carry rules and the minimum bridge stay open.

[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/_index|state_reopen/]]: A reciprocal carry strip separates the identical-source collision for
both signs. Uniform local arithmetic, a nonunit-safe wall branch, and
complete finite-halo arithmetic code are proved at author standing.
Source-sensitive cell covers and growing floors hold on a precise
near-critical family. The graph grows; fixed-orbit selection remains open.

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
only on row 0 (Theorem 6.7, pages 27–28). It is the only located
instance in the literature where a statement of this shape is true,
proved, and proved by certificates of the kind this corpus already
trades in. Frontier since: Robertson (Mathematika, 2026;
arXiv:2307.00955;
[[../library/robertson_2023_number_walls_pt_adic_littlewood/_index|held]])
proves a transfer theorem that induces from a t-counterexample one for
every irreducible P(t) over any field (Theorem 1.1.1, page 4), proved
without number walls (page 5), and separately develops the
theory/wall/approximation dictionary (Theorem 1.1.5, Corollary 3.2.2
and Section 7); the paperfolding method extends to further small odd
characteristics (arXiv:2405.14454); and the Lai-Sprang preprint
(arXiv:2606.00633) claims the conjecture fails for every irreducible
P(t) over every ground field of odd characteristic -- a preprint, not
a published result, its scope read from the abstract. All of it works
over fields, with no carries -- the counterexamples in characteristic
p, Robertson's transfer over any field: none of the newer work
supplies an integer/2-adic carry wall or a mediant-rung substitution,
so the bridge below is untouched.

**The transfer (format, not theorem).** The coset family is a
rational family along a self-similar recursion: rung recursion <->
substitution rule; windowed coset minima <-> windowed Hankel
non-vanishing (zero-run structure of -b/D is Pade/Hankel data of the
digit stream); the transport renormalization <-> the paperfolding
self-similarity. Recast the windowed minimum bound as size or
non-vanishing of a lattice of 2-adic Hankel determinants attached to
-b/D and hunt a local rule along the mediant recursion.

**Implication direction: a sufficient certificate per rung, conditional on
the missing bridge.** The substitution law, the carry-sensitive frame
rules, and the certificate-to-minimum implication are distinct obligations.
The model gap (characteristic p versus Z, carries versus no carries) remains
substantial. Hankel nonvanishing controls linear complexity and Pade
approximation; its implication to a small residue at a prescribed offset is
owed, and the field frame divisions need a justified replacement at
nonunits. The
[[research/g2_divergence/coset_minimum_reduction_l419/leads/number_wall_certificates/_index|L419
copy of this lead names the three obligations NW-CARRY-FRAME,
NW-RUNG-SUB and NW-TO-WCM]]. L419 is refuted and supplies no premise.

**First informative test: declared coding rejected.** The canonical
[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/first_pair|first-pair account]]
tests (8,5), D=13, to (19,12), D=7153, both signs; D=5 is only the
degenerate control. The live data are L568's anchored table. The known
ladder transport changes a coset base within one modulus. At this turn it
gives a digit shift n+19 in modulus 13; the cross-modulus identification
source (m,n+19), sign -sigma, to target (m,n), sign sigma, is a separate
candidate. Exact repeated-input/different-output witnesses reject that
position-free patch coding for R=1..8 at R_0=32, q=8,16,32, and separately
over F_2, on 2048 target columns. The
[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/evidence/_index|one exact-integer instrument]]
also checks the eligible ANL field-frame branches and prints the boundary
and nonunit exclusions.

This is a scoped failed necessary link, not the negation of unrestricted
NW-RUNG-SUB. The source's period repeats the entire exact patch, so a larger
lookup table or more of the same patch data cannot separate the collision.
An independently specified
[[theory/g2_divergence/L789_reciprocal_carry_strip/_index|reciprocal carry
strip]] now separates those columns at author tier 0. The
[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/_index|arithmetic
state construction]] also supplies nonunit-safe identities and complete
finite-halo evaluation through L796, using a growing coordinate graph and
precision. These results do not restore the rejected position-free coding
or give a fixed ordinary-wall substitution.

The remaining discriminating test is source-specific propagation of
nonzero witnesses on the actual eligible windows. The
[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/window_interface|physical-window
implication]] proves a residue floor when entire nonzero determinant halos
cover the unreduced addresses. It supplies no uniform cover; an unrestricted
determinant cover is equivalent to a row-zero cover at the same length.
The cover and bounded signed lifts must occur on the same cofinal actual
events, with a floor exceeding the same orbit-dependent bound. That joint
obligation, L568's inventory theorem and the m92 bridge remain open. The
source cards remain claims checked, proofs unverified; their certificate
format and field identities supply no theorem on carry-sensitive rung
transport.

**Sign-site.** The determinants are functionals of the digit stream
of -b/D -- the carry ledger itself; the +1 sits inside every entry.
