---
name: g2_divergence/L568_coset_minimum_reduction/leads/zero_read_depth_persistence
desc: |
  Designated rung-scale reads do not accumulate with depth, and the
  reason is a size inequality, not a coincidence: at conductors with
  (2^{v+1} - 1) D >= 2^A no height-A state can read at its own lowest
  set bit -- a dip there needs an even quotient j >= 2 in the carry
  B = j D - x' and a carry below D/2^v, forcing x' above
  (2^{v+1} - 1) D / 2^v, while the readability clip caps x' below
  2^{A-v}.  On the posed 12-bit-head family this makes read-freeness
  generic -- 1968 of 2048 parameters are read-free at EVERY such rung,
  characterised exactly by "no set-bit gap of 7 or more above the
  lowest set bit" -- so the depth census's 100 -> 37 -> 4 -> 2 collapse
  is the principal-sheet filter (-98 of 100) and not read extinction
  (+5 reading threads of 2048).  The hypothesis is sharp: an exact
  height-84 witness at the near-critical rung (84,53) reads at its own
  lowest set bit with carry 1.  Tier-0 author-recorded.
tags: []
sources: []
status: open
created: 2026-07-31T22:34:59Z
updated: 2026-07-31T22:34:59Z
---

# g2_divergence/L568_coset_minimum_reduction/leads/zero_read_depth_persistence

[[g2_divergence/L568_coset_minimum_reduction/leads/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/leads/zero_read_depth_persistence/evidence/_index|evidence/]]: Two independent implementations of every advertised number, plus
mutation controls.  The primary battery (four legs: the exhaustive depth
census with the ambient column, the boundary-ray rows, the
mandatory-visit family tie with the all-visits recount, the exhaustive
(19,12) scope scan tied to the corpus clause-10 census, and the gap
classification with the set equality, measured converse, minimal rung
covers, and a hostile rectangle); three independent probes (own
factorisation, own Pohlig-Hellman, own CRT merge; the eligibility
identity over all 12,288 cells; the lowest-endpoint lemma with the
(84,53) counter-witness); and seven named mutation controls, each of
which must die.  main.py dispatches all five drivers.

***

**Status: open.**  This lead sharpens the frontier that
[[g2_divergence/L568_coset_minimum_reduction/leads/mandatory_visit_supply_obstruction/_index|mandatory_visit_supply_obstruction]]
opens: that lead shows the finite-local mandatory-read lower bound is zero;
this one shows *why*, and that the zero is not a boundary artifact but the
generic case.

**Coordinate.**  That of
[[g2_divergence/L568_coset_minimum_reduction/leads/endpoint_height_reach/_index|endpoint_height_reach]],
used verbatim: at a rung `(A,K)` put `D = |2^A - 3^K|` (odd) and
`H = <2> <= (Z/DZ)^*`; for a height-`A` state `m = 2^A + R` put
`X = [D R]_{2^A}` and `b = [-X]_D`, with `B_0 = b` and
`B_{h+1} = (B_h + (B_h mod 2) D)/2`, so `B_h = [b 2^{-h}]_D`; the principal
sheets are `plus` (`b in H`), `twin` (`b in -H`) and `merged` (both).  With
`v = 6`, an endpoint `h` is a **dip** when `h >= v`, `B_h` is odd and
`2^v B_h < D` (the readability clip `h >= v` and the strict inequality are both
load-bearing), and a **read** when it is a dip whose actual tape block on
`[h-v, h]` equals `0^v 1`.  This is clause 10 of that lead read against
clause 7's `v`-bad states; only L568's **unconditional** dictionary is used,
and refuted L419 is not used anywhere.

**1. The lowest-endpoint no-dip lemma.**  Let `A >= 1`, `D` odd,
`m = 2^A + R` with `0 < R < 2^A`, and `h_0 = v_2(R)`.  Then `h_0` satisfies the
tape clause automatically, and `h_0` is a read **only if**
`(2^{v+1} - 1) D < 2^A`.  Equivalently: whenever `(2^{v+1} - 1) D >= 2^A` — at
`v = 6`, whenever `127 D >= 2^A` — **no height-`A` state reads at its own
lowest set bit.**

*Proof.*  Write `R = 2^{h_0} rho` with `rho` odd.  Then
`[D R]_{2^A} = 2^{h_0} [D rho]_{2^{A-h_0}}`, so `x' := X / 2^{h_0}` equals
`[D rho]_{2^{A-h_0}}` and is **odd** with `0 < x' < 2^{A-h_0}`.  Since
`B_{h_0} = [-X 2^{-h_0}]_D = [-x']_D`, write `B_{h_0} = j D - x'` for the unique
`j >= 1` with `0 <= j D - x' < D` (when `D` divides `x'` the carry is `0`,
even, and nothing dips).  Both `D` and `x'` are odd, so `B_{h_0}` is
odd exactly when `j` is even.  A dip needs `B_{h_0}` odd and `2^v B_{h_0} < D`,
hence `j >= 2` and `x' > 2 D - D/2^v = D (2^{v+1} - 1)/2^v`.  A read at `h_0`
needs in addition `h_0 >= v`, hence `x' < 2^{A-h_0} <= 2^{A-v}`.  Together:
`2^{A-v} > D (2^{v+1} - 1)/2^v`, i.e. `2^A > (2^{v+1} - 1) D`.  []

The tape clause holds at `h_0` because `R` has no set bit below `h_0` and
`bit_{h_0}(m) = 1`; this is the same readability clip that clause 7's `head
clip` counterexample pins.

**The hypothesis is sharp, with an exact witness.**  Across the certified
spine `(3,2), (5,3), (8,5), (19,12), (27,17), (46,29), (65,41), (84,53),
(149,94)`, the ratio `127 D / 2^A` is (to three places, rounded down)
`15.875, 19.843, 6.449, 1.732, 4.804, 3.137, 1.447, 0.265, 1.185`: the
hypothesis holds at every rung **except `(84,53)`**, and holds again at
`(149,94)`.  The failure mode is therefore **near-criticality of the rung, not
depth** — the lemma dies exactly where `|2^A - 3^K| < 2^A/(2^{v+1}-1)`.  At
`(84,53)` (`D` a 76-bit integer) the construction `x' = 2D - 1`,
`rho = [x' D^{-1}]_{2^{A-6}}`, `R = 2^6 rho` yields a height-84 state whose
lowest set bit `h_0 = 6` is a read, with carry exactly `1` (reads at
`h = 6, 35, 57`).  At every rung where the hypothesis holds the same
construction is blocked for exactly the reason the proof names: `2D-1` needs
more bits than `2^{A-v}` allows.

**2. Read-freeness is generic on the posed family.**  Take the finite family
`Q = {q : 2^11 <= q < 2^12}` with designated height-`A` states
`m_A(q) = q 2^{A-11}` (joined across rungs by actual halving).  Let
`j_0 < j_1 < ... < j_r = 11` be the set-bit positions of `q`.  Then:

- **(endpoint eligibility, exact)** `m_A(q)` can read only at
  `h = A - 11 + j` where `bit_j(q) = 1` and no set bit of `q` lies in
  `[j-6, j-1]` — for `i >= 1` that is `j_i - j_{i-1} >= 7`; for `j_0` it is
  automatic.  The predicate is a function of `q` alone, independent of `A`
  (endpoints below the readability clip `h >= v` are additionally excluded;
  on the six enumerated rungs this clips nothing above `h_0`).
- **(the criterion)** If `q > 2^11` and `j_i - j_{i-1} <= 6` for every
  `i >= 1`, then the only tape-eligible endpoint is `h_0 = A - 11 + j_0`,
  and by clause 1 it is **not a read** (for `h_0 >= v` the dip fails; for
  `h_0 < v` the clip already forbids a read).  So **`m_A(q)` is read-free at
  every rung with `127 D >= 2^A`.**  The corner `q = 2^11` — the family's
  single non-unit state, with `R = 0`, `X = 0`, `b = 0` — is read-free for
  the separate trivial reason that every carry `B_h = 0` is even, so no
  endpoint dips; clause 1 is invoked only for `q > 2^11`, where `R > 0`.

Exactly **1968 of the 2048** parameters satisfy the gap condition.  Among them
are all eleven pure-run rays `q = 2^12 - 2^{12-t}` (`t = 2..12`):
`3072, 3584, 3840, 3968, 4032, 4064, 4080, 4088, 4092, 4094, 4095`.  For
`q = 3072` the state is `3 · 2^{A-1}`, `X = 2^{A-1}`, `b = [-2^{A-1}]_D in -H`
(twin, or merged when `-1 in H`), and the two candidate endpoints fail
separately — at `h = A-1` the block is `0^6 1` but the carry is the even
integer `D-1`, and at `h = A` the block is `96`, not `64`.

**Measured converse (computation, not theorem).**  Over the six rungs
`(65,41), (46,29), (27,17), (19,12), (13,8), (12,7)`, all `80` parameters with a
gap `>= 7` do read somewhere, and the ambient zero-read set is **exactly** the
1968-element gap-`<=6` set.  This is a set equality on the enumerated family,
not a proved converse: a gap `>= 7` makes an endpoint tape-eligible, but
whether the carry dips there is rung-dependent.  No single rung witnesses it
(each catches only `64`–`66` of the `80`), no three rungs do, and exactly two
**minimal 4-rung covers** exist — `{(65,41), (46,29), (27,17), (13,8)}` and
`{(46,29), (27,17), (19,12), (13,8)}` — so the measured converse genuinely
pools four conductors, and `(12,7)` sits in neither minimal cover.

**3. Depth filters sheets, not reads.**  Exhaustively over `Q` at four
descending rung families:

| depth | rungs added | keyhole-admissible | zero-read (admissible) | reading threads of 2048 |
|---:|---|---:|---:|---:|
| 3 | `(19,12),(13,8),(12,7)` | 100 | 92 | 75 |
| 4 | `+(27,17)` | 37 | 33 | 79 |
| 5 | `+(46,29)` | 4 | 4 | 80 |
| 6 | `+(65,41)` | 2 | 2 | 80 |

The two surviving admissible parameters at depth six are `3072` and `3584`.
Three added rungs create **5** new reading threads out of 2048 while the
principal-sheet condition removes **98 of the 100** admissible threads: sheet
attrition outruns read attrition by a factor of about twenty.  The conditional
density `92/100, 33/37, 4/4, 2/2` is **not monotone** — it dips at depth four —
and is not ambient density; the ambient zero-read counts are
`1973, 1969, 1968, 1968`.

**4. Consequence for a supply law.**  An eventual designated-read extinction
statement on this family is false, and not by a boundary case: any gate
recovering it would have to exclude `96.1%` of the family, characterised by a
condition on the 12-bit head that is independent of the conductor, the sheet
and the depth.  What clause 1 supplies in its place is a **rung-level**
criterion — the read law's window parameter `v` meets near-criticality of the
rung at the explicit inequality `(2^{v+1} - 1)|2^A - 3^K| >= 2^A`, whose only
spine failure is `(84,53)`.  Whether the reads that clause 1 cannot exclude at
near-critical rungs are the ones a supply law needs is the open question this
lead poses.

**Lens.**  Completion pair: the archimedean side is the tape (bit positions and
the 7-bit block), the 2-adic side the carry `B_h`; clause 1's inequality is
where the two prices meet, since `x' < 2^{A-v}` is archimedean and
`B = jD - x'` is 2-adic.  Sign-site: the `+1` enters through the carry, and the
sheet is computed separately on `H` and `-H` throughout — `(46,29)` is retained
as `merged` and never silently called `twin`.  Kill tests: nothing here
concludes a cycle kill, a divergence statement, or an all-orbits-home claim; an
L34 constant-stride ghost has no integer window state and no tape block, so it
cannot instantiate any certificate here; covariance has nothing to scale, since
the deciding data are an exact carry and an exact digit block.

**What is not claimed.**  No divergence, cycle, residual-class-membership,
shell-kill or Collatz implication; no asymptotic density; no statement about
orbits.  Clause 2 is about the posed 12-bit-head family with `2^{A-11}`
trailing zeros — clause 1 is general, clause 2 is not, and the family is
explicitly *not* representative of rung-scale states: at `(19,12)`, `29,650`
of the `524,287` nonzero residues read somewhere (`14,591` of them on the
keyhole cosets — the `7,955 + 6,636` reading points of
[[g2_divergence/L568_coset_minimum_reduction/leads/endpoint_height_reach/_index|endpoint_height_reach]]
clause 10's census — the rest on other-coset or non-unit bases), and none of
the `524,287` at its lowest set bit.  The converse in clause 2 is
computational evidence on six rungs.  No claim that the completion-reading
relation is L568's residual-orbit reading — that identification fails for the
local relation, as
[[g2_divergence/L568_coset_minimum_reduction/leads/orbit_selection_functional/_index|orbit_selection_functional]]
records; the standing selector witness `32984 + 2^732 + 2^926 + 2^1444`
terminates in 6646 shortcut steps with peak bit length 1445, freshly
recomputed.  Every parameter's finite-depth thread is realised by an actual
terminating orbit: the seed `q · 2^{A_top - 10}` halves through every
designated state and its odd part (below `2^12`) reaches 1 by direct
computation — for `q = 3072` this seed is `3 · 2^{A_top}`, reaching 1 in
`A_top + 5` shortcut steps.  Clause 1's mechanism (odd-times-odd parity plus a
size bound) is elementary; no novelty is claimed for the technique — what is
recorded is the exact threshold it produces and the spine table that threshold
induces.
