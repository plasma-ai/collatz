---
name: theory/g1_tower/L614_supply_side_positional_saturation/_proof
desc: |
  Proof of L614: the score decrement and both clearance routes (a),
  the H1 iff and pd demand (b), DIV* via block-boundary minima (c),
  the exact bank-rise certificates and L600 LEMMA A (d), the source
  class from the composed hop equations with L30(ii)'s bijection and
  L600 THEOREM 2 (e), and the two no-go corollaries at L613(e)'s
  scope.
tags: []
sources: []
created: 2026-07-30T11:04:09Z
updated: 2026-12-09T08:21:53Z
---

# theory/g1_tower/L614_supply_side_positional_saturation/_proof

[[theory/g1_tower/L614_supply_side_positional_saturation/_index|..]]

***

Setting and notation as on the statement page: anchors, depths, gaps,
scores, pd and clearance per
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]]; the positional
predicates DIV\*(w), H1(w) and the exact identity `x_N = P_N(n + S_N)` per
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]; LEMMA A, THEOREM 2 and
the COROLLARY of [[theory/g1_tower/L600_post_tape_universality/_index|L600]];
THEOREM U fenced to the hop identity
([[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]]). Throughout, `w` is
the word `1^{d_0} 0 1^{d_1} 0 ⋯` with `g_i = 1` and either `d_{i+1} = d_i + 1`,
`d_0 ≥ 4` (the linear ray) or `d_{i+1} = ⌈3d_i/2⌉`, `d_0 ≥ 18` (the variant
ray, [[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]]'s). Anchors of
`w` sit at `r_0 = 0`, `r_{i+1} = r_i + d_i + 1`, with even exits
`e_i = r_i + d_i`; these are word positions, and every quantity below is
read positionally (L601's inventory; L600 LEMMA B) — realizations enter
only at (d)–(e).

**(a) PD and clearance.** The anchor score is `B_{r_i} = 3d_i − 2r_i`, so

    B_{r_{i+1}} − B_{r_i} = 3d_{i+1} − 3d_i − 2(r_{i+1} − r_i)
                          = 3d_{i+1} − 5d_i − 2.

Linear ray: `3(d_i+1) − 5d_i − 2 = 1 − 2d_i < 0` for `d_i ≥ 1`. Variant
ray: for even `d_i`, `(9/2)d_i − 5d_i − 2 = −d_i/2 − 2 < 0`; for odd `d_i`,
`(9d_i+3)/2 − 5d_i − 2 = −(d_i+1)/2 < 0`. So the anchor scores strictly
decrease, and by L577(A) — pd at an anchor iff its score is ≥ every later
anchor's — every anchor is pd, and the next anchor is the next pd anchor.

For the clearance, L577(B)'s closed form is
`Q_{r_i} = max(0, max_{ρ > e_i} [3a_ρ − 2(ρ − e_i)])` over later anchors
`ρ`. Writing the term at `r_j` (`j ≥ i+1`) as
`3d_j − 2(r_j − e_i) = B_{r_j} + 2e_i` and using the strict decrease of
`B`, the supremum is attained at `j = i + 1` (attainment is not an issue:
the terms strictly decrease), giving

    Q_i = B_{r_{i+1}} + 2e_i = 3d_{i+1} − 2(r_{i+1} − r_i − d_i)
        = 3d_{i+1} − 2  > 0.

Second route, recorded as a consistency check (not independent: L578(b)'s
identity is L577(B)'s closed form read at its attaining anchor):
[[theory/g1_tower/L578_clearance_financing_cap/_index|L578]](b)'s accounting
identity `Q_r = 3D − 2τ` on the canonical next-pd window. Here the next pd
anchor is the next anchor, so the window is the single even step of the
gap: `τ = 1`, `(O, E) = (0, 1)`, `D = d_{i+1}`, and `Q_i = 3d_{i+1} − 2`
again. The window's exact integer certificate at `O = 0` reduces to
`2^{Q_i + 5} ≤ 8·x_{e_i}^3`, i.e. `2^{d_{i+1}} ≤ x_{e_i}`, immediate from
`x_{e_i} = 2^{d_{i+1}+1} m_{i+1} − 2` on any realization — the certificate
is genuinely non-vacuous, with slack of order `3·bits(m_{i+1})`, exactly
the financing-cap reading of L578(f).

**(b) H1, in TENDING form.** `d_{i+1} → ∞` on both rays, so
`Q_i = 3d_{i+1} − 2 → ∞`, and L577(E) — an iff: H1 holds iff `Q_r → ∞`
along pd anchors, and here every anchor is pd — gives H1(w). The minimum
pd depth in block `i` is `⌈Q_i/5⌉ → ∞` (L577(E)), the depth-zero gap point
is not pd because `Q_i > 0`, and the pd demand `5d_i ≥ Q_i = 3d_{i+1} − 2`
holds throughout: linear, `5d_i − 3d_i − 3 + 2 = 2d_i − 1 > 0`; variant,
even `d_i`: `5d_i − (9/2)d_i + 2 = d_i/2 + 2 > 0`, odd `d_i`:
`5d_i − (9d_i − 1)/2 = (d_i + 1)/2 > 0`. L578(e)'s telescope is exact:
`B_{r_i} − B_{r_{i+1}} = 5d_i − Q_i` by substituting (a)'s two displays.

**(c) DIV\*.** In L601's coordinates `P_N = 3^{O_N}/2^N` and `S_N ≥ 0`.
Within a block each odd step multiplies `P` by `3/2` and the single even
step (the block's endpoint) multiplies it by `1/2`; so on the index range
of block `i` the minimum of `P` is attained at one of the two boundary
values `P_{N_{i−1}}, P_{N_i}` (rise-then-single-drop). The boundary values
are

    P_{N_i} = Π_{j ≤ i} 3^{d_j} / 2^{d_j + 1},

with every factor `> 1` (equivalent to `d_j ≥ 2`; here `d_j ≥ 4`) and the
factors' logarithms `d_j·log(3/2) − log 2 → ∞`; hence `P_{N_i} → ∞`
strictly increasingly, so `inf_{N ≥ N_i} P_N ≥ P_{N_{i−1}} → ∞`, i.e.
`P_N → ∞`. With `S_N ≥ 0`, `P_N(1 + S_N) ≥ P_N → ∞`, which is DIV\*(w).

**(d) The bank rises at every hop, for every mantissa.** The claim is
`2^{d_{i+1} + 1} < 3^{d_i}` at every hop (`g_i = 1`).

Linear ray: the base is the exact certificate `3^4 = 81 > 64 = 2^6`, and
if `3^d > 2^{d+2}` then `3^{d+1} = 3·3^d > 3·2^{d+2} > 2^{d+3}`; induction
from `d = 4`. (The threshold is exact: `3^3 = 27 < 32 = 2^5`.)

Variant ray: `⌈3d/2⌉ + 1 ≤ (3d+3)/2`, so it suffices that
`3^{2d} > 2^{3d+3}`, i.e. `9^d > 8^{d+1}`. The base is the exact integer
certificate `9^18 = 150094635296999121 > 144115188075855872 = 8^19`, and
multiplication by `9 > 8` propagates it to every `d ≥ 18`. The monotone
surrogate `9^d > 8^{d+1}` is used because the raw predicate
`3^d > 2^{⌈3d/2⌉+1}` is NOT monotone below 18 — it holds at `d = 12` and
fails at `d = 17` — so a direct induction on it would be unsound; the
surrogate is monotone and implies it.

By L600 LEMMA A — `2^{d'+g} < 3^d ⟹ m' > m` unconditionally in `m` —
every realization of `w`, for every odd source mantissa, has
`m_{i+1} > m_i` at every hop. No hypothesis on the mantissa is used.

**(e) Realizations above every floor.** Fix `W ≥ 1`. The prefix of `w`
through the terminal odd-run exit has raw length

    L = Σ_{i ≤ W} d_i + (W + 1),

each block contributing its run and one even step. By
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]](ii) the map
(residue mod `2^L`) → (first `L` T-parities) is a bijection, so exactly
one residue class mod `2^L` realizes the prefix; L600 THEOREM 2 (items 1
and 3) exhibits realizing positive integers, and its Mersenne
representatives have every windowed mantissa above any prescribed floor
for large `t` — which already proves (e). (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) The source-side form displays
the class explicitly: a realization has anchor depths `d_i` and gap
lengths `1` (the gap length is `g` by L577(D), so the word forces
`g_i = 1` — it is not a separate constraint), and composing THEOREM U at
`g = 1`, `m_{i+1}·2^{d_{i+1}+1} = 3^{d_i} m_i + 1`, gives by induction

    2^{A_i} m_i = 3^{D_i} m_0 + C_i,
    A_{i+1} = A_i + d_{i+1} + 1,  D_{i+1} = D_i + d_i,
    C_{i+1} = 3^{d_i} C_i + 2^{A_i},   A_0 = D_0 = C_0 = 0,

with `d_0 + A_W + 1 = L` (induction: `A_W = Σ_{1 ≤ i ≤ W}(d_i + 1)`).
Terminal oddness `m_W ≡ 1 (mod 2)` is `v_2(3^{D_W} m_0 + C_W) = A_W`,
i.e. `3^{D_W} m_0 + C_W ≡ 2^{A_W} (mod 2^{A_W+1})`, i.e.

    m_0 ≡ (2^{A_W} − C_W)·3^{−D_W}  (mod 2^{A_W+1}),

one class of odd `m_0`, equivalently one class of `x_0 = 2^{d_0} m_0 − 1`
mod `2^L` — necessarily THE realizing class of L30(ii)'s bijection, since
realization implies the congruence and both are single classes mod `2^L`.
The class contains members with `m_0` above any floor `M` (an arithmetic
progression), and by (d) every one of its `W + 1` banks then exceeds `M`. ∎

**COROLLARY 1 (the supply-side no-go, finite-prefix reading).** *Proof.*
The word `w` satisfies every enumerated input. The tail predicates:
DIV\*(w) by (c) and H1(w) by (b) — by L601 these are exactly the
positional content of divergence and H1. The displays, instantiated on
`w`'s anchor stream and its realizations: L577's displays are (a)–(b)'s
content; L578(a) holds at every pd anchor (`5d_i ≥ Q_i`), (b)/(c) hold
with non-vacuous exact certificates, (e)'s telescope is exact, and (d)
reads on `O ≥ 1` windows only, which do not occur; L598's NBT is
satisfied maximally (every hop rises, by (d)), and NBT-F/NBT-Q have empty
antecedents (no frozen hop, no non-increasing run); L600's LEMMA A is the
tool of (d) and THEOREMS 1–2 are ambient statements about other seeds;
[[theory/g1_tower/L610_two_run_hop_ceiling/_index|L610]] (0.1)–(0.3) hold at
every hop (exact bit identity at `g = 1`) while §§1–5's displays are
conditional on a bounded-bank hop or a low landing and hold vacuously on
realizations lifted above the bank floor;
[[theory/g1_tower/L612_low_low_hop_census/_index|L612]]'s counts are satisfied
at zero and [[theory/g1_tower/L613_pair_uniform_census_rate/_index|L613]]'s
ambient upper bounds are compatible with the selected stream. Now take
an instrument of the class. From `w`'s positional data and the truth of
DIV\*(w) and H1(w) alone it fixes an anchor index `i_0`, which bounds
both the finite window it reads and the landing it asserts, and a floor
`M_0`; it concludes a low bank landing — some hop with `m ≤ M_0` or
`m' ≤ M_0` at an anchor index `≤ i_0`. Because `i_0` and `M_0` are fixed
by the word and not by any seed, `W ≥ i_0 + 1` may be chosen after them.
Take (e)'s realization `n` of the first `W` blocks with `m_0 > M_0`. Its
parity word agrees with `w` through block `W` (L30(ii)), so its letters,
depths and gaps through index `i_0` are `w`'s; every input the
instrument consumes is true as listed above; and by (d) all
`W + 1` of its banks exceed `M_0`. So the instrument's conclusion, fixed
by the word, fails on `n`: no such instrument is sound on the
finite-prefix realizations of `w`. A recurrence or frequency conclusion
that commits to a low landing at an index so fixed fails on the same
realizations. Scoped exactly as L613(e) scopes its own ceiling: this
walls compositions consuming the ENUMERATED displays, never "any argument
whatsoever". ∎

What this proof does not show. The realization `n` is constrained by
`w` only through block `W`, so the DIV\* and H1 of its own orbit are not
established, and `w` itself has no known integer seed (TIF\*, L601,
open). No single integer orbit is therefore shown to satisfy DIV\*, H1
and the displays while having no low bank, and the argument does not
refute an instrument on genuine orbits; such an instrument could hold
vacuously if L527 holds. Nor does it reach an instrument whose `i_0` or
`M_0` depends on the seed, since `W` is chosen after `i_0` and `M_0` and
before the seed.

**COROLLARY 2 (L600's trichotomy, bank-level conclusions on
finite-prefix realizations).** *Proof.* L600's COROLLARY: any proof of
the surviving target must consume (i) the infinite tail — divergence, or
H1's eventually-always quantifier; or (ii) the seed's own bitlength; or
(iii) archimedean orbit-vs-seed data, pre-killed through
[[theory/g2_divergence/div/L326_mod3_sieved_packing_cap/_index|L326]]. By L601,
route (i)'s positional content is exactly the pair DIV\*(w) ∧ H1(w). An
instrument for bank-level conclusions that consumes route (i) only as
this positional truth of the word, together with finite-window positional
data, and whose landing index and floor are fixed by that data alone, is
an instrument of COROLLARY 1's class; by COROLLARY 1 it is not sound on
the finite-prefix realizations of `w`, while `w` has the full
infinite-tail data. So route (i), consumed only as positional truth of
the word, is insufficient for bank-level conclusions on finite-prefix
realizations. With (iii) pre-killed, an instrument leaves COROLLARY 1's
class only by reading route (i) on the orbit itself rather than on its
word — an orbit that follows `w` forever has seed `ν(w)`, so for `w` this
presupposes the integrality of `ν(w)`, L601's address — by letting its
landing index or floor depend on the seed (route (ii)), or by an additive
global currency outside the named display set. Not shown: that route (i)
is insufficient on an integer orbit that itself carries DIV\* and H1,
since COROLLARY 1's realizations are not shown to carry them. ∎

The two corollaries bound nothing and assert nothing about the target's
truth: if [[theory/spine_potential/L527_g1_tower_kill/_index|L527]] holds there
are no divergent H1 orbits and the target is vacuously true. `w` is a
candidate counterexample *word*; whether `ν(w)` is an integer is TIF\*
(L601), open, and untouched here.
