---
name: theory/wall/value_floors/L312_mean_lag_floor
desc: |
  L312 (mean-lag floor): the lag-value reader splits. Sup-lag
  growth is NOT forced -- an engineered bounded-lag stream
  threads every committed cap-2 clause (dead). THE MEAN-LAG
  FLOOR SURVIVES: on a divergent shortcut orbit with cofinal
  coasts and eventual depth cap 2, the exact ledger
  R_J = (2c-3)L' - 3cJ' - 3C is forced to +infinity, so the
  inter-chain lag mean is at least tau = 3c/(2c-3) in the
  limsup; tau < 27 is one big-int compare, and every
  re-certification tolls exactly c bits. Proved; map: T.
tags: []
sources: []
id: L312
statement: |
  Setting as on
  [[theory/wall/value_floors/L310_blindness_boundary/_index|L310]] (the
  shortcut map T, depth v(x) = v_2(x+1), coasts = indices with
  D3 = 0, segments = coast-to-coast windows). Throughout, c
  denotes the constant log2(124/41), carried exactly as integer
  pairs a + b c with signs decided by one big-integer compare
  (a + b c > 0 iff 124^b 2^a > 41^b for b >= 0); note 2c - 3 > 0
  iff 15376 > 13448. CANDIDATE: lag-value readers -- exact
  functionals of the lag sequence (l_j) between consecutive coast
  anchors. The verdict splits.
  (i) SUP-LAG: NOT FORCED (dead). There is an explicit
  certificate stream -- the ramp-tight 27-step segment word
  0 0 1 0 (1 1 0)^7 1 1 (17 odd steps) repeated -- that satisfies
  every committed wall clause of the depth-capped flat-return
  regime at cap 2 (offset after each coast even, odd-runs <= 2,
  every run of length L entering at offset k from its coast obeys
  3L <= 2k, pd-free gaps <= 3, coast-to-first-pd <= 4, coast set
  exactly the multiples of 27) with per-segment funded compare
  124^17 > 41^17 2^27 and lag sequence CONSTANT at 27. The stream
  is an engineered word-level object with no integral realization
  claimed -- indeed its cell (17 odd, 27 steps) is subcritical
  (3^17 < 2^27) and realization-dead for funded segments, the
  realized corridor floor being the (19, 30) cell (L307) -- but
  certificate-level existence is all the verdict needs: no
  committed-wall argument forces sup-lag growth under
  divergence-compatibility.
  (ii) THE MEAN-LAG FLOOR (Theorem ML): survives, with forced
  growth proved. Hypotheses: a divergent T-orbit (values tend to
  infinity), coast times cofinal, eventually all depths <= 2;
  work past the horizon where the cap holds and all values are
  >= 41. Call a segment a CHAIN step if its lag is 1 (one
  halving, exactly -1 bit) and INTER-CHAIN if its lag is >= 2;
  let C_J, J'_J, L'_J be the running chain count, inter-chain
  count, and inter-chain lag mass over the first J segments.
  Then: (a) every inter-chain segment obeys
  3 Delta log2 x <= l (2c - 3) - 3c, and every chain step has
  3 Delta log2 x = -3; (b) the reader
  R_J = (2c - 3) L'_J - 3c J'_J - 3 C_J satisfies
  R_J >= 3 log2(x_{s_J} / x_{s_0}), and divergence forces
  R_J -> +infinity -- full limit, not limsup; (c) J'_J ->
  infinity, and therefore limsup_J L'_J / J'_J >= tau :=
  3c / (2c - 3) (approximately 24.78; display only) -- the
  MEAN-LAG FLOOR, an aggregate demand on the lag VALUES that no
  per-segment or windowed wall states; (d) THRESHOLD IDENTITY:
  27 (2c - 3) - 3c = 3 (17 c - 27) exactly, so tau < 27 iff
  17 c > 27 iff 124^17 > 41^17 2^27 -- the corridor first-cell
  compare -- and the ramp-tight (17, 27) cell clears the mean-lag
  line by exactly the slack 3(17c - 27) reader units;
  (e) INTEGER CERTIFICATE FORM: on any run of consecutive
  ramp-eligible segments, x_end^3 41^(2L'-3J') 2^(3L'+3C) <=
  x_start^3 124^(2L'-3J'), and unconditionally
  x_end 41^SumO 2^SumN <= x_start 124^SumO on every 41-fenced
  consecutive-segment run.
  (iii) THE TOLL: floor((2N-3)/3) = floor(2N/3) - 1 at every N,
  so at the cap-2 floor each re-certified cone costs its segment
  exactly one odd slot = c bits of growth ceiling; R_J is the
  running ledger of that toll, moving at every re-issue. CHAIN
  RATIONING at the minimum cell: a period of ramp-tight (17, 27)
  segments affords one chain step per SEVEN funded segments and
  not one per six -- signs by exact compares 124^119 > 41^119
  2^190 and 124^102 < 41^102 2^163.
  (iv) NOT A KILL (loud): the floor is a necessary condition on
  divergence, not a bound on integral orbits -- the reader sees
  and prices re-certification; it does not confront it. A kill
  via this reader needs a committed wall bounding R_J (or the
  lag mean) ABOVE on integral orbits; none exists and none is
  claimed. An integral orbit whose lag stream keeps R_J bounded
  above is thereby certified NOT to be a divergent cofinal-coast
  orbit of eventual depth cap 2.
status: proved
tier: 0
depends_on: [L296, L310]
created: 2026-07-23T23:20:00Z
updated: 2026-10-07T20:13:35Z
---

# theory/wall/value_floors/L312_mean_lag_floor

[[theory/wall/value_floors/_index|..]]

[[theory/wall/value_floors/L312_mean_lag_floor/_proof|_proof]]: Proof of L312 (mean-lag floor): the sup-lag refutation by the
bounded-lag certificate stream; Theorem ML -- factor bound
derived in place, ramp consumed, ledger summed, divergence
pigeonholed, floor extracted; the threshold identity
27(2c-3) - 3c = 3(17c-27); the toll and rationing arithmetic;
and the honest not-a-kill close.

[[theory/wall/value_floors/L312_mean_lag_floor/evidence/_index|evidence/]]: Machine evidence for L312: pair algebra and the threshold
identity in exact big-integer arithmetic, the ramp re-verified
exhaustively at word level, the bounded-lag witness stream
against the full clause inventory, the toll identity, the
rationing compares both routes, the in-vivo cubed ceiling and
telescope on the documented battery, and the negative
convergent-control reader pair. Quick ~0.5 s, full ~1 s; exit
0 = green.

***

**Significance.** The first functional to survive the blindness
boundary: an anchor-stream reader whose growth is FORCED by
divergence, from committed objects, with an exact threshold
constant. The split verdict is the content -- pointwise demands
on lags (sup growth) are not forced, because bounded-lag
certificate streams thread every committed clause; what
divergence cannot dodge is the AGGREGATE: the running mean of
inter-chain lags is pinned at or above tau = 3c/(2c-3), in the
limsup. The threshold identity is the page's pivot fact: tau < 27
is EQUIVALENT, by exact pair arithmetic, to the corridor's
first-cell big-integer compare -- one integer comparison carries
both the corridor funding fact and the mean-lag clearance. Every
re-certification of the quiet cone tolls exactly c bits of growth
ceiling: the first value-denominated price of the flat-return
regime's re-issued promise.

**Conventions.** As on
[[theory/wall/value_floors/L310_blindness_boundary/_index|L310]];
segments and lags read the coast-anchor stream. On this page c is
the constant log2(124/41), never a sign (the sign-pair convention
of [[theory/wall/value_floors/L316_entry_germ_margin_law/_index|L316]]
does not appear: everything here is on the 3n+1 side). All
verdict arithmetic is exact -- integer-pair algebra a + b c and
big-integer compares; decimals are display only. "Funded" means
the segment ends at least as high as it starts with odd points
>= 41; "ramp-eligible" means inter-chain with in-segment depth
cap 2, where the committed ramp 3O <= 2l - 3 (L296) applies.
Classification under L310's gate: lag-value functionals are
anchor-stream readers (class A) -- no bounded window computes
R_J, no per-point column carries the stage-J value.

**Scope.** Consumed committed inputs, cited not re-derived: the
ramp 3O <= 2l - 3 on inter-chain cap-2 segments
([[theory/wall/wallb/d1/L296_recert_quantum/_index|L296]]; re-verified
exhaustively at word level in evidence for l <= 20), the corridor
funding floor and first-cell data (the same
[[theory/wall/wallb/d1/L296_recert_quantum/_index|L296]]), the
flat-return frame and clause inventory
([[theory/wall/wallb/d1/L294_coast_pin/_index|L294]],
[[theory/wall/wallb/d1/L295_flat_return_ledger/_index|L295]]), and the
realized-corridor pinch at the (17, 27) cell
([[theory/wall/wallb/d1/L307_schedule_cycle_bridge/_index|L307]]). The
one-line factor bound (3x+1)/(2x) <= 62/41 at odd x >= 41 is
derived in place on the
proof page rather than consumed. The floor is proved at depth cap
2 on this page; the cap-3 extension, consuming the sibling ramp
stratum with its exceptional cell, stands as
[[theory/wall/value_floors/L472_mean_lag_floor_cap3/_index|L472]], and
the per-cap route it instantiates is recorded on the
[[research/wall/value_floors/mean_lag_floor_l312/doors/deeper_caps/_index|deeper_caps]]
door. Every divergent-side object on this page is an engineered
word; the convergent-control comparison is a datum on finite
realized data, not a theorem about all convergent orbits.
"Eventually" inherits the finite exception horizons of the
hypotheses; nothing is claimed uniform over the orbit head.

**Area frame.** [[theory/wall/_index|The wall chapter's value-reading
face gains its one surviving reader here, graded loud as
not-a-kill: the mean-lag floor is a forced necessary condition on
cofinal-coast divergence — every re-certified cone tolls exactly c
bits — while the kill-completing jaw, an integral upper wall on the
ledger, is the open door; the sup-lag half of the candidate is a
graded dead end killed by an engineered certificate stream]].

**Standing.** Proved (see [_proof.md](_proof.md)); the assembly is
self-contained given the cited ramp, and every constant is
machine-certified. Machine evidence green in quick and full
modes: the witness stream is built and checked against the full
committed clause inventory with lag sequence constant 27; the
threshold identity, positivity compares, toll identity, and the
four rationing compares are verified in exact big-integer
arithmetic; the ramp is re-verified exhaustively over all
admissible segment words of length <= 20; the per-segment cubed
ceiling, the exact chain halvings, and the unconditional
telescope are verified in vivo on every 41-fenced segment of the
documented battery; and the convergent controls aggregate the
battery's realized lag stream to a NEGATIVE reader pair, far
under the line. On 2026-10-07 the statement's display value of tau
was corrected from 24.76 to 24.78 (tau = 24.781...); the exact
threshold and every compare are unchanged. On 2026-10-07 `depends_on` was
completed from [L310] to [L296, L310]: Step 1 of the proof consumes L296's
ramp 3O <= 2N - 3 (Theorem RC1, segments with N >= 2 and 1-runs of length
<= 2) verbatim, and L296 stands proved at tier 0, as this card does.

## Roadmap

- [x] Proved: the sup-lag refutation by the bounded-lag certificate
  stream, and Theorem ML with the floor tau = 3c/(2c - 3), the
  threshold identity, the toll, and chain rationing, on
  [_proof.md](_proof.md); tier 0, author-recorded.
- [x] Machine evidence green in quick and full modes (the witness
  stream against the full clause inventory, exact pair algebra and
  big-integer compares, in-vivo legs, negative convergent
  controls).
- [x] The cap-3 extension stands as
  [[theory/wall/value_floors/L472_mean_lag_floor_cap3/_index|L472]]; the
  hunt above the ledger is closed by
  [[theory/wall/value_floors/L471_segment_exchange_ledger_collapse/_index|L471]].
- [ ] The kill-completing jaw -- an integral upper wall on R_J:
  [[research/wall/value_floors/mean_lag_floor_l312/doors/integral_upper_wall/_index|integral_upper_wall]].
- [ ] Deeper caps beyond L472's cap 3:
  [[research/wall/value_floors/mean_lag_floor_l312/doors/deeper_caps/_index|deeper_caps]]
  (dormant).

**Next:**
1. Work the integral upper wall as segment pricing on the corridor
   terrain -- an aggregate statement over the occupied (O, N) cells
   of a real orbit; the certificate stream satisfies wall and floor
   at once, so the wall must consume integrality beyond the
   word-level clause system.

## Research

Approaches and exploratory work concerning L312 are collected in
[[research/wall/value_floors/mean_lag_floor_l312/_index|its research collection]].
