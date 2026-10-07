---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/fiber_itinerary_intersection
desc: |
  Exact identity chain (candidate, tier 0): the digit-restricted
  fiber count |V_k(q)| equals the count of residues rho in (0,q)
  whose inverse-doubling parity itinerary vanishes at the k*L
  forced positions, and |V_2| = |W meet 2^S W| = |W meet 3^Delta W|
  on the M_pi-part.  Verified three ways at four rows, a fourth at
  one; j = Delta is generic at the four small rows, so the reduced ask
  is a genericity statement under the folding fence.  Serves
  fiber_lattice_repulsion_svp's zero-anchor successor.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-08-01T01:00:00Z
updated: 2026-10-07T20:48:59Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/fiber_itinerary_intersection

[[research/g2_divergence/coset_minimum_reduction_l568/leads/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/fiber_itinerary_intersection/evidence/_index|evidence/]]: One exact driver plus a separate verifier for the identity chain at
the four enumerable decided rows: (V_1, V_2) = (52,0), (719,10),
(327,1), (2301,16) by parity itinerary, halving recurrence, and
forced-bit membership (plus direct A_2 enumeration at 46075); the
intersection identities |W meet 2^S W| = |W meet 3^Delta W| = |V_2|;
the genesis residues (38922 at 46075); ten 46075 witnesses checked
individually both ways.

***

**Status: open.  Tier 0 (author-recorded).**  An exact identity chain
re-expressing the fiber count of
[[research/g2_divergence/coset_minimum_reduction_l568/leads/digit_fiber_count_estimate/_index|digit_fiber_count_estimate]]
(that page's object, conventions, and consumers bind here; V-counts
unfiltered, rotation pinned) in unanchored dynamical coordinates, on
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]]'s ladder.
Each identity carries an elementary candidate proof of a few lines;
none has a non-author audit.  The chain serves
[[research/g2_divergence/coset_minimum_reduction_l568/routes/fiber_lattice_repulsion_svp/_index|routes/fiber_lattice_repulsion_svp]]'s
zero-anchor successor as design input: the anchored intersection below
IS the zero-anchor coupling that route's probe record asks for, and
reconciling it with the route's frequency-side fair-share sum is one
page of algebra, an audit obligation.

**The parity-itinerary identity.**  For every odd `q` and every `k`,
with `F_k` the `k*L` forced separator positions and `rep_q` the
canonical representative in `(0,q)`:

    |V_k(q)| = #{ rho in (0,q) : rep_q(rho * 2^{-f}) is EVEN for every f in F_k }.

Candidate proof (two lines, riding L568 clause (1)'s recurrence
verbatim, cited at its ledger standing): with `a = u^{-1} rho = -rho/q
mod 2^{kS}`, digit `t` of the 2-adic expansion of `-rho/q` equals the
parity of the state `s_t = rep_q(rho * 2^{-t})`, because the
inverse-doubling recurrence `s_{t+1} = (s_t + q*x_t)/2`,
`x_t = s_t mod 2`, keeps states in `(0,q)` -- the same recurrence whose
zero-run law is L568(1).  The map `rho <-> a` is the m-dual bijection
read pointwise.  The anchored formulation is consumed BY CONSTRUCTION:
canonical representatives anchor at 0 natively -- no translation
family, no difference vectors.  This is the location/anchoring content
whose absence the repulsion route's probe record isolates, expressed as
an object rather than an obstruction.

**The intersection identity and the genesis weld.**  Let
`W = W_pi(q) = {rho in (0,q) : the L parity conditions at F_1}` (so
`|W| = |V_1|`).  Then, exactly, `|V_2(q)| = |W meet 2^S W|` in `Z/q`;
and on the `M_pi`-part the genesis relation `2^S == 3^Delta (mod
M_pi)` (already load-bearing on
[[research/g2_divergence/coset_minimum_reduction_l568/leads/periodic_conductor_order_import/_index|periodic_conductor_order_import]]'s
3-coset clause) converts the shift into a pure 3-power: at `r = 0`,
`|V_2(q)| = |W meet 3^Delta W|` in `Z/M_pi`; at `r > 0` the CRT form
shifts by `3^Delta` on the `M_pi`-part and by `2^S` on the `3^r`-part
(where 2 is a primitive root).  The k-ladder extends:
`|V_k| = |W meet 3^Delta W meet ... meet 3^{(k-1)Delta} W|`, and the
count-versus-order criterion becomes an orbit-escape statement: a
sparse x2-defined set cannot hide a full x3-orbit -- the finite
Furstenberg-transversality reading, with the signature twist that the
two actions are welded by the conductor rather than independent.

**The verified record (exact; evidence below and on the cited pages).**
Three independent implementations (parity itinerary, halving recurrence,
forced-bit membership) agree at every enumerable decided row, and a
fourth (direct `A_2` enumeration) agrees at `46075`:
`(V_1, V_2) = (52,0), (719,10), (327,1), (2301,16)` at
`q = 7153, 46075, 84095, 588665`; the intersection and
genesis identities hold row-wise (at 46075: `2^S == 3^Delta == 38922`,
`|W meet 2^S W| = 10`).  Beyond this page's evidence, the same chain
has a complete-enumeration record across the family: a carry-split
enumeration at all fourteen decided rows reproduces the exact `V_2`
vector `0, 10, 1, 16, 0, 15, 0, 204, 808, 45, 345, 3025, 84, 277`
(aggregate 4830, the figure recorded on digit_fiber_count_estimate),
every count below the order budget `ord_q(2^S)`; 100,000/100,000
random biconditional checks at the ten larger rows; and the period-20
`r = 1` CRT case complete with 277 solutions, m-dual and CRT
projections rechecked.  Those runs are reproducible from the identity
statements above; this page's committed evidence re-runs the
enumerable-row core.

**The measured genericity of j = Delta.**  At the four enumerable rows,
`|W meet 3^j W|` against fifty deterministic random
`j in [1, ord_q(3))` puts `j = Delta` inside the generic bulk at every
row -- counts 0, 10, 1, 16 against medians 0, 12, 1, 8 (the largest
ratio 2.0, standardized displacement 2.83, under a conjunctive
outlier threshold of ratio >= 2 AND displacement
(count - median)/sqrt(median) >= 5) -- so nothing
in the measured record distinguishes the welded shift from a random
one, and the reduced ask below is a GENERICITY statement, not a
special-shift statement.

**The reduced ask.**  Given the identity chain, the folding fence of
digit_fiber_count_estimate, and the settled `k = 1` half, the `k = 2`
constant-factor bound is equivalent to the single-scale decorrelation

    |W meet 3^Delta W| <= C * |W|^2 / q

(absolute `C`, uniform over `pi`, at the conductor family):
multiplication by `3^Delta` moves the x2-itinerary cylinder off itself
at fair density.  The degeneracy `3^Delta == 1` is exactly the folding
enemy, fenced on digit_fiber_count_estimate; the 3-tail, where
present, supplies non-degeneracy wholesale (`ord_{3^r}(2) =
2*3^{r-1}`).  This is where the 3-power structure of the conductor is
consumed DIRECTLY -- not as a valuation of `u` (the decided rows have
`r = 0`) but as the genesis relation itself.  Donor genres for the
decorrelation, all CV1-allowed: direct counting in the Han Yu style
(carded at [[../library/yu_han_2021_tams_arxiv/_index|Han Yu (2021)]], whose
Theorem 1.5 is the windowed band count; named here as a genre, no
statement consumed), BGK-class composite-modulus subgroup
equidistribution at the k-ladder level, and the conditioned transfer
operator of the carry ledger.

**The map (numbered; held links at live tiers, gaps with their home pages).**

1. HELD -- L568 clause (1), the zero-run dictionary (ledger row, tier
   0, proof on the claim page) implies the parity-itinerary identity
   above.  Elementary candidate proof, machine-verified three ways at
   the four enumerable rows and a fourth way at 46075; the audit of the two-line argument is the
   link's only obligation.
2. HELD -- the genesis relation `2^S == 3^Delta (mod M_pi)`
   (elementary; load-bearing on periodic_conductor_order_import, tier
   0) implies the intersection identity with its CRT r-tail form.
   Same standing: elementary, machine-verified, audit owed.
3. HELD (measured, scope-fenced) -- the no-folding fence
   `|F_2 mod ord_q(2)| = 2L` on digit_fiber_count_estimate: measured
   true at all fourteen decided rows with order certificates, no
   full-fold reduced conductor exists at L <= 8 (exhaustive census),
   and the graded partial-fold hierarchy is measured at two artificial
   exhibits.  All-length exclusion open; the fence enters any general
   statement as a hypothesis, supplied row-wise by order data.
4. GAP (the breakthrough link) -- the decorrelation mint:
   `|W meet 3^Delta W| <= C|W|^2/q` under the fence, measured to need
   only its GENERIC shape (j = Delta generic at the four enumerable
   rows, above).  Home:
   this ladder (the mint is this lead's posed sub-problem); donors as
   named above, each with its bridge cost stated; first increment the
   single-gap-comb toy theorem at prime q.
5. HELD (consumers, cited not relied) -- the mint at the fourteen
   decided rows implies the displayed k=2 constant-factor bound of
   digit_fiber_count_estimate, hence the count-versus-order upper half
   at the decided hard classes, into the periodic core's obligation
   through periodic_conductor_order_import's disjunction (tier 0) --
   conclusion-only imports, scope as those pages record it: nothing
   toward the L260/L261 bulk, nothing toward L528's kill, nothing
   toward the lower-bound half.

**Lens.**  Completion pair R x Z_2 as the ladder poses it; the transfer
identity is L568(1)'s zero-run dictionary read pointwise (the identity
chain is that dictionary's fiber form).  The `+1` enters through the
genesis `3^Delta - 2^S`: the conductor IS the sign-site, the state
recurrence adds `+q` at every odd step, and the twist that kills
rotation-autonomous combinatorics is exactly the x3^Delta shift.  The
units `u = +-1` and the modulus `q = 2^S - 1` both land in the excluded
`g == 1` stratum -- the sign calibration passes by construction, and
the measured j-genericity is the sign-site's measured shape.

**What would sharpen this.**  The non-author audit of the two
elementary identities (the chain's only mathematical debt); the
decorrelation mint (link 4) in any donor genre, starting from the toy
theorem; a uniform genericity statement replacing the four-row
measurement; the set-equality converse behind the count identity
(measured at six rungs, computation not proved); and the edge
conventions (`rho = 0`, `q > 2^{kS}`, rotation pinning) worked once at
a boundary row.

**What is not claimed.**  No universal statement at any k; no
decorrelation bound at any row (the mint is open); no uniform bound
over patterns (the record is the fourteen decided rows and the four
enumerable ones); no tier above author-recorded for the identities
(audit owed); no supply/lower-bound content; no L260/L261, L528, or
divergence statement; no Collatz implication.
