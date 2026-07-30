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
  a property of the bijection. Local residues are word data (L265
  RL1), the depth-1 mantissa cocycle's accumulated correction is
  subsumed by the FLOOR ledger, and the witness set is restricted
  by the repetition law (survivors keep full entropy rate at a
  ~0.55% fraction; an explicit infinite survivor exists).
tags: []
sources: []
status: open
created: 2026-07-30T11:30:00Z
updated: 2026-07-30T15:29:00Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence

[[spine_potential/L528_g2_prime_top_density_kill/leads/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/evidence/_index|evidence/]]: The witness family at three horizons (60/120/240 periods of the
(1,1)+m*(2,1) schedule) with the m = 2 negative control: tame-ratio
growth per period, shallow-pd density > 0.3, per-width tame-set
closure strictly inside the largest horizon (widths 0-8), and the
flat dyadic-visit maximum across a quadrupling horizon; plus the
cocycle-collapse leg (the depth-1 mantissa cocycle, its twin sign
reversal on genuine twin orbits, the exact telescoping identity,
the 1/(2P) floor, two negative controls). Exact integers
throughout; standard library only.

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

**Scope extension: local residues are word data.** At every index,
d_j = v_2(x_j + 1) = d iff the parity block from j is 1^d 0 iff
x_j ≡ 2^d − 1 (mod 2^{d+1}). The first equivalence is
[[wall/wallb/d1/L265_run_ledger/_index|L265]] Lemma RL1 (tier 0: a
maximal 1-run of length r is entered at depth exactly r — the word's
1-run profile IS the arrival-depth profile); the second is the
definition of v_2(x+1). Cite L265; do not re-prove. Consequence: the
fence's reach is not limited to counting and density readings of H2 —
it extends verbatim to the conjunction "bounded-depth pd word + every
local x+1 residue at every displayed cell + compatible exact
finite-cylinder realizers", because the residues are functions of the
word (the realizer arithmetic is
[[g2_divergence/div/L582_finite_word_convergent_completion/_index|L582]](iii)–(iv),
tier 1, already one of the barrier's three sides below). Executable
bar: any candidate bridge to the residual using only words and the
residues x ≡ 2^d − 1 (mod 2^{d+1}) is rejected by this page without
further argument.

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
[[g2_divergence/div/L581_supercritical_count_escape/doors/h2_cap_div/_index|h2_cap_div]])
— MINUS the depth-1 mantissa cocycle's accumulated correction product,
removed from the survivors by the subsumption below.

## The cocycle instrument is not a new instrument

The most natural member of the sign-sensitive per-cell family is
killed by an exact identity. At a depth-1 cell write x_k + 1 = 2 m_k
(m_k odd); enumerate consecutive depth-1 cells k_i < k_{i+1} with g_i
zeros then a run of length s_i between them. Then, exactly:

- **(a)** 2^{g_i+s_i} m_{i+1} = 3^{s_i} m_i + 3^{s_i−1}(2^{g_i} − 1);
  the twin lane (depth v_2(x−1), x_k − 1 = 2m_k) carries the OPPOSITE
  sign: 2^{g+s} m' = 3^s m − 3^{s−1}(2^g − 1).
- **(b)** With A_i = 3^{s_i}/2^{g_i+s_i} and
  b_i = 3^{s_i−1}(2^{g_i}−1)/2^{g_i+s_i} > 0 this is
  m_{i+1} = A_i m_i + b_i, so
  prod_{i<q} A_i = (m_q/m_0) · prod_{i<q}(1 − b_i/m_{i+1}).
- **(c)** L325's ledger (x_{k_i} = 2m_i − 1) gives
  A_{0,q} = (2m_q − 1)/((2m_0 − 1) P_{0,q}), so
  prod_{i<q}(1 − b_i/m_{i+1}) = m_0(2m_q − 1)/(m_q(2m_0 − 1) P_{0,q}) —
  the accumulated per-cell plus-carry correction is EXACTLY determined
  by {m_0, m_q, P_{0,q}}.
- **(d)** On a divergent positive orbit P_{0,q} ≤ P_∞ < ∞ by
  [[spine_potential/L683_garcia_tal_floor/_index|L683]] (tier 1)
  through
  [[g2_divergence/div/L325_divclose_equivalence_package/_index|L325]](c)
  (tier 1: sum 1/x_j < ∞ iff P_∞ < ∞, exact two-sided constants), so
  with (2m_q−1)/m_q ≥ 1 and m_0/(2m_0−1) > 1/2:
  prod(1 − b_i/m_{i+1}) ≥ 1/(2P_∞) for every q.

**Consequence, scoped.** Any bridge whose only Archimedean input is
the accumulated correction product cannot force tame times: by (d) the
product cannot go to zero on the PF-H2⁻ hypothesis set, while m_q/m_0
is unbounded there. This does NOT kill every sign-sensitive per-cell
quantity — it kills the multiplicative accumulation of THIS one, the
family's most natural member. Fences: the L34 ghost has no v_2(x+1)
register and fails the exact odd-step relation at its first transition
(2·6 = 12 ≠ 13); the twin transport is stated with the sign reversal
proved, and L683 has no twin counterpart, so the subsumption does not
transport to a twin kill. `evidence/cocycle_collapse.py` checks (a),
the twin sign, (c), and the floor with exact Fractions, with a
sign-flip mutation tooth.

## The witness set under the repetition law

The advertised witness set is not the surviving witness set.
[[spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity/_index|repetition_length_rigidity]]
proves 2^{L(j−1)} | x_{k+L} − x_k on a j-fold repetition of an
L-block, hence L(j−1) ≤ log2 max(x_k, x_{k+L}) on a divergent orbit.
Applied to this page's own positive-entropy witness sets, that law:

- **kills every witness code with unbounded repetitions.** For a
  macro-block of length 25 with per-block clock supply 3^16/2^25, the
  exact integer condition 2^S · 3^{16j} ≥ 2^{25j} · 2^{25(j−1)}
  (certificate 2^50 > 3^16) gives the abandonment index by seed size:
  S = 64 → j = 4; S = 256 → j = 12; S = 1024 → j = 43;
  S = 10^6 → j = 40585. Repetitive witnesses are provably
  orbit-unrealizable (both horns: divergent by the crossover;
  bounded by cycle subcriticality against supercritical rotations,
  3^16 > 2^25).
- **is saturated on the witnesses' own least cylinder
  representatives** — at 40 repetitions the actual valuation
  v_2(x_25 − x_0) = 976 against a demand of 975, a one-bit margin at
  999-bit values, independently reproducing the saturation that page
  records for its own enemy (≤ 3 bits at 1,562-bit values).
- **imposes a code-dependent height floor a minimum-over-codes
  measurement hides**: repetitive codes are forced to ≥ 25(q−1) bits
  (0.999 bits/step, matching this page's 0.9995 calibration); the
  minimum over codes runs at ~0.96 — a minimum-over-codes height
  number must never be read as the family's height law.
- **leaves survivors at essentially full entropy rate, a ~0.55%
  sub-family** — and the surviving set is INFINITE by explicit
  construction: the word c on
  [[spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity/_index|repetition_length_rigidity]]
  is an explicit infinite early-square survivor whose entire
  repetition inventory the law affords at any seed ≥ 906 bits. The
  early-square SIEVE is the reach of the early-square kill lemma, not
  of the law: the survivor tree also contains law-dead branches
  (every P-padded tail), so sieve-survivorship must never be read as
  law-affordability.

**The fixed-length {P,Q} sub-family, placed.** The 4.9 witness family
(P = B_3B_4, Q = B_4B_3, B_m = 10(110)^m: fixed length 25q, fixed
one-count 16q, depth-1 pd cells at density 9/25, exact local
residues, clock multiplier 3^16/2^25 per macroletter) is a SUB-FAMILY
of the recorded
[[spine_potential/L528_g2_prime_top_density_kill/leads/aggregate_clearance_is_ledger_visible/_index|aggregate_clearance_is_ledger_visible]]
family (every member is a {1,2} d-word with g ≡ 1 at 1-density
2/9 < 0.29048) — it is a cleaner witness, not a new family, and no
separate id or page is warranted. Its (F) word-visible clauses are
closed family-wide: the occupancy clause by measurement matching the
clock-rate prediction (V_j ≤ 47 uniform at N = 600 across
structurally different codes), and the forced package's ledger
clauses by the member-independent certificate γ ≡ g ≡ 1 identically
with ρ gaining exactly 16(L3−1) − 9 ≥ 19/53 per macroletter
(certificate 2^84 < 3^53), so Σ2^{−ρ_j} converges geometrically —
the same standard the (1,1)+m(2,1) witness meets above.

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
