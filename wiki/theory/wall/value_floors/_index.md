---
name: theory/wall/value_floors
desc: |
  The value-reading floors: exact lower bounds on the chain quantity
  rho read from entry data (the 2-adic germ of the starting value)
  and from window/band data, with their sharpness envelopes, the
  sign split at the orientation cap, and the boundary of what
  cone-collapsed reader data can certify: the mean-lag floors at
  depth caps 2 and 3 and the segment-exchange closure of the hunt.
tags: []
sources: []
created: 2026-07-23T22:32:13Z
updated: 2026-10-07T20:29:29Z
---

# theory/wall/value_floors

[[theory/wall/_index|..]]

[[theory/wall/value_floors/L310_blindness_boundary/_index|L310_blindness_boundary/]]: L310 (blindness boundary): for the shortcut map T with coast
anchors (D3 = 0), the reader classes blind to quiet-cone
re-certification are named exactly (windowed and column
readers); the hunt space is the complement, anchor-stream
readers. CONE-DATA COLLAPSE: coast cones are congruent
translates with tightening exactly twice the lag, so coast-cone
geometry IS the lag sequence. WINDOW LOCALIZATION: under cap M
the coast test is w(M) = ceil(3M/2) - 1 windowed, minimally.
Proved; map: T.

[[theory/wall/value_floors/L311_cone_nesting_death/_index|L311_cone_nesting_death/]]: L311 (cone-nesting death): the first candidate reader of the
flat-return hunt -- cone-nesting depth at coast anchors -- is
dead as a kill mechanism. Strict tightening is universal (the
cross-anchor quantum is 2 x lag > 0 always), so the functional
is the anchor count; its divergence merely restates the
cofinal-coast case hypothesis; and the convergent family 2^j
realizes exactly j - 1 coasts, so no true integral wall bounds
what it reads. Proved dead-end verdict; map: T.

[[theory/wall/value_floors/L312_mean_lag_floor/_index|L312_mean_lag_floor/]]: L312 (mean-lag floor): the lag-value reader splits. Sup-lag
growth is NOT forced -- an engineered bounded-lag stream
threads every committed cap-2 clause (dead). THE MEAN-LAG
FLOOR SURVIVES: on a divergent shortcut orbit with cofinal
coasts and eventual depth cap 2, the exact ledger
R_J = (2c-3)L' - 3cJ' - 3C is forced to +infinity, so the
inter-chain lag mean is at least tau = 3c/(2c-3) in the
limsup; tau < 27 is one big-int compare, and every
re-certification tolls exactly c bits. Proved; map: T.

[[theory/wall/value_floors/L316_entry_germ_margin_law/_index|L316_entry_germ_margin_law/]]: L316 (entry-germ margin law): for signed Syracuse chains of r odd
steps from odd v_0, with germ d = v_2(v_0 + c), the chain quantity
rho equals the blind bar 3^r - 2^r iff d >= r; at 1 <= d <= r-1 it
pays the exact premium floor 2^d(3^(r-d) - 2^(r-d)) with
v_2(rho - bar) = d exactly. Spectrum gap 2^(r-1); INTO-1 attainers
at every (c, r, d) in a truncated residue class of E mod 2*3^(r-1).
Sign-covariant pair, both signs verbatim. Proved; map: Syracuse
form of C and its 3n-1 twin.

[[theory/wall/value_floors/L317_band_window_floor/_index|L317_band_window_floor/]]: L317 (band window floor): every +1 INTO-1 chain of r odd steps in
the band 2^E <= 2^B 3^r (r >= B+1 >= 2) has rho >= bar_3(r) +
2^B(3^(r-B) - 2^(r-B)) -- above the blind bar by 3^r(2/3)^B - 2^r.
Sharp at B = 1; one-sided (the 3n-1 diagonal is in-band at rho =
bar exactly, failing by the full premium at every r >= B+1);
per fixed B the in-band population is finite in r (B = 1..5,
r >= B + 1: 1, 2, 5, 13, 28 chains). Proved; map: Syracuse form
of C and its 3n-1 twin.

[[theory/wall/value_floors/L471_segment_exchange_ledger_collapse/_index|L471_segment_exchange_ledger_collapse/]]: L471 (segment exchange + ledger collapse): the committed cap-2
wall system is CLOSED UNDER SEGMENT EXCHANGE -- every
reordering of a legal segment-block multiset stays legal with
coast set == seams (Theorem X1), so order readers die: P1/P2/P3
realize multiple values across legal streams at one pair. Corollary LC: committed-forced anchor-stream
functionals factor through the lag multiset, whose forced
inventory is the anchor count plus R_J; the reader hunt closes
above the ledger. Proved; map: T.

[[theory/wall/value_floors/L472_mean_lag_floor_cap3/_index|L472_mean_lag_floor_cap3/]]: L472 (mean-lag floor at cap 3): L312's Theorem ML extended to
depth cap 3. Divergence with cofinal coasts under an eventual
depth cap of 3 forces the exact ledger R3_J = (3c-4)L' - 6cJ' -
4C + (4c-12)E to +infinity, so the inter-chain lag mean exceeds
tau_3 = 6c/(3c-4) in the limsup; tau_3 < 14 is the cap-3
floor-cell compare re-read; the exceptional l = 3 cell carries
its own reader term (folding it into the ramp is unsound by
exactly c); a deeper cap LOWERS the floor. Proved; map: T.

***

The value-reading floors price what partial data about a chain's
start certifies about the chain quantity rho, and — on the cone
side — what collapsed reader data can certify at all. The two
entry/band rows share one shape: a blind bar (3^r - 2^r, what no
reading can beat), an exact premium formula for what the reading
adds, and constructive attainment making every floor sharp where
it claims sharpness. The sign split is their wall content: the
entry-germ law is sign-covariant (both signs pay the same premium
verbatim), while the band floor is one-sided — the 3n-1 diagonal
rides the blind bar in-band at every length, so no band-read floor
can be strengthened to a sign-symmetric statement. Value read from
entry or band data therefore bounds rho exactly but never
separates the two signs by more than the orientation cap already
grants. The cone rows price the reader side of the same wall:
coast-cone geometry collapses to the lag sequence (L310, with the
blind reader classes named exactly), the first candidate reader is
a proved dead end (L311), and what survives is a mean floor — at
depth cap 2 the inter-chain lag mean is at least tau = 3c/(2c-3)
in the limsup, with every re-certification tolling exactly c bits
(L312), and at cap 3 the floor tau_3 = 6c/(3c-4) is lower (L472).
Segment exchange then closes the hunt at the cap-2 floor (L471):
order readers die, every forced anchor-stream functional factors
through the lag multiset, whose forced inventory is the anchor
count and the growth of R_J, so a reader-lane kill there needs an
integral upper wall on R_J.
