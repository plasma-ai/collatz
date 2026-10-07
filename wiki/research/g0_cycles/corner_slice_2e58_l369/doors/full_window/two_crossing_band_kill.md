---
name: research/g0_cycles/corner_slice_2e58_l369/doors/full_window/two_crossing_band_kill
desc: |
  Lead (worked instance, tier 0): explicit forty-cylinder family in
  every corner-cell band, excluded whole by one closed-form
  exact-integer certificate consuming the second crossing, no member
  scanned. At r = 20 (heights in (2^60, 2^62) above the cell floor)
  the forty classes kill 171,492,287,507 of 537,027,836,109
  first-order candidates, periodic density 327/1024; by L718's finite
  depth-two count they are 37.89% of all firing candidates and 77.09%
  of those caught beyond depth one.
tags: []
sources: []
status: open
created: 2026-07-31T23:24:34Z
updated: 2026-10-07T21:20:27Z
---

# research/g0_cycles/corner_slice_2e58_l369/doors/full_window/two_crossing_band_kill

[[research/g0_cycles/corner_slice_2e58_l369/doors/full_window/_index|..]]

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
`2^60` rung whose kill run the sibling rung_2e60 door leaves unasserted. The
band holds exactly `537,027,836,109` first-order candidates; the forty
classes kill exactly `171,492,287,507`, leaving `365,535,548,602`. Periodic
density exactly `327/1024`; refined to one common `2^32` period, 654 of the
2,048 first-order classes. No candidate integer is inspected by either the
proof or the count.

**Verdict — why this is a lead and not a route (ii) instrument.**

1. *It is a proper sub-family.*
   [[theory/g0_cycles/L718_finite_depth_two_corner_band/_index|L718's
   finite count at r = 20]] gives `C_1 = 230153615701` and
   `C_2 = 452598119648`. These forty cylinders all survive depth one,
   so their `171492287507` members are about **77.09%** of
   `C_2 - C_1 = 222444503947`, and about **37.89%** of C_2 itself.
   The separate Haar comparison is `(327/1024)/(sigma_1-sigma_2)`.
   L620's `1-sigma_2` is an infinite Haar alpha-test probability;
   the finite firing count requires the threshold and interval endpoints.
2. *Its threshold is explicitly proved.* `K - r >= 13` and the four
   rational margins certify this family through L620(B)'s displacement
   identity, using only `delta_2 >= 1`. The margins justify dropping the
   threshold check on these rows. The condition `alpha_nu > 1` alone
   does not suffice on arbitrary profiles; L620(B) retains H_nu.
3. *Its mechanism is in-tree.* On the 14 real small-cell instances
   checked, L369's BUDGET certificate at the same depth `n = s+h` kills
   every instance (BUDGET dominates the certificate on 10 of them and is
   marginally dominated on 4); no proof that it kills every reachable
   instance is recorded. On that evidence the family gains evaluation
   cost — a class-level closed form with no orbit walk — not exclusion
   power.
4. *Its periodic density does not settle scale.* The fixed family has
   r-independent periodic density `327/1024`; its finite count differs
   from that proportion by endpoint terms. Multiplying the smooth census
   law by a positive constant leaves its exponent `log_{3/2} 3` unchanged.
   That comparison explains why this family alone is not a full-window
   exclusion. It does not price another algorithm, identify sigma_2 with
   a finite residual, or prove that every possible cylinder construction
   has the same cost.

**Scope note that must ride with this content.** The *exclusion* holds for
every `1 <= r <= K-13` with no window hypothesis — it needs only
`R(x) = Delta x - N <= N q^r`, the two valuations and L620(B)'s displacement
identity (tier 0), never the floor-adic pinch. The *census reading* ("kills
this fraction of band `r`'s first-order candidates") does use the pinch's band
form, whose tie audit is certified for `r = 1..200` only; and it is vacuous
from about `r = 45`, where the main term of `N_r = F/(2 * 3^{r+1}) + O(1)`
drops below one candidate per band. The demonstration at `r = 20` sits well
inside both bounds (edge fractional parts 0.970489 and 0.793285).

**Prior art.** The first-order parametrization `x = 2^k a - 1` with
`y = 3^k a - 1` is Simons–de Weger's local-minimum ascent form (Acta Arith.
117 (2005) 51–70;
[[../library/simons_de_weger_2010_mcycles_bounds/_index|author-hosted v1.44,
2010]], §2.1, p. 5). Their exclusions run
through a global chain equation and transcendence estimates and reach
`m <= 75`; nothing published reaches this cell's `m = 92`, nor these heights.
The shared object is the consecutive-odd run, and it is not novel; the
cylinder certificate is not a re-encoding of their theorem.
