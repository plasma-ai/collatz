---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/anchor_transport_inventory
desc: |
  The anchored-event carriage layer of the missing inventory
  clause, settled both ways: the four-field record
  (y, t, lambda, sigma) is not a sufficient statistic at the base
  rung, while the three-field coordinate (y, r, lambda) is an
  exact bijection with the signed anchors.  The obstruction is
  base-rung only under the label reading and recurs at depth under
  the canonical-offset reading; a reach lemma confines budgeted
  anchored inventories to a one-sided collar.  Tier-0 lead
  material.
tags: []
sources: []
research_state: candidate
review_status: needs_update
created: 2026-07-31T13:55:25Z
updated: 2026-10-08T01:55:27Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/anchor_transport_inventory

[[research/g2_divergence/coset_minimum_reduction_l568/leads/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/anchor_transport_inventory/evidence/_index|evidence/]]: Three exact stdlib batteries: an exhaustive-in-offset four-field
collision census over the recorded rungs (8,5)..(84,53) carrying the
three-field coordinate round trip; a capped canonical-offset census
whose cap is disclosed and whose vacuous rungs are declared vacuous;
and an exact budget-reach sweep of the (19,12) hover coset with the
reach bound's scaling; main.py dispatches all three and pins every
recorded count.

***

**Status: open.**  This lead settles the *carriage* layer of the inventory
clause L568 states as missing ("carry the integer lift and window anchor
across every rung") and records exactly which coordinate carries it.  No
inventory theorem, exhaustiveness statement, or Collatz implication is
claimed.  Every result is elementary and author-recorded.  A fresh-context
pass graded on `evidence/verify/` (components C5-C8) returned
refutation-failed on the bijection, the collision witness, the decidability
bound and census, the reading dichotomy and the budget-reach lemma.  A later
independent batch fresh-context verification, recorded on
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]]'s card, found the lead refuted as stated on two sentences -- item 1's
licensed-record iff, which fails at the witness `u = 3^5 = 243` between
`(8,5)` and `(19,12)`, and item 5's unqualified Zone-I sentence, which the
lead's own `B = 2^128-1` full-reach row contradicts -- while the coordinate
bijection with its inverse, lift and budget inequalities, the collision
decidability and six-rung census, the capped canonical-offset counts, and
the budget-reach lemma survived.  Both sentences are corrected below: item 1 states record-set
membership as a rung-specific filter the transport does not carry, with
that witness, and item 5 confines the Zone-I shortfall to small
budgets.  The corrected text has had no independent check; everything
here stands at tier 0.

**Convention** (the coordinate of
[[research/g2_divergence/coset_minimum_reduction_l568/leads/zone_ii_statement/_index|zone_ii_statement]],
whose unit-label anchor lattice this lead reuses; the mediant-translate
offsets that lead adds to its zone cover at rungs whose step vector is an
earlier spine rung are cover offsets, not labels — they are absent at
(19,12), where every measurement below is taken).  For consecutive odd coprime
conductors `D_p = D_{k-1}`, `D = D_k` and a licensed anchor label
`(sigma, q, beta, t)` with `q in Q_k`, `sigma = +-1`, `0 <= beta < K_k`, put

    u = sigma * q * 3^beta * 2^t,   y = [u D_p^{-1}]_D in (0, D),
    s = (D_p y - u)/D,  r = [s]_{D_p},  lambda = (s - r)/D_p.

The lift convention is the one whose recorded values
[[research/g2_divergence/coset_minimum_reduction_l568/leads/anchor_lift_budget/_index|anchor_lift_budget]]
pins (`s = -4685`, `lambda = -361`, `y = 3279` at `(19,12)`, `t = 25`).

**1. The three-field coordinate is exact, and the transport is a bijection.**
The map `u |-> (y, r, lambda)` is a bijection

    { u in Z : gcd(u, D) = 1 }  <->  { (y, r, lambda) : y in (Z/D)^*,
                                        0 <= r < D_p, lambda in Z },

with inverse `u = D_p y - D r - lambda D D_p`.  *Proof.*  The inverse formula
is `s = r + lambda D_p` substituted into `u = D_p y - sD`.  For injectivity,
two triples with one `u` give `D_p(y_1 - y_2) = 0 (mod D)`, so `y_1 = y_2`
since `gcd(D_p, D) = 1`; then `r_1 - r_2 = -D_p(lambda_1 - lambda_2)` with
`|r_1 - r_2| < D_p` forces `lambda_1 = lambda_2` and `r_1 = r_2`.  Coprimality
matches because `u = D_p y (mod D)`, so `gcd(u, D) = gcd(y, D)`.  []

Because every `q in Q_k` is odd (a conductor `|2^A - 3^K|`, or 1), the offset
and sign are **recovered rather than carried**: `t = v_2(u)` and
`sigma = sign(u)`.  Hence the cross-rung transport is the identity on the
signed anchors read in two coordinates, defined on every unit `u`.  It does
not carry record-set membership: the licensed label set, the unit condition
`gcd(u, D_k) = 1` and any lift budget are rung-specific filters on that
bijection, so an anchor event can lie in one rung's record set and not the
next's -- `u = 3^5 = 243` passes both unit conditions between `(8,5)` and
`(19,12)`, and every budget filter `B >= 4` at both (its lifts are
`lambda = -4` at the source and `0` at the target), but is licensed only at
the target, since `beta = 5` needs `K_k > 5` (the witness recorded on L568's
card).
The exact lift law

    lambda D D_p = D_p y - D r - u,   |lambda D D_p + u| < D D_p,
    so  |lambda| <= ceil(|u| / (D D_p)),

follows from `D_p y, D r in [0, D D_p)`; with `|lambda| <= B` at the source it
gives `|lambda'| <= ceil((B+1) D_p / D')` at the target.  A budget is
therefore a filter, never an anchor-selection rule.

**2. The four-field record is not a sufficient statistic at the base rung.**
For the posed record `(y, t, lambda, sigma)`, the labels `(q, beta) = (1,0)`
and `(1,3)` collapse at `D = 13` because `3^3 = 1 (mod 13)`: on each sign
sheet they give one record, `(8,0,0,+1)` and `(5,0,0,-1)`, with all four lifts
zero, hence licensed under every budget `B >= 0`.  At `D' = 7153` the same
labels give distinct representatives `(2201, 2203)` and `(4952, 4950)`, with
relative target offsets `0` and `431` (`2^431 = 27 (mod 7153)`, unique in the
1705-element orbit).  A function of four fields has one value, so no
deterministic four-field transport agrees with labelwise continuation at this
rung, for any budget.  The collision crosses the twin separator exactly:
`ord_13(2) = 12` with `2^6 = -1`, so the sign cosets merge at the source,
while `ord_{7153}(2) = 1705` is odd, so they split at the target -- carrying
`sigma` is necessary and insufficient.

**3. Collisions are decidable, and the recorded ladder is decided.**  If two
distinct anchors share a four-field record then `u_1 = u_2 (mod D_k)` --
equivalently `w_1 = w_2 (mod D_k)` for `w = q 3^beta`, an **offset-free**
condition since 2 is invertible -- and `|u_1 - u_2| < D_k D_{k-1}`, because
`y` is common, so `s_1 - s_2 = (u_2 - u_1)/D_k`, and equal floors
`lambda_i = floor(s_i / D_{k-1})` force `|s_1 - s_2| < D_{k-1}`.  Hence
`2^t <= D_k D_{k-1} / |w_1 - w_2|`: the offset is bounded and the collision set
is finite and computable.  Exhaustive exact census over the recorded rungs
(evidence):

    rung     labels  congruent w-pairs  record collisions  obstructions
    (8,5)      10          4                  2                2
    (19,12)    48          0                  0                0
    (27,17)    68          0                  0                0
    (46,29)   174          0                  0                0
    (65,41)   287          0                  0                0
    (84,53)   424          0                  0                0

At every recorded rung above the base, no two distinct licensed anchors are
even congruent modulo `D_k`, so `y` separates them at every offset and the
four-field record **is** a sufficient statistic there.  The base-rung failure
is a small-order accident: `ord_13(3) = 3 < K = 5` with `3^3 = 27 <= 65 =
D D_p`, whereas `ord_{7153}(3) = 1705 >> 12` and `ord_{5077565}(3) = 1001140 >>
17`.  A sufficient criterion for a `beta`-shift collision is
`ord_D(3) < K` together with `3^{ord_D(3)} <= D_p [D_p^{-1}]_D`.  Neither
base-rung obstruction is head-to-head (plus sheet: the source `y = 8` is even;
twin sheet: both targets are even), and the deeper rungs carry no obstruction
at all, so a head-restricted four-field transport is unobstructed on the whole
recorded ladder.

**4. The reading of the offset field decides the design.**  If the record's
third field is the *canonical coset offset* rather than the label exponent,
then it is a function of `y` and the record is effectively `(y, lambda,
sigma)`; the offset rigidity above is lost, and the collision condition
becomes `|w_1 2^{t_1} - w_2 2^{t_2}| < D_k D_{k-1}`.  Two consequences.
First, collisions then recur past the base rung: a capped exact census
(anchors below `2^40`) finds 19 obstructions at `(8,5)`, 16 at `(19,12)`, and
114 at `(27,17)` -- for instance the record `(y = 5105, lambda = 1,
sigma = -1)` at `(19,12)` is shared by `-3^5 * 139` and `-2^11 * 13` (both
licensed) with distinct targets `4740381` and `4740382`.  The same census
returns zero at `(46,29)` and beyond **only because the cap lies below those
conductors**; it decides nothing there.  Second, deciding the canonical
reading in general means lower-bounding a difference of two two-base S-unit
values, an anchored-effective estimate not supplied by this argument.
So the carriage layer should be posed in the label coordinate -- or, better,
in the three-field coordinate of item 1, where no reading question arises.

**5. What a lift budget reaches, and what it therefore cannot serve.**  Item 1
gives the closed form `lambda = floor((D_p y - u)/(D D_p))`, so for a fixed
licensed anchor `w` the event `u = w 2^m` has `|lambda| <= B` exactly when
`w 2^m <= D_p y + B D D_p`, whence

    m <= log2((B+1) D_k D_{k-1} / w) <= rho_k + log2(B+1),
    rho_k = ceil(log2(D_k D_{k-1})),

a **one-sided** (forward) collar, because `m >= 0`.  Summing over labels:

**Lemma (budget reach).**  A budget `B` licenses at most
`|Lambda_{k,j}| (rho_k + ceil(log2(B+1)) + 1)` of the `P_k` offsets of a coset,
with `|Lambda_{k,j}| <= 2 |Q_k| K_k`.  Covering a constant fraction of `P_k`
requires `log2 B >~ P_k / |Lambda_{k,j}| - rho_k`.  []

`rho_k` is the Zone-I radius of
[[research/g2_divergence/coset_minimum_reduction_l568/leads/zone_ii_statement/_index|zone_ii_statement]],
recorded there as the dyadic product scale of the integer-lift break; what the
lemma adds is the one-sidedness and an exact measurement.  Measured at rung
`(19,12)` -- the rung whose Zone-II witnesses `zone_ii_statement` records, and
the target of item 2's transition, not the `(8,5)` source rung where that
collision sits -- by a full 1705-offset sweep over all 36 licensed labels of the
plus hover coset with exact lifts: the
budget reaches `176, 211, 386, 962, 1582, 1705` offsets at
`B = 0, 1, 255, 2^32-1, 2^64-1, 2^128-1`, against a cyclic Zone I of `957`
offsets and a forward-only collar of `549`: **a small-budget inventory does not
cover Zone I** -- at `B = 0` it reaches under a fifth of Zone I's size, and at
`B = 255` it reaches `386` offsets -- although `B = 2^128-1` reaches all `1705`
offsets, Zone I included.  The four Zone-II
witnesses that lead records there have minimal lift over *every* licensed label of
`21, 29, 53, 22` bits (`25@261`, `47@1690`, `73@779`, `75@973`); the median over
all offsets is 28 bits and the maximum 78.  The reach bound is vacuous at that
rung but bites immediately after: at `(27,17)` a `B = 0` inventory reaches at
most `0.503%` of the period, and constant coverage needs `log2 B >~ 7.3e3` there,
`1.0e8` at `(46,29)`, `6.0e12` at `(65,41)`, `1.4e18` at `(84,53)`.

Read with
[[research/g2_divergence/coset_minimum_reduction_l568/leads/anchor_lift_budget/_index|anchor_lift_budget]],
whose design demand is that any composed window theorem over translated anchor
families **must** carry a lift budget (the N5 diagonal escapes every
fixed-coefficient count), this closes on the shape: unbudgeted is false there,
and budgeted is collar-confined here, so an *anchored, lift-budgeted* inventory
cannot serve the generic-offset zone -- reaching a generic Zone-II offset needs
`B ~ 2^{Theta(P_k/|Lambda|)}`, at which point the inventory degenerates into
enumerating the coset, the cost `zone_ii_statement` records as prohibitive
(3.6e10 states per coset already at `(46,29)`).  Four hatches are open and are
named rather than dismissed: a target-indexed budget `B(m)` (legitimate, but by
the exact conversion it is the collar parameterization rewritten, so it gains no
offsets); a richer anchor lattice (reach is linear in `|Lambda|`, so it must
grow to the size of the coset -- the same degeneration); a statement serving
Zone I only (sound, but Zone I is not where the missing repulsion lives); and a
**non-lift selection functional** deciding which anchors are licensed, which
this lemma does not touch and which is the concrete place a route-B successor
should look.  Read beside
[[research/g2_divergence/coset_minimum_reduction_l568/routes/full_class_inventory_no_go/_index|full_class_inventory_no_go]],
the class-side no-go on this ladder (full-class inventory killed, the
lattice-born-subclass rescue posed with its cover-pricing obligation):
complementary shapes, never duplicates — that route shrinks the class, this
item bounds what a lift budget reaches, and
[[research/g2_divergence/coset_minimum_reduction_l568/leads/endpoint_height_reach/_index|endpoint_height_reach]]
measures the fourth hatch's cost in the height coordinate.

**Lens.**  Completion pair `R x Z_2` with `Z_3` entering through the two-prime
cap; the transfer identity is L568's zero-run/coset dictionary at its live
standing; the sign-site is the twin dictionary, engaged in item 2 at both
conductors.  Kill tests: nothing here is a cover instrument (no
cover-and-exclude certificate), no deciding quantity of S-degree `<= 1`
appears (the deciding data are coset memberships, valuations and dlog
offsets), the statements are negation-covariant by construction, and the
creature's conductor is admitted by the dictionary layer like any odd `D` --
so no kill is claimed that a creature could survive vacuously.

**What is not claimed.**  No refutation of L568's inventory clause -- item 5
bounds what a *budgeted anchored* rendering of that clause can reach, and names
the open hatch (a non-lift selection functional); no inventory theorem; no exhaustiveness or
bidirectionality of any *orbit-relevant* family (item 1's bijection is a
statement about anchors, not about which anchors the orbit reads); no
2/3-prime identification; no divergence or cycle statement; no Collatz
implication; no novelty claim; and no statement about rungs beyond `(84,53)`
or about non-coprime (imprimitive) conductor steps, where the compatibility
fiber recorded on
[[research/g2_divergence/coset_minimum_reduction_l568/routes/imprimitive_telescope/_index|imprimitive_telescope]]
would be required instead.
