---
name: theory/g1_tower/L217_ostrowski_battery_negative/geography
desc: |
  The rotation-coordinate geography of the straggler threshold
  offsets (the battery's companion slice): three-distance necessity
  of first entrances (every observed n* on the record family
  q_k* + t* q_{k*+1}), sign covariance realized as a CF parity split
  (+1 offsets approached by odd-k* records, -1 by even-k*), and the
  anchor-shadow regime -- no straggler-deciding simple cut separates
  from its anchor before depth 53, while generation-2 composites
  separate at depth 3.
tags: []
sources: []
created: 2026-07-23T20:40:00Z
updated: 2026-10-07T20:08:24Z
---

# theory/g1_tower/L217_ostrowski_battery_negative/geography

[[theory/g1_tower/L217_ostrowski_battery_negative/_index|..]]

***

Before the digit battery ran, the same machinery produced the
rotation-coordinate geography of the target offsets: where each
threshold sits on the circle relative to the lattice
P_b = {frac(j alpha) : 1 <= |j| <= b}, when it first separates from
its anchor, and which record first enters its gap. The geography is
bookkeeping -- by construction it can never be battery evidence (its
headline facts are forced by three-distance theory) -- but it is the
part of the picture that survives the negative verdict with
explanatory force. The evidence run re-derives its headline facts.

**Three-distance necessity, observed.** The first entrance into the
gap of width d = |delta| on the offset's side is always a one-sided
record n* = q_k* + t* q_{k*+1} (t* = 0 at a convergent) -- forced by
minimality; the evidence confirms it by direct enumeration at
delta_+(5, 3). Examples the
evidence re-derives: delta_+(103, 2): n* = 306 = q_7;
delta_+(70313, 1): n* = 79335 = q_11; delta_+(5, 3):
n* = 29 = q_3 + 2 q_4; the composite delta2_+(5, 3, 2):
n* = 17 = q_3 + q_4.

**Sign covariance, realized structurally.** The eps = +1 offsets
(negative: thresholds below their anchors) are approached by ODD-k*
records, the eps = -1 twins by EVEN-k* -- opposite CF parity
classes, forced by the alternating sign eta_k = (-1)^k |eta_k|. The
twin families live on opposite parity classes of the same record
ladder; class naming carries (eps, side, parity) end to end, and
nothing in the battery is blind to the sign reflection.

**The anchor-shadow regime -- the explanatory fact.** Define the
anchor-separation depth b*(tau, j0) = min{b : some j with
1 <= |j| <= b has frac(j alpha) strictly between the anchor
frac(j0 alpha) and the threshold tau}; equivalently, the smallest
|n + j0| over the first-entrance candidates n of both directions.
Over the straggler-deciding simple offsets the minimum is b* = 53
(u = 103, m = 2, at the j0 = 0 anchor; own-anchor minima >= 53), and
the maximum reaches 190,535..190,537 -- both members of one
colliding state (u = 562537 and u = 1125001 at m = 2, offsets
differing by a factor 2) land in the same beta-window k1 = 13 and
share the record n* = q_13 = 190,537. Consequence: at census depths
b <= 5 EVERY straggler-deciding simple cut is still inside its
anchor's shadow -- the exact quantification of why a small-depth
census cannot separate these cuts, with no digit structure needed to
explain the plateau. Contrast: generation-2 composites reach b* as
small as 3 (u = 11, m = 1, m' = 2, where w/u = 7/88 is large) --
two-additive-term cuts escape the shadow at tiny depth.

**On-lattice degeneracy (exact, composite-only).** A simple offset
delta_eps(u, m) can never lie in Z + Z alpha: it would force
u (2^m - 3^b) = eps, so u | 1 -- impossible for u >= 5. Composites
escape the parity argument because the additive constant can absorb
the unit: the control offset delta2_-(7, 1, 2) = log2(63/56)
= log2(9/8) = 2 alpha - 3 = beta_2 EXACTLY (witness: with
c = 2^2 + 3 = 7, the identity u (3^b - 2^(m+m')) = -eps c reads
7 (9 - 8) = 7), collapsing
that cut's circle position onto the lattice point frac(2 alpha) --
an exactly-degenerate cut whose predicate is constant. The battery's
strict admissibility rule excludes the row (its digits terminate
exactly); target tables are on-lattice-free a priori by the parity
argument (simple) and by check (composite).
