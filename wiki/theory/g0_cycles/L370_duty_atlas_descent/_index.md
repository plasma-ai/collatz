---
name: theory/g0_cycles/L370_duty_atlas_descent
desc: |
  L370 (duty-atlas descent decoupling): the fused duty atlas
  carries the pinned five-engine record m = 92..105 (26,244 cells,
  515 live windows, zero recorded mismatches) and is extended to
  m = 112 (160 width-survivors integer-empty); descent-sector
  emptiness at rungs 1..183 rides only D1 + D2 + Lemma M +
  [H]/L119; THEOREM A: no genuine m-cycle has a periodic word, at
  any rung (unconditional, sign-blind); the 184 sector IS the
  corner window W92* = (T, X*], ~2^71.35 odds. Proved; map:
  shortcut T.
tags: []
sources: []
id: L370
statement: |
  Map convention: the shortcut map T(x) = x/2 (x even), (3x+1)/2
  (x odd); on odd x the odd map x -> (3x+1)/2^{v_2(3x+1)} whose
  letters are the 2-adic exponents; word w = (a_1..a_K), sum A, cell
  (K, A), weight S(w) = sum 3^{K-1-i} 2^{c_i}, Delta = 2^A - 3^K;
  the rung m of a cycle counts local minima over the primitive
  period; the word-rung m(w) counts the cyclic maximal blocks of
  letters >= 2 whose start is preceded by a letter 1, so no-ones
  words (all letters >= 2) have m(w) = 0; the descent sector at
  rung m, cell (K, A) is the set of cycle-equation solutions with
  periodic word w = u^L, L >= 2, and word-rung m(w) = m. THEOREM
  (four parts): (1) THEOREM A -- unconditionally and sign-blind, no
  genuine m-cycle presents a periodic word at any rung and any
  cell, so the descent sector's only possible inhabitants are
  shadows (L-fold re-traversals of a genuine (m/L)-cycle at the
  sub-cell); (2) for 1 <= m <= 183 the descent sector is empty at
  every cell, consuming ONLY the rotation identity D1, the
  degeneracy lemma D2, Lemma M (m(u^L) = L m(u)), and the m <= 91
  no-NONTRIVIAL-cycle theorem [H] via L119 -- the rung-0 sector of
  no-ones words is genuinely inhabited at every cell (L, 2L),
  L >= 2, by the trivial-cycle shadows [2]^L closing at x = 1, and
  is fenced out of (2) and (3) by m(w) >= 1; (3) the first
  possibly-nonempty descent rung with m >= 1 is exactly
  184 = 2 * 92, via (L, s) = (2, 92) only, and its sector is the
  doubled corner cell's shadow of the m = 92 corner window W92* --
  the interval (T, X*] with certified integer floor
  11235001691093021257301 and closing price
  X* = 17233559145553948757361 (L230), holding
  2,999,278,727,230,463,750,030 odd integers (~2^71.345); the
  boundary integer X* is included because the certified chain
  refutes only minima with x_min - 1 >= X* and the L230 transition
  floor X* - 1 STALLS, so no certified instrument kills
  x_min = X* exactly (under an additional boundary-integer kill
  the count would be 2,999,278,727,230,463,750,029) -- in
  bijection with the surviving m = 92 corner population; the
  boundary is irreducible on the pinned atlas record: no rung-184
  instrument (box, width test, hover bound) constrains it, and
  pushing past 184 is equivalent to killing the m = 92 corner
  window; (4) the fused duty atlas (m-graded window census)
  carries the pinned certification record over m = 92..105
  (26,244 box cells, 515 live windows: 266 coprime + 140
  unconditional + 109 mod-[H]; the record reports zero
  verdict/window/m2* mismatches across five independently written
  engines in three kernel families; the census is pinned, not
  re-executed, in the rebuilt evidence) and extended to m = 112
  under certified interval arithmetic (751,847 cells; 12,294 live
  + 261 razor recorded rows at two independent precision grids;
  160 width-survivors from m = 107 certified integer-EMPTY).
  Word-census and m-cycle layers are DISTINCT throughout: part (1)
  is cycle-layer and cap-free; the word-census sector annotation
  below 184 rides [H]/L119. [map: shortcut T]
status: proved
tier: 0
depends_on: [L2, L119, L183, L228, L229, L230, L371]
created: 2026-07-23T18:40:00Z
updated: 2026-10-07T21:09:03Z
---

# theory/g0_cycles/L370_duty_atlas_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L370_duty_atlas_descent/_proof|_proof]]: Proof of L370: the rotation identity and its orbit corollary, the
degeneracy of periodic words, Lemma M, Theorem A (genuine cycle
words are aperiodic), the descent-sector emptiness below m = 184
on the thin ledger, the exact 184 boundary and its identification
with the m = 92 corner window, the irreducibility of the boundary,
and the pinned atlas record with its m = 112 extension.

[[theory/g0_cycles/L370_duty_atlas_descent/evidence/_index|evidence/]]: Machine evidence for L370: exact word-calculus batteries (D1,
shadow transport, D2, Lemma M), the twin 17-cycle rebuilt from the
rotation identity, the exhaustive (14,22) twin enumeration
(203,490 words, 7 solutions, all doubled 17-cycle words), the
descent-rung boundary arithmetic, the certified CF layer and
corner floor from directed-rounding integer series, the W92* odd
census under both endpoint conventions, and the atlas accounting
identities. Under a second; --full ~1 s.

***

**Significance.** The duty atlas is the m-graded census that prices
the Archimedean side of the cycle problem cell by cell: at each rung
m and box cell (K, A) it tests the habitable window (Lemma-F floor
against width ceiling) and records the survivors. This claim pins
both halves of the atlas story. On the machine side, the full census
carries a pinned end-to-end certification record and is extended
seven rungs past its pinned range, with the extension exposing genuinely new terrain: from
m = 107 the real-window survivor counts strictly overcount the
integer-live windows (160 windows are certified to contain no odd
integer at all). On the theory side, the descent branch of the
window dichotomy — solutions whose word is a nontrivial power
u^L — is decoupled from almost everything: Theorem A shows genuine
cycles never live there, at any rung, unconditionally; emptiness of
the whole sector below m = 184 needs only two elementary word
identities, Lemma M, and Hercher's printed m <= 91 exclusion [H]
(carried through L119's ladder); and the first breach at 184 is not
a new object but the m = 92 corner window (L229, L230) seen through
a doubling lens. Descent is therefore never a separate purchase:
sweeping the corner window would close the 184 sector and every
higher corner shadow simultaneously.

**Layer discipline.** Two statements ride this page and they live at
different layers. At the m-cycle layer, Theorem A is cap-free and
[H]-free: no genuine cycle of any rung presents a periodic word. At
the word-census layer — what the atlas sector annotation counts —
emptiness below 184 consumes [H]/L119, because a periodic-word
solution is a shadow of a genuine sub-rung cycle and killing it
means killing its base. Conflating the layers either overstates the
unconditional content or understates the census; every consumer
should cite the layer it needs.

**How to verify.** Run `evidence/main.py` (under a second; `--full`
widens the identity batteries, ~1 s). It re-proves the exact word
calculus (D1, the shadow transport, D2, Lemma M) on deterministic
batteries, reconstructs the 3n-1 twin 17-cycle from the rotation
identity, enumerates the twin cell (14, 22) exhaustively (203,490
words, exactly 7 realized solutions, every one the doubled 17-cycle
— the descent sector realized as pure shadow), checks the boundary
arithmetic (m/L <= 91 below 184; R = {m : m/lpf(m) >= 92}; first odd
member 279), certifies the continued-fraction layer and the corner
floor from scratch by directed-rounding integer series, and pins the
W92* odd census under both endpoint conventions. The atlas census
itself is not re-run (five certified engines, hours of compute; the
recorded outputs and their accounting identities are checked
instead). [[theory/g0_cycles/L370_duty_atlas_descent/_proof|_proof]] gives
the complete chain.

**Dependency roles.**
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2 supplies the
cycle equation in which periodic words become shadows]], while
[[theory/g0_cycles/L119_hercher_ladder_stall/_index|L119 carries the ladder
behind Hercher's printed m <= 91 base-cycle exclusion and its stall at
m = 92]]; that exclusion is used below rung 184.
[[theory/g0_cycles/L183_hercher_thm21_repair/_index|L183 carries the repaired
width-test chain]],
[[theory/g0_cycles/L228_w92_width_kill/_index|L228 reduces the m = 92 census
to its unique corner cell]],
[[theory/g0_cycles/L229_w92_window/_index|L229 identifies the surviving
corner interval]],
[[theory/g0_cycles/L230_w92_closing_price/_index|L230 pins its inclusive
upper endpoint and least closing floor]], and
[[theory/g0_cycles/L371_t_equals_f/_index|L371's m >= 2 seal puts every
92-cycle minimum above T, the window's lower end]]. The
[[../library/hercher_2023_no_mcycles_91/_index|cycles shelf holds the Hercher source
whose repaired ladder underlies this dependency chain]].

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames the
periodic-word descent sector and the m-graded duty atlas around L370]].

**Standing.** Proved. The general-cell descent/hover dichotomy (Theorem 2G,
recorded in the proof without its proof, not part of the statement) is stated
for every cell with gcd(K, A) >= 2; this claim consumes only its
descent branch, and
[[theory/g0_cycles/L371_t_equals_f/_index|L371 states the threshold identity
T = 3^K/Delta exactly and proves T and F never equal]]. The dichotomy's known
wording defect (iterated descent lands at the primitive-root cell, not
necessarily a coprime cell) is corrected wherever this page states it. The
hover branch — everything the dichotomy does not put in
descent — remains open and quantitatively priced; see the
[[research/g0_cycles/duty_atlas_descent_l370/doors/hover_branch/_index|hover_branch]]
door. No rung-184 instrument moves the 184 boundary; see
[[research/g0_cycles/duty_atlas_descent_l370/doors/descent_boundary_184/_index|descent_boundary_184]].
Extending the atlas past m = 112 has named hazards; see
[[research/g0_cycles/duty_atlas_descent_l370/doors/atlas_beyond_112/_index|atlas_beyond_112]].
The stated theorem carries its pinned-record qualification in part (4); the
atlas census itself remains a recorded machine output. Author-recorded (tier 0):
no independent verification record (revision, scope, verdict) is retained under
`evidence/verify/`; the standing rests on the proof and evidence named here.
On 2026-10-07 the proof's section-4 lower end T of W92* was corrected from
crediting L229 (whose window starts at 3.745000e21) to L371's m >= 2 seal
(L371 statement part (v): S >= 3^K + 2^{K-2}, so x_min > T), and L371 was
added to `depends_on`. On 2026-10-07 the proof's section-3 value m([2]^L) = 0 was
corrected from citing Lemma M (stated only for words with both letter types)
to the block-start rung definition (no letter 1 precedes any block).

## Roadmap

The standing prose records the delivered theorem and atlas census.
The remaining work is:

- [ ] Push the descent boundary past 184 — provably equivalent to killing W92*:
  [[research/g0_cycles/duty_atlas_descent_l370/doors/descent_boundary_184/_index|descent_boundary_184]].
- [ ] Close the hover branch of the general-cell dichotomy — the
  norm floor sits ~66 bits short at the corner:
  [[research/g0_cycles/duty_atlas_descent_l370/doors/hover_branch/_index|hover_branch]].
- [ ] Extend the certified atlas past m = 112 — pure compute with named hazards:
  [[research/g0_cycles/duty_atlas_descent_l370/doors/atlas_beyond_112/_index|atlas_beyond_112]].

**Next:**

1. Everything descent-side funnels to rung 92: kill W92* by sweep
   ([[theory/g0_cycles/L369_corner_slice_2e58/_index|L369's bottom-slice
   mechanism]] at full-window scale) or by floor raise to
   [[theory/g0_cycles/L230_w92_closing_price/_index|L230's exact closing
   price]] — partial corner progress moves the shadow window
   one-for-one.
2. Price any quantitative hover attack at the doubled corners (the
   small-eps even-d cells, each continued-fraction generation's doubled
   corner), not generic cells — that is where hover content persists.
3. Atlas extension is fundable compute: derive the v-box per rung,
   >= 256 fractional bits, record real-window and integer-live
   counts separately.

## Research

Approaches and exploratory work concerning L370 are collected in
[[research/g0_cycles/duty_atlas_descent_l370/_index|its research collection]].
