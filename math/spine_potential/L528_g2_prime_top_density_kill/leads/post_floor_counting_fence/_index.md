---
name: spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence
desc: |
  Lead (fence, negative): an explicit periodic parity word satisfies
  the WHOLE post-FLOOR word conjunction — tame ratio diverging, NT,
  bounded dyadic occupancy, the forced package — while carrying
  depth-1 pd times at positive density ~0.35. No counting/density
  reading of H2 with FLOOR-side laws proves the residual; the
  positive-density upgrade is dead in advance. The fence is a
  positive-entropy family; the barrier behind it is the Terras
  bijection — the post-FLOOR laws are word properties, PF-H2-minus
  a property of the bijection.
tags: []
sources: []
status: open
created: 2026-07-30T11:30:00Z
updated: 2026-07-30T11:48:33Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence

[[spine_potential/L528_g2_prime_top_density_kill/leads/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/evidence/_index|evidence/]]: The witness family at three horizons (60/120/240 periods of the
(1,1)+m*(2,1) schedule) with the m = 2 negative control: tame-ratio
growth per period, shallow-pd density > 0.3, per-width tame-set
closure strictly inside the largest horizon (widths 0-8), and the
flat dyadic-visit maximum across a quadrupling horizon. Exact
integers throughout; standard library only.

***

**Lead, tier 0 (author-recorded page); a negative result** — it closes a
route against the
[[spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_residual/_index|post_floor_residual]]
obligation and asserts nothing about orbits.

## The fence

**Statement.** There is an explicit periodic parity word which
simultaneously satisfies: (1) geometric divergence of the tame ratio
A(N) = 3^{O(N)}/2^N; (2) NT — for every fixed width W the tame set is
finite; (3) the FLOOR occupancy consequence sum_j V_j/2^j < infinity
(indeed V_j uniformly bounded); (4) the NT-forced average-run-length
bound >= 1/(log2(3) - 1); and (5) cofinally many depth-1 pd times at
positive density (~0.35).

**Consequence.** No conjunction of the FLOOR-side density/average laws
with H2 read as a COUNTING hypothesis can prove PF-H2-minus: the entire
conjunction is realised by a word. In particular the
"upgrade H2 to positive density" repair is dead in advance — the
witness already has positive density. Any proof of the residual must
consume the individual cells' exact arithmetic (one fixed integer at
unbounded precision), which is the value side.

## The witness

By [[wall/wallb/d1/L265_run_ledger/_index|L265]] Lemma RL1 the word IS
the arrival-depth profile: a maximal 1-run of length r is entered at
depth exactly r. So a schedule of (run, gap) pairs determines the depth
profile, hence pd-ness, hence H2. Take the period (1,1) followed by m
copies of (2,1) — one depth-1 anchor per period, m depth-2 anchors as
ballast. Per period O gains 1 + 2m and N gains 2 + 3m, so A grows iff
3^{1+2m} > 2^{2+3m}, i.e. iff m >= 3; at m = 3 the per-period factor is
exactly 3^7/2^11 = 2187/2048. The schedule is periodic, so
log2 A(N) = cN + O(1) with c > 0 and each dyadic block is visited O(1)
times — clause (3) by one line, not only measurement. The depth-1
anchors are pd: later anchors have depth 2 at T-distances t >= 2, and
6 - 2t <= 3 there.

## The fence also covers the forced package

The witnesses satisfy the root-filed forced package
([[spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/_index|floor_forced_word_law]])
as well, provably: gamma_j is identically 1 and rho_j grows linearly
(per-period rate 7 log2(3) - 11 at m = 3), so all four ledger series
have geometrically decaying terms along any realized prefix.
Consequence for the residual's statement: conjoining (PACKAGE) buys
nothing against word enemies — this settles the residual's filing shape
(the (PACKAGE) filing rule on the residual page).

## Positive entropy, and the barrier behind the fence

The depth-1 anchor slots are freely placeable subject only to a density
cap keeping A growing, so there are 2^{Omega(N)} fence words of length
N; six independent deterministic pseudo-random schedules all satisfy
the whole post-FLOOR conjunction. The fence is not one lucky word, so
"measure-zero artefact of a periodic construction" does not retire it.
Behind it sits the Terras parity-vector bijection (residues mod 2^N to
length-N words — the front's cylinder congruence,
[[wall/wallb/d1/L260_schedule_rigidity/_index|L260]](T1) terrain):
each integer n <= B realises exactly ONE length-N word, so word-level
enemies are exponentially abundant while small realizers are linearly
scarce — and "n's word satisfies the post-FLOOR laws for every N" IS
the negation of PF-H2-minus, so no counting over word space, however
lopsided, decides the residual. This fence (counting), the height
coordinate's no-free-lunch step, and the L582 finite-transcript fence
are one barrier seen from three sides: **the post-FLOOR laws are
properties of the word; PF-H2-minus is a property of the bijection.**
The surviving instrument families: uniform bounds on cylinder least
representatives / coset minima over ADAPTIVELY CHOSEN word data, and
exact +1-carry sign-sensitive per-cell quantities under the weight duty
(the currency-duties record on
[[g2_divergence/div/L581_supercritical_count_escape/doors/h2_cap_div/_index|h2_cap_div]]).

## Height calibration (roadmap companion, not part of the fence)

On these witnesses the least positive representative of the nested
parity cylinders escapes at essentially the maximal rate
(log2 l_N = (1 - o(1)) N; tail slopes 0.9995 and 0.9992 bits/step at
m = 3 and m = 5, N <= 400). The value-side arm holds on natural
word-level enemies with enormous margin; what the center gate must
prove is UNIFORMITY over an adaptively chosen word from the NT-and-H2
class, not a sharper bound at fixed data — the shape any
least-representative / S-unit import must have (the cross-horn entry-9
survey scope, sharpened). No-free-lunch, so no seat re-walks it: the
height-minimising extension of a word prefix follows the actual orbit
of the current least representative, so a bounded-height word is
eventually a fixed integer's orbit word — and that restatement is
PF-H2-minus itself.

## Prior art, stated

The map's entry 3 already records "the anchor budget alone admits
full-slope divergent-grade schedules (no counting kill)", and
h2_cap_div records a saturating sawtooth as a word-level fence. This
page is NOT the first no-counting-kill claim on this front. What is
new: the fence re-established against the POST-FLOOR hypothesis set
(NT and the occupancy consequence, which the sawtooth was never asked
to satisfy), with an explicit minimal witness, a negative control, and
the positive-density upgrade killed.
