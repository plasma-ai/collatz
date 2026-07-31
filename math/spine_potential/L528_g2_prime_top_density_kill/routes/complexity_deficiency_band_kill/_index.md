---
name: spine_potential/L528_g2_prime_top_density_kill/routes/complexity_deficiency_band_kill
desc: |
  The complexity-deficiency kill of the band family: FLOOR's value pin
  makes the escape clock exponential in word length on log-bounded-rho
  corner words, and Theorem A forces factor complexity at least the
  escape clock -- so every subexponential-complexity corner word (the
  whole greedy band family) dies as an orbit word, fencing the corner's
  enemies to entropy-rich words. One owed leg: the subexponential
  ceiling for band words (measured saturated-linear; target O(N^3)).
tags: []
sources: []
status: open
created: 2026-07-30T13:17:36Z
updated: 2026-07-30T13:22:11Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/complexity_deficiency_band_kill

[[spine_potential/L528_g2_prime_top_density_kill/routes/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/complexity_deficiency_band_kill/evidence/_index|evidence/]]: Exit-determining leg for the band kill's measurements: exact
regime-entry crossing certificates, two-sided band membership at
every block past entry (24,000 blocks), factor-complexity saturation
at three horizons with pinned values p(8..32) = 9/26/56/91, the
escape-demand comparison (700x margin below 2^16), and the
complement split (de Bruijn member 4096 aligned six-cell factors and
p(36) = 991 vs periodic p = 11); main.py exits 0 = green, every
check mutation-audited.

***

**Status: open route (tier 0 throughout; a composition whose one owed
proof leg is named). It kills witnesses, not the corner: the ledger-level
fence stands — the corner's `(d,g)` projection remains satisfiable — and
what dies is the designed-schedule habit.**

## The mechanism

Compose the escape-time complexity floor (Theorem A,
[[spine_potential/L528_g2_prime_top_density_kill/leads/escape_time_complexity_floor/_index|escape_time_complexity_floor]],
tier 0, standing on
[[wall/wallb/d1/L260_schedule_rigidity/_index|L260]](T1) (proved, tier 2
read live) and L29(i) (proved, tier 1 read live): `p_w(N) >= tau(N)` on
distinct-value orbits, where `tau(N)` is the escape clock and `p_w` the
word's factor complexity) with the post-FLOOR value pin. On any
divergent orbit realizing a word whose anchor profile obeys
`rho_j <= c log2(j+2) + K` for all large `j`:

1. **Value pin** (FLOOR through
   [[spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/_index|floor_forced_word_law]],
   plus lane): `x_{r_j} + 1 <= 2^{beta_inf} 2^{rho_j} <= C_orbit (j+2)^c`;
   depth is prepaid (`d_j <= rho_j + beta`), so the within-block peak is
   `<= 2^{L3 (rho_j + beta)}` in general, `<= 2^{rho_j + beta + O(1)}`
   at bounded depth (the band family's case).
2. Hence **the escape clock is exponential in word length**:
   `tau(N) >= 2 * 2^{(N - K')/(L3 c)}` in general,
   `>= 2 * 2^{(N - K')/c}` on bounded-depth schedules.
3. Theorem A: the word's factor complexity must be exponential, rate
   `>= 1/(L3 c)`, `>= 1/c` at bounded depth. The collision step
   (`2^N | x_i - x_j`, `0 < |x_i - x_j| < 2^N`) consumes the fixed
   integer at precision `2^N`, unbounded — the
   [[spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_residual/_index|post_floor_residual]]
   proof obligation met structurally, and exactly the value-side species
   the residual's instrument-shape theorem leaves open.
4. But greedy band words are quasi-Sturmian — a one-counter greedy rule,
   piecewise-translation dynamics with drifting increment — and their
   measured complexity is essentially linear: `p(8), p(16), p(24),
   p(32) = 9, 26, 56, 91`, saturated across horizons, against an escape
   demand of `2^{16} = 65536` at `N = 32` (`evidence/main.py`, exact).
5. Contradiction for every `c`: **no divergent positive T-orbit
   realizes any member of the greedy band family** — nor any corner
   word of subexponential factor complexity with an eventually
   log-bounded `rho` profile. The corner's enemy space is fenced to
   entropy-rich words. Bounded-depth-core margin: any
   `c >= 1/log2 lambda_A` is killed at bounded depth (`1.1375` at
   `A = 2`).

**The one owed proof leg** (the posed sub-problem): the subexponential
complexity ceiling for greedy band words as a proof — itineraries of a
piecewise translation with one discontinuity and `O(N)`-quantized slope
drift; measured saturated-linear here; target `p(N) = O(N^3)`. Every
other leg stands on the cited rows. The weakest sufficient hypothesis is
`p_w(N) 2^{-N/c} -> 0` plus the log-bounded profile; no margin beyond
that is consumed.

## The complement: where this fences, the counting fence begins

The
[[spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/_index|counting fence]]'s
witnesses are positive-entropy BY CONSTRUCTION — exactly the complement
this kill fences. The two pages split the corner's word space cleanly:
subexponential-complexity words die as orbit words here (value-side,
FLOOR consumed); entropy-rich words are precisely where no counting or
density reading of H2 can close the residual there. No collision: the
fence family's de Bruijn member realizes all `4^6` aligned six-cell
factors with parity complexity `991` at `n = 36`, while its single
periodic member stabilizes at `p = 11` — bounded complexity, and not a
positive-integer orbit (`evidence/main.py`, exact at finite scale).

**Kin/audit dependency on the owed leg.**
[[spine_potential/L528_g2_prime_top_density_kill/routes/band_escape_entropy_pinch/_index|band_escape_entropy_pinch]]
carries a tier-0 candidate proof of exactly the shape this route's
missing ceiling needs: its greedy member has `p(N) = O_c(N^{kappa+2})`
— polynomial, hence subexponential, factor complexity — at every
target (rotation normal form, Matveev finite type, labelled
boundary-order lemma). It INFORMS this route but is not load-bearing
until its pooled fresh-context audit survives; this page therefore
retains its sharper, self-contained `O(N^3)` target as the owed leg.
The route is waiting on a named verification event, not walled.

**The saturating-sawtooth composition is now unblocked**: the cadence
description alone supports no composition (probe outcome: two payloads
with identical one-per-35 metadata measured `p(14) = 16` and
`15,842`), but the actual (RES) sawtooth schedule is recovered and
deterministically re-materializable — `evidence/e2_res_schedule/`
carries the repaired materialization (`materialize.py`, horizon
200,000, schedule SHA-256 prefix `72335028`, exactly 23 completed
cycles passing W1–W6, all 199,966 length-35 windows checked, repaired
low-altitude counts `82 ≤ 1620` at θ = 4 and `196 ≤ 6480` at θ = 16)
plus an independent audit (`audit.py`: regenerates the word with exact
Fraction peak comparisons, byte-compares all 200,000 symbols, and runs
the legacy W4 miscount `(1,96)` as a negative control; both exit 0).
The repair is W4-only: the source's loop multiplied the odd-step
numerator by 3 before testing altitude, counting a strict subset of
the L581 set at pre-step A(j). Scope stands: word-level countermodel
only — no fixed realizer, (RES) not settled. The composition question
(is the recovered schedule's complexity subexponential?) is now a
runnable probe against this evidence.

## Battery

- **Band family (the kill's target)**: fires — and it reads value data
  (the collision step), so the word-ledger fence is satisfied, not
  violated; the word dies only as an orbit.
- **Convergent realizers / L582** (proved, tier 1 read live):
  consistent — every finite band prefix is convergent-realized; the
  kill is asymptotic, needing one fixed divergent integer realizing
  every prefix.
- **The creature** (exact T-periodic 2-adic point): no fire — periodic
  word, bounded complexity, but not a positive-integer orbit; the
  distinct-values hypothesis fails; no claim made.
- **Twin one-liner**: the depth-prepayment and Theorem A steps are
  sign-symmetric, but the VALUE PIN is plus-lane — on `3x - 1` the bank
  factors are `1 - u_j` and no twin FLOOR is filed; the argument
  breaks, as it must, exactly at the bank pin. Positivity consumed
  through L379's plus-lane bracket (tier 1 read live) and FLOOR.
- **Ghost (L34, tier 1 read live)**: consumed input the ghost lacks —
  genuine integer values (words-to-residues bijection and value
  distinctness); the ghost ray has no residue structure.

## Evidence

`evidence/main.py` (exit 0 = green, under ten seconds) checks exactly:
the `c = 2` band's regime-entry crossing certificates
(`9^73 < 8^73 75^2`, `9^74 > 8^74 76^2`, exact big-integer); exact
two-sided band membership at every block past the entry (24,000
blocks); factor-complexity saturation at three horizons with the pinned
values `p(8), p(16), p(24), p(32) = 9, 26, 56, 91` on the 65,078-letter
parity word; the escape-demand comparison (`p(32)` more than 700x below
`2^{16}`); and the complement split (the de Bruijn cell member's 4096
aligned six-cell factors and `p(36) = 991` against the periodic
member's `p = 11`). Every check is exit-determining and
mutation-audited. The leg measures complexity; it does not prove the
subexponential ceiling — that is the owed leg, named above.

## Lens

Value-side kill: Theorem A's collision step consumes the fixed integer
at `2^N` precision, unbounded — position data, not transfer data.
Sign-site: the plus-lane bank bracket inside the value pin (the twin
breaks there — no twin FLOOR). Completion pair and ghost scoping as the
battery states.

## What would sharpen this

(1) The owed subexponential ceiling as a proof (`O(N^3)` target) — with
it, the band-family kill is a composition of cited rows plus one
elementary lemma, and every constructible low-complexity witness dies
as an orbit word. (2) The composition probe on the recovered schedule
(`evidence/e2_res_schedule/`): measure the materialized word's factor
complexity at the kill's horizons — subexponential decides the
composition this page's cadence probe could not. (3) Any complexity lower bound forced by NT
alone on corner words — it would convert the fence from "band family
dead" to "slow-NT enemies need exponential entropy" as a theorem.

## The recovered-schedule composition: dead as probed (rho obstruction)

The composition probe (item 2 above) is settled NEGATIVELY on the
recovered schedule: the materialized word (source recovered byte-exact,
all pins passing, independent audit green — `evidence/e2_res_schedule/`)
has LOW factor complexity through q = 8192, BUT its generator forces
rho/log(E+2) UNBOUNDED along peaks — it cannot satisfy this route's
log-bounded-rho premise. The composition on THIS schedule is dead; the
word-level (RES) countermodel and the route on its intended family
remain live. Reopen condition: a schedule variant with certified
log-bounded rho — construct the variant first, never re-probe this
schedule.
