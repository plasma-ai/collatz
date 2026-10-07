---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill
desc: |
  Band-family kill by complexity deficiency: FLOOR's value pin makes
  the escape clock exponential in length on log-bounded-rho words,
  Theorem A forces complexity >= the escape clock -- so every
  subexponential-complexity corner word (the greedy band family)
  dies as an orbit word, fencing corner enemies to entropy-rich
  words. The cubic ceiling O_c(N^3) is candidate-proved, completing
  the chain (tier 0); via L647 the killed class converts to anchor
  currency (Phi and Z divergence at bounded depth).
tags: []
sources: []
status: open
created: 2026-07-30T13:17:36Z
updated: 2026-10-07T21:16:34Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/_index|evidence/]]: Exit-determining leg for the band kill's measurements: exact
regime-entry crossing certificates, two-sided band membership at
every block past entry (24,000 blocks), factor-complexity saturation
at three horizons with pinned values p(8..32) = 9/26/56/91, the
escape-demand comparison (700x margin below 2^16), and the
complement split (de Bruijn member 4096 aligned six-cell factors and
p(36) = 991 vs periodic p = 11); main.py exits 0 = green, every
check mutation-audited.

***

**Status: open route (tier 0 throughout; the stated kill LANDED at
candidate-proof rung — the kill sentence at mechanism item 5 — with the
ceiling leg a candidate theorem,
`evidence/e3_band_ceiling/`, and the route's green leg
`evidence/main.py`). It kills witnesses, not the corner: the
ledger-level fence stands — the corner's `(d,g)` projection remains
satisfiable — and what dies is the designed-schedule habit (widened
by e5: every polylog band and power bands below `theta ≈ 0.3028`,
`evidence/e5_general_band/`).
The imported legs (value pin, Theorem A on L260(T1)/L29(i)) keep their
live standing — the ceiling does not re-prove them; the kill is of the
designed band families as ORBIT words, not the corner and not L528.
The route stays `open` toward the corner via the widened fence and
future tier promotion.**

On 2026-10-07 the bounded-depth-core margin in mechanism item 5 was
corrected from `c >= 1/log2 lambda_A` to `c < 1/log2 lambda_A`: a
larger `c` lowers the escape demand, so the counting kill holds below
the threshold, not above it.

## The mechanism

Compose the escape-time complexity floor (Theorem A,
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/escape_time_complexity_floor/_index|escape_time_complexity_floor]],
tier 0, standing on
[[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]](T1) (proved, tier 0
read live) and L29(i) (proved, tier 1 read live): `p_w(N) >= tau(N)` on
distinct-value orbits, where `tau(N)` is the escape clock and `p_w` the
word's factor complexity) with the post-FLOOR value pin. On any
divergent orbit realizing a word whose anchor profile obeys
`rho_j <= c log2(j+2) + K` for all large `j`:

1. **Value pin** (FLOOR through
   [[research/spine_potential/g2_prime_top_density_kill_l528/leads/floor_forced_word_law/_index|floor_forced_word_law]],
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
   [[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/_index|post_floor_residual]]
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
   entropy-rich words. Bounded-depth-core margin: since words with all
   `1`-runs `<= A` number `O(lambda_A^N)` at length `N`, any
   `c < 1/log2 lambda_A` is killed at bounded depth by that count alone
   (`1.1375` at `A = 2`, `lambda_2` the tribonacci constant).

**The cubic ceiling is a candidate theorem** (the route's owed leg,
closed; proof at `evidence/e3_band_ceiling/band_complexity_proof.md`).
Fix `c > 0`, put `lambda = log2(3/2)`, `beta = 1 - lambda`, and let
`s_j` count the depth-two choices before `j`. The gap-one greedy rule
is exactly `s_j < f(j)` for `f(x) = (beta x + c log2(x+2))/lambda`.
Past the all-depth-two crossing, `0 < f(j+1) - f(j) < 1`, hence
`s_j = ceil f(j-1)` and `d_j - 1 = ceil f(j) - ceil f(j-1)`. For an
`N`-factor, the `N+1` phase thresholds are `A_t(x) = f(x+t) - f(x)`;
their circular order changes only when `A_t(x) - A_s(x)` is integral
(the `s = 0` case carries the integer-part changes, since `A_0 ≡ 0`);
each difference is strictly decreasing, and summing its full range
over all pairs gives `O_c(N^2)` crossings. Each order cell admits at
most `N+1` phase words, so the depth word has `p(N) = O_c(N^3)`; the
bounded-length morphism `d -> 1^d 0` preserves the cubic order for the
parity word. Thus every logarithmic greedy band has subexponential
complexity — meeting the weakest sufficient hypothesis
`p_w(N) 2^{-N/c} -> 0` with room. This closes the route's only named
owed leg: with the cited FLOOR value pin and escape-time complexity
floor, the stated band-family kill is a candidate proof — no divergent
positive plus-lane orbit realizes a logarithmic greedy-band word. It
kills the designed family as orbit words, not the whole corner and not
L528; the `+1` is spent in the plus-lane FLOOR bank/value pin, and the
cubic word theorem is sign-independent — it does not transport that
pin to the twin. The proof is elementary and imports no theorem; no
fresh literature search has been run for this route, so no
novelty is claimed for the ceiling's type.

**The kill in anchor-coordinate currency (tier 0, candidate
composition riding this route's chain and
[[theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/_index|L647]],
tier 0 read live, at their live standings).** On every corner word
in the killed class — eventually log-bounded `rho` with
subexponential factor complexity, widened by e5 to the polylog and
low-power greedy families (`evidence/e5_general_band/`) — the anchor
coordinate diverges: `Phi_j -> infinity`; and at globally bounded
depth `Z_j -> infinity` in the moved-corner pincer's DICT dictionary
(see
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/moved_corner_residue_pincer/_index|moved_corner_residue_pincer]]
item 5). Were `Phi_j` bounded, L647(a) would stabilize the
cylinder-minimum ladder to one positive realizer, NT plus the bank
would make its orbit divergent, and that orbit's word is exactly
what mechanism item 5 excludes. Three caveats ride the conversion:
(i) e5's `kappa = 2` contradiction is asymptotic-only (crossover
`N ≈ 3–5·10^3`), so no finite-scale reading of the currency
statement is licensed; (ii) the greedy families' depths sit in
`{1, 2}` EVENTUALLY — finitely many blocks before the all-depth-two
crossing may exceed two — which suffices for global
depth-boundedness; (iii) under a one-sided
`rho_j <= c log2(j+2) + K` bound, `c > 1` is necessary for the
corner ledger and NOT sufficient — the exact iff at `c > 1` belongs
only to the two-sided `rho_j = c log2(j+2) + O(1)` profile, since an
upper bound on `rho` only lower-bounds the ledger terms and can
never force convergence.

## The complement: where this fences, the counting fence begins

The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_counting_fence/_index|counting fence]]'s
witnesses are positive-entropy BY CONSTRUCTION — exactly the complement
this kill fences. The two pages split the corner's word space cleanly:
subexponential-complexity words die as orbit words here (value-side,
FLOOR consumed); entropy-rich words are precisely where no counting or
density reading of H2 can close the residual there. No collision: the
fence family's de Bruijn member realizes all `4^6` aligned six-cell
factors with parity complexity `991` at `n = 36`, while its single
periodic member stabilizes at `p = 11` — bounded complexity, and not a
positive-integer orbit (`evidence/main.py`, exact at finite scale).

**Kin note.**
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/band_escape_entropy_pinch/_index|band_escape_entropy_pinch]]
carries a tier-0 candidate proof of the same shape (its greedy member
has `p(N) = O_c(N^{kappa+2})` at every target — rotation normal form,
Matveev finite type, labeled boundary-order lemma). It INFORMS this
route and is not load-bearing here: the ceiling leg above is
self-contained and sharper (`O(N^3)`), so the route does not wait on
the kin's audit for any leg of its own.

**The saturating-sawtooth schedule is recovered**: the cadence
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
only — no fixed realizer, (RES) not settled.

**The schedule's L581 S-escape check is answered at candidate rung
(candidate proof, audit owed).** On the recovered (RES) sawtooth
schedule, at every first descent time `M_i` with `A(M_i) ≤ 8`, the
supercritical count satisfies `nu(M_i) ≥ i − 1`, hence
`S(M_i) > (i − 1)/3`, for the abstract infinite word (`A`, `nu`, `S`
as [[theory/g2_divergence/div/L581_supercritical_count_escape/_index|L581]]
defines them). All 23 finite crossings pass — final `nu = 108`
against the structural bound `22` — and the threshold recurrence is
certified through horizon 200,000 plus 2,527 direct-power pairs.
This is exactly the check `evidence/e2_res_schedule/materialize.py`
names as the funder's first check if the contiguity pose is
re-opened, and the one unverified leg named at the
[[research/g2_divergence/div/supercritical_count_escape_l581/doors/h2_cap_div/_index|h2_cap_div]]
door's contiguous-dwell reopening condition. Scope: word-level only —
it supplies no realizer and does not settle (RES). The five-step
crossing derivation is not carried in this tree; the owed adversarial
audit begins by re-deriving the crossing argument against the
`evidence/e2_res_schedule/` artifacts. **Never conflate:** the
trough-monotonicity sharpening — "`nu` is a strict record at every
completed trough" — is separately FALSIFIED: the completed-trough
`nu` sequence starts 4, 8, 2, and cycle 3 kills it.

**Composition probe verdict: DEAD, by a profile-mismatch theorem
rather than measured complexity**
(`evidence/e4_res_composition/composition_proof.md`). Independent
exact regeneration pins the 200,000-symbol schedule SHA; exact suffix
automata give, at all three horizons 50,000/100,000/200,000,
`p(8), p(16), p(24), p(32) = 26, 101, 190, 308`, and at horizon
200,000 the powers-of-two continuation
`p(64..8192) = 831, 1934, 4190, 8886, 18548, 37729, 77320, 131136` —
finite measurements only, proving no asymptotic ceiling. Independently
of them, the exact infinite generator fails this route's load-bearing
log-bounded profile: with `T_r` its cycle target, `T_{r+1} >= 5T_r/4`,
a cycle through target `T` costs `O((T+1)^2)` symbols, and the peak
has `rho_r > T_r - 1`, hence `rho_r/log2(E_r+2) -> infinity` — no
`c, K` give `rho_j <= c log2(j+2) + K`. The recovered sawtooth cannot
compose with this route regardless of its eventual factor complexity.
**Walling brick: the profile-mismatch theorem (candidate proof), not
prose judgment. Reopening condition:** a differently generated `(RES)`
schedule whose cycle targets grow only logarithmically in the symbol
count — the present generator's `5/4` target update and quadratic
per-cycle cost forbid exactly that. This does not weaken the
sawtooth's word-level `(RES)` countermodel role.

## Battery

- **Band family (the kill's target)**: fires — and it reads value data
  (the collision step), so the word-ledger fence is satisfied, not
  violated; the word dies only as an orbit.
- **Convergent realizers / L582** (proved, tier 0 read live):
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
subexponential ceiling — that proof is the candidate theorem at
`evidence/e3_band_ceiling/`.

## Lens

Value-side kill: Theorem A's collision step consumes the fixed integer
at `2^N` precision, unbounded — position data, not transfer data.
Sign-site: the plus-lane bank bracket inside the value pin (the twin
breaks there — no twin FLOOR). Completion pair and ghost scoping as the
battery states.

## What would sharpen this

(1) DELIVERED — the ceiling is a candidate theorem
(`evidence/e3_band_ceiling/`); what would sharpen it further is the tier
promotion of the chain (an isolated fresh-context verification of the
ceiling proof and the composed kill). (2) DELIVERED as a wall — the
recovered-schedule composition is dead by the profile-mismatch theorem
(`evidence/e4_res_composition/`); its reopening condition is stated at
the verdict above. (3) Any complexity lower bound forced by NT alone
on corner words — it would convert the fence from "band family dead"
to "slow-NT enemies need exponential entropy" as a theorem. (4) A
sharper order-cell count for the generalized ceiling
(`evidence/e5_general_band/`): each exponent `k < 3` in
`O(N^{k+theta})` raises the power-band threshold toward
`theta < (sqrt(k^2+4) - k)/2`. (5) NOT the escape-time collision
mechanism on the entropy-rich residual — walled, with the
obstruction exact (tier 0; the inversion lemma a conditional
result, the transfer a failed approach). The lemma: fix a prefix
`j`, put `m = n_min(j)`, `alpha = log2(3/2)`; if
`K + p_w(K) <= N_j` and the `m`-orbit values at positions
`0, ..., p_w(K)` are pairwise distinct, then the pigeonhole
collision (L260(T1), tier 0 read live) inverts to
`m + 1 >= (2^K + 2) 2^{-alpha p_w(K)}`, hence
`Phi_j > (2^K + 2) 2^{-alpha p_w(K)} - 1`. Two exact blocks: on a
positive-entropy word `p_w(K) >= 2^{hK}` makes
`K - alpha p_w(K) -> -infinity`, so the bound is weaker than
`m >= 1` — high factor complexity PREVENTS the collision instead of
forcing the anchor upward; and L29's value distinctness (tier 1
read live) belongs to one fixed divergent orbit, while the
`n_min(j)` are moving finite-prefix minimizers not known divergent,
which need not inherit it. This walls the COLLISION MECHANISM's
pointwise rate on entropy-rich words, not every arithmetic
instrument — the pigeonhole consumes LOW complexity as its resource
and the residual is defined by that resource's absence; it must
never be filed as "no pointwise rate exists" without the qualifier
"from this collision mechanism". Reopening condition: a memberwise
upper complexity bound below the collision edge, or new arithmetic
control of the DICT shifts `t_j` or of the prefix-minimizer values.
