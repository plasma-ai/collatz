---
name: theory/g1_tower/L308_tower_ledger/boundary_map
desc: |
  The twelve-cell boundary map of the checkpoint-tower gap: every
  tower face named by inventory, clock, rate, and density, each cell
  carrying a full-word verdict (dead / attained / fenced / open) and
  its evidence. The map is closed as a map -- no cell is unverdicted;
  the two open cells (the moving-inventory deep-top and its
  value-saturated horn) carry exact readable signatures, and the
  kill-side and build-side stall sentences name the precise slack:
  m-residue steering that no committed wall reads.
tags: []
sources: []
created: 2026-07-23T21:40:00Z
updated: 2026-10-18T10:04:43Z
---

# theory/g1_tower/L308_tower_ledger/boundary_map

[[theory/g1_tower/L308_tower_ledger/_index|..]]

***

The synthesis deliverable of the tower confrontation: the gap's
realizability boundary as a twelve-cell map, kill-side
([[theory/g1_tower/L308_tower_ledger/_index|L308]]) and build-side
([[theory/g1_tower/L309_tower_forge/_index|L309]]) folded together.

## Reading conventions

Every cell states its inventory (anchored / moving-re-anchored /
elapsed-clock envelope; integral carriers throughout), its clock
(window vs elapsed -- the two-clocks statement TL3 binds), and its
evidence (a committed wall-owned row cited, or a pinned leg of this
area's evidence). Constants: L3 := log2 3; delta*_B :=
1/log2((3B+1)/B) (the density-floor ladder); delta*_3 < delta*_41
< 1/L3 (certificate 372 < 410 and the ladder table). The lock-pinch
clauses (a)/(b)/(c)/[d2]/(e) are consumed content, minted in this
corpus as [[theory/g1_tower/L521_lock_pinch_package/_index|L521]] (the
narrative frame stays under L305's atlas). Verdict words in full.

## The twelve cells

| # | cell (inventory, clock, rate c, density) | verdict (words in full) | evidence |
| --- | --- | --- | --- |
| 1 | window-clock c > 2/3, any inventory | DEAD unconditionally | OL1/RC0 (committed, cited) |
| 2 | window-clock c = 2/3, finite consecutive-pd spans | ATTAINED in vivo (117-step chained-saturated staircase) | L309 F1 |
| 3 | elapsed-clock c in (log2(62/41), 2/3], at scale | DEAD (value system); exhibits live to N* ~ (n+1)/(c - log2(62/41)) off their start term only | lock pinch (e) consumed + TL3/TL4 (this claim); L309 FG5 |
| 4 | the Q = 0 saturated face at scale (all hops cone-tied) | DEAD at scale (its rate 2/3 sits above the value wall; span <= 15 (C_s + eta~) by (e) at rate 2/3, CITED); exact anatomy: drain recurrence with equality, dv even, OL4-boundary ridden, drain >= g/15 bits per stage, m = 1 endpoint is the pure germ point 2^t - 1 with LTE-readable coast | lock pinch (e) cited + [[theory/g1_tower/L308_tower_ledger/scale_ledger\|scale_ledger]] SL2 |
| 5 | anchored funding-window tower, divergent orbits | DEAD (committed) | lock pinch (b)/(c) + the wall lane's scope annotation (consumed) |
| 6 | the anchored SUB-CRITICAL DENSITY REGIME itself (delta < delta*_3 on >= 41 windows, funded or not) | START-TERM-BOUNDED: N <= 13 log2 x_s, rational constant from three integer certificates (gamma > 1/13); no N_i -> infinity hypothesis is realizable there | lock pinch (b) route 2 (committed, cited) specialized by scale_ledger SL1; in vivo 9,430 prefixes inside the tighter realized form, max ratio 9.4 of 13 |
| 7 | moving/re-anchored funding-window tower | FENCED per-start, NOT killed (each window of length N re-banks ~(13/5) eps L3 N bits at its own start); realized re-anchored at finite horizons; the successor kill must read the BANKING mechanism | lock pinch [d2] (consumed) + L309 F2 |
| 8 | ch-2 (ladder) towers above depth 2 | DEAD (committed) | the channel kills FL1/FL2 (consumed) |
| 9 | pure ch-1 towers, finite horizon | REALIZED -- no realizability kill available on ch-1; any kill must read values/positions on the tower | L309 F1 + the cascade prior art (folded under L305's atlas, cited) |
| 10 | THE SURVIVOR FACE: elapsed-clock deep-top, c <= log2(62/41) -> L3 - 1, density >= (1 + c)/L3, moving inventory | OPEN -- value-consistent by construction; the committed reads are (e)'s density-rate coupling and [d2]'s per-start price; the unread data is m-residue steering / arrival positions (TL2 = the atlas's positional requirement, the same statement read from two sides) | TL2 (this claim) + lock pinch (e) and the atlas's "what any G1 proof must read" list (cited) |
| 11 | the value-saturated horn of the survivor face (TL4, bounded m, same-m germ recurrence) | OPEN with its signature EXACT: window density two-sided-pinned delta_w = (1 + dv/N - eta+/N)/L3, no start term, strictly above 1/L3 once dv > eta+, ribbon eta+/N < (1 - delta_w)/29 once even points are >= 42, shrinking as values grow -- a committed-record read of bounded-m recurrence | scale_ledger SL3 (the +1-mirror identity) |
| 12 | the collar (L3 - 1, log2(62/41)) x (delta*_41, 1/L3): finite-value cells | CERTIFICATED per-B: two-sided integer brackets for delta*_B and the rate cap at B = 3, 41, 2^10, 2^20; both ladders pinch monotonically toward (1/L3, L3 - 1); at scale the committed pinch binds | scale_ledger SL4 table |

## The map's verdict sentences

(i) KILL-SIDE STALL, exactly: every committed wall combination
closes every tower face EXCEPT cells 10/11 -- the moving-inventory
deep-top at density >= (1 + c)/L3 riding value growth. What fails
to close it is that every committed wall reads depths, gaps,
densities, or values, while the face's steering data is m-residue /
arrival positions (TL2; the atlas's positional requirement); the
exact slack arithmetic is the [d2] re-banking price the face pays
legally from above-critical stretches.

(ii) BUILD-SIDE STALL, exactly: every attempted family (the forge's
F1/F2; the atlas's cascade prior art) stops at horizon ~ seed bits
(1 pinned bit per planted step, L309 FG3 -- independently recomputed
on a fresh construction), plus LOCK-mortality N* < 15 (n + 1)
regardless of engineering above the value wall (L309 FG5); no
attempted family reaches inf-horizon, and none can without a
mechanism that manufactures its own congruence budget en route (the
banking mechanism of cell 7, unrealized).

(iii) The area's named gap as posed (the sub-critical-forced linear
tower): its anchored reading is COMMITTED-DEAD at scale (cell 5);
its density hypothesis is START-TERM-BOUNDED wholesale (cell 6);
what survives of the gap is exactly the deep-top face (cells
10-11) -- the door's G1 residual as the honest scope names it, with
the value-saturated horn's signature pinned (cell 11).

The map is CLOSED as a map: no cell is unverdicted; the two OPEN
cells carry their exact readable signatures and their owner (the
door's corridor/value line).
