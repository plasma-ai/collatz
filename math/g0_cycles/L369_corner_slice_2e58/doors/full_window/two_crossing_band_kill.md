---
name: g0_cycles/L369_corner_slice_2e58/doors/full_window/two_crossing_band_kill
desc: |
  Lead (worked instance, tier 0): an explicit forty-cylinder family in
  every corner-cell band, excluded whole by one closed-form exact-integer
  certificate consuming the second crossing, with zero members scanned.
  Demonstrated at r = 20 (heights strictly inside (2^60, 2^62) above the
  cell floor, above both L369's asserted 2^58 slice and the unasserted
  2^60 rung): forty periodic classes kill exactly
  171,492,287,507 / 537,027,836,109 first-order candidates, periodic
  density exactly 327/1024. Superseded as a law by L620 but retained as
  the door's calibration: it is 77.09% of the exact depth-2 kill.
tags: []
sources: []
status: open
created: 2026-07-31T23:24:34Z
updated: 2026-07-31T23:24:34Z
---

# g0_cycles/L369_corner_slice_2e58/doors/full_window/two_crossing_band_kill

[[g0_cycles/L369_corner_slice_2e58/doors/full_window/_index|..]]

***

**Standing: worked instance, tier 0, author-recorded. Not a route (ii)
completion — see the verdict below.**

**The construction.** For band `r` write a first-order candidate as
`x + 1 = 2^{r+1} v`, `g = v_2(v)`, `s = r+1+g`, `u = v/2^g`, and let
`d = v_2(3^s u - 1)`, `y = (3^s u - 1)/2^d`, `h = v_2(y+1)`. The four
disjoint cylinder families

| family | `g` | `d` | allowed `h` | first-only coeff | worst `alpha` | `beta` |
|---|---:|---:|---:|---:|---:|---:|
| P0 | 0 | 1 | 1,2,3 | `2/3` | `86/81` | 3 |
| P1 | 1 | 1 | 1 | `4/9` | `28/27` | 3 |
| P2 | 2 | 2 | 1,2,3,4,5 | `8/9` | `6856/6561` | 7 |
| P3 | 3 | 2 | 1 | `16/27` | `272/243` | 7 |

are each excluded whole for every `1 <= r <= K-13` by
`(3/2)^13 (alpha - 1) > beta` with
`alpha = (2^d - 1) q^{g+1} + 2^d q^{g+1+h}`, `beta = 2^{d+1} - 1`,
`q = 2/3` — the four margins being `98415/8192 > 3`, `59049/8192 > 3`,
`71685/8192 > 7`, `190269/8192 > 7`. Every row has first-only coefficient
`< 1`, i.e. every row **survives** this door's recorded first-jump law, so
the second crossing is load-bearing in all four. The class counts
`(7, 1, 31, 1) = 40` are `r`-independent because the family test depends on
`s` only through `3^s mod 2^{ubits}`, whose order in `s` divides
`2^{ubits-2}` — one period of `s` settles every `r`.

**The demonstration band.** `r = 20`, edges
`b_21 = 11237254149094126013277` and `b_20 = 11238380378094678391265`.
Every integer of the band lies between `2252458001104755976` and
`3378687001657133964` above the cell floor, i.e. strictly inside
`(2^60, 2^62)` — above L369's asserted `2^58` slice **and** above the
`2^60` rung whose kill run this claim's sibling door leaves unasserted. The
band holds exactly `537,027,836,109` first-order candidates; the forty
classes kill exactly `171,492,287,507`, leaving `365,535,548,602`. Periodic
density exactly `327/1024`; refined to one common `2^32` period, 654 of the
2,048 first-order classes. No candidate integer is inspected by either the
proof or the count.

**Verdict — why this is a lead and not a route (ii) instrument.**

1. *It is a proper sub-family.* The exact depth-2 kill density is
   `1 - sigma_2 = 0.842783351673594...` (L620); this family, plus the
   first-jump law it sits inside, totals `0.747905185`. The forty cylinders
   are **77.09%** of what the second crossing actually kills. The exact law
   needs no table.
2. *Its threshold is not load-bearing.* `K - r >= 13` and the four rational
   margins are the `nu = 2, delta_2 = 1` instance of L620 (B)'s single
   criterion `alpha_nu > 1`.
3. *Its mechanism is in-tree.* L369's BUDGET certificate at the same depth
   `n = s+h` already kills every reachable instance (checked on 14 real
   small-cell instances; BUDGET dominates the certificate on 10 of them and
   is marginally dominated on 4, killing all 14). What the family buys is
   evaluation cost — a class-level closed form with no orbit walk — not
   exclusion power.
4. *It cannot change the growth exponent.* The killed density is
   `r`-independent, so the filtered census keeps the exponent
   `log_{3/2} 3 = 2.7095...`; the filtered growth coefficient is
   `46 sigma_2 = 7.232 > 1` and there is no crossover to enumeration scale.

**Scope note that must ride with this content.** The *exclusion* holds for
every `1 <= r <= K-13` unconditionally — it needs only `E(x) <= N q^r` and
the two valuations, never the floor-adic pinch. The *census reading* ("kills
this fraction of band `r`'s first-order candidates") does use the pinch's band
form, whose tie audit is certified for `r = 1..200` only; and it is vacuous
past `r ~ 46`, where `N_r = F/(2 * 3^{r+1}) + O(1)` drops below one candidate
per band. The demonstration at `r = 20` sits well inside both bounds
(edge fractional parts 0.970489 and 0.793285).

**Prior art.** The first-order parametrisation `x = 2^k a - 1` with
`y = 3^k a - 1` is Simons–de Weger's local-minimum ascent form (Acta Arith.
117 (2005) 51–70; author-hosted v1.44, 2010, §2). Their exclusions run
through a global chain equation and transcendence estimates and reach
`m <= 75`; nothing published reaches this cell's `m = 92`, nor these heights.
The shared object is the consecutive-odd run, and it is not novel; the
cylinder certificate is not a re-encoding of their theorem.
