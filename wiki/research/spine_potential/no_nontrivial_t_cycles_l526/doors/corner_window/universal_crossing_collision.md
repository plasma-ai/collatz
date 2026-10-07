---
name: research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/universal_crossing_collision
title: The universal crossing-collision law
desc: |
  Conductor sharing between any two crossings is one exact
  divisibility: the gcd divides the odd part of
  N(U) = S(U) + 2^n - 3^f — never vacuous, with a shared prime
  bounded by the gap carrying it. With the window floor and the lcm
  growth law, the moving-conductor decay obligation reduces to one
  moment bound with a Mertens ceiling: the measured yield leaves only
  ~1.5-1.9 bits per crossing over the door's 46-fold growth,
  sensitive to the measured additive constant. Tier 0, elementary.
tags: []
sources: []
created: 2026-07-31T22:45:00Z
updated: 2026-10-07T21:35:31Z
---

# The universal crossing-collision law

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/_index|..]]

***

**Tier: 0 (author-recorded).** Every result below is this page's own; N1–N4 are
candidate proofs awaiting adversarial audit, N5 is a reduction and not a proof of
the decay obligation it reduces. No verification tier is asserted, and no
consequence for L526 is claimed. The page exists because it removes the two
*qualitative* gaps in the moving-conductor decay obligation (non-adjacent prime
recycling, and the absent per-conductor lower bound) and states exactly what
quantitative deficit remains.

## Setting

Coordinates as on `moving_cofactor_saturation_wall`: `S(W) = Σ_j 3^{K−j}2^{q_j}`,
`Δ = 2^A − 3^K`, `D(W,x) = S(W) − xΔ`, prefix law `2^n x_n = 3^f x + S(U)`; at an
odd endpoint `x_ν + 1 = 2^{s_ν}u_ν` with `u_ν` odd, `b_ν = v_3(u_ν)`,
`c_ν = u_ν/3^{min(b_ν, f_ν)}`, `L_r = lcm_ν c_ν`.

## N1 — the law

*Rung: candidate proof.* Let `x_ν`, `x_μ` be two odd endpoints of the actual
trajectory with intervening block `U` (length `n`, `f` ones), and put

    N(U) := S(U) + 2^n − 3^f.

Then `gcd(u_ν, u_μ)` divides the odd part of `N(U)`; in particular a prime `p`
divides both conductors only if `p | N(U)`.

*Proof.* `g = gcd(u_ν,u_μ)` is odd and `x_ν ≡ x_μ ≡ −1 (mod g)`. Reducing
`2^n x_μ = 3^f x_ν + S(U)` mod `g` gives `−2^n ≡ −3^f + S(U)`, i.e. `g | N(U)`. ∎

`N(U)` is the image of `−1` under the block map `y ↦ (3^fy + S(U))/2^n`, up to the
normalization `x_μ + 1 = N(U)/2^n`: conductor sharing says exactly that the block
map moves `−1` by a multiple of the shared modulus. The `+1` is the whole source
of the constraint; the twin sign `3x−1` replaces `N(U)` by `S(U) − 2^n + 3^f`.

**Specialization.** For adjacent crossings `U = 1^s0^d`: `S(U) = 3^s − 2^s`,
`N(U) = 2^s(2^d − 1)`, odd part `2^d − 1` — the recorded adjacent collision bound,
recovered as one case.

## N2 — non-degeneracy and size

*Rung: candidate proof.* With `z = n − f`:

1. `N(U) = 0` iff `z = 0`, i.e. iff `U = 1^f`;
2. if `z ≥ 1`, `2^n − 2^f ≤ N(U) < 2^z3^f + 2^n`;
3. hence between distinct crossings `log_2 gcd(u_ν,u_μ) < 1.585·n + 1`.

*Proof.* `S(U)` is minimized over words with `f` ones in `n` slots by the ones at
`0..f−1`, giving `3^f − 2^f`, and maximized by the ones at the top, giving
`2^z(3^f − 2^f)`. So `N(U) ≥ 2^n − 2^f`, zero only when `n = f`, where the
all-ones word attains it; and `N(U) < 2^z3^f + 2^n ≤ 2^{1.585n+1}`. ∎

Distinct crossings are separated by at least one zero letter, so the law is never
vacuous between them: **a prime can be recycled only across a block long enough
to carry it,** `n > (log_2 p − 1)/1.585`.

## N3 — conductor floor trade

*Rung: candidate proof, conditional on the window floor.* With every element of a
hypothesized corner cycle exceeding the tracked floor `t_0` (the certified
corner floor of [[theory/g0_cycles/L370_duty_atlas_descent/_index|L370]](3),
as L619 records it),
`u_ν > t_0/2^{s_ν}`; and because the word's ones are partitioned by its maximal
runs, whose lengths are exactly `s_ν = v_2(x_ν+1)`, one has `Σ_ν s_ν = K` and
therefore, for every `S ≥ 1`,

    #{ν : s_ν ≥ S} ≤ K/S,      #{ν : u_ν ≤ t_0/2^S} ≤ K/S.

Small conductors are not excluded pointwise — they are *counted*: each one
consumes at least `S` of the `K` available ones. The run partition also bounds
the crossing count itself: every maximal one-run ends at a zero letter, so the
number of crossings satisfies `r ≤ H = A − K` unconditionally (and `r = K/λ`
exactly, with `λ` the mean run length).

## N4 — lcm versus recycling multiplicity

*Rung: candidate proof.* With `I_p = {ν : p | c_ν}`,

    log L_r ≥ ( Σ_ν log c_ν ) / max_p |I_p|,

and, by N1–N2, `(|I_p| − 1)(log_2 p − 1) ≤ 1.585·A` for every prime `p`, because
the intervening blocks between consecutive members of `I_p` are disjoint
sub-blocks of the word.

*Proof.* `log L = Σ_p (max_ν v_p(c_ν)) log p` and
`Σ_ν v_p(c_ν) ≤ |I_p| max_ν v_p(c_ν)`. ∎

## N5 — the reduction of the decay obligation

*Rung: reduction (not a proof).* Survivors of the moving-conductor test are the
`(x,W)` with `L_r(x) | D(W,x)`. Two independent halves remain:

- **completion side.** An upper bound
  `#{V : S(V) ≡ t (mod L)} ≤ C·binom(a,k)/L` — **false as posed, walled on the
  [[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/mcld_program|mcld_program]]
  page (W): `Σ_t N_L(t)^2 ≥ Σ_t N_L(t) = M` and `max_t N_L(t) ≥ 1`, so an
  occupied fiber forces `C ≥ L/M`, and the repair by an `ord_L(2)` hypothesis
  fails on an explicit injective Mersenne family.** Saturation (the companion
  page's Result 2) gives non-emptiness of this fiber below its bar — but that
  bar is `min{k−b, a−k−5b}+1 ≈ 1.2e20` (≈67 bits) and the actual conductor
  lcms are already 71–73 bits at the first crossing, so it does not reach the
  moduli this clause consumes. **Above
  `r_2 = ⌈(2A−K)/8⌉ = 55775811604430667560` there is no multiplicity at all:
  the lcm exceeds the tail carry range, the map is injective modulo it, and
  the survivor condition pins the free tail's carry to one computable
  residue — `S(V) = (t_x(r) mod L'_r(x))` with
  `t_x(r) = 2^{A−n_r}x − 3^{k_r}x_{n_r}` (mcld_program, Object and C).** Exact
  uniformity is *false* in general: `2^q` is periodic mod `L`
  with period `ord_L(2)`, so translating one one-position by that period keeps the
  class, forcing multiplicities `≳ a/ord_L(2)`. Only an upper bound can be asked.
- **start side.** A density bound for the `x` whose actual conductors satisfy
  `L_r(x) ≤ 46^r`. By N4 that forces small `Σ log c_ν` — which N3 allows for at
  most `K/S` crossings — or a large recycling multiplicity; and by N1 every
  recycling event is an exact congruence on the trajectory's own block,
  `S(U_{ν,μ}) ≡ 3^f − 2^n (mod p)`. A small lcm is therefore cut out by
  codimension conditions, one per recycling pair.

**Quantitative honesty.** At the corner these bounds do not close: with
`A ≈ 3.26e20`, N4 still permits a 74-bit prime to divide `~7e18` conductors. The
page's contribution is the exact reduction plus the removal of the qualitative
gaps; the residual need is one line — *the average recycling multiplicity along an
actual corner trajectory is `O(log c̄)`* — and that, with the completion-side
bound, is the whole of the decay obligation.

## N6 — 3-part collision parity

*Rung: candidate proof.* For a block with `f ≥ 1` ones, highest one-position `q`
and trailing zero count `z_last = n − 1 − q`,

    N(U) ≡ (−1)^q + (−1)^n   (mod 3),

so `3 | N(U)` iff `z_last` is even; hence if the zero-run immediately preceding
the later crossing has odd length, 3 divides at most one of the two conductors.

*Proof.* Mod 3 only the top rank of `S(U)` survives and `3^f ≡ 0`, so
`N(U) ≡ (−1)^q + (−1)^n`, which vanishes iff `n − q = z_last + 1` is odd. ∎

The adjacent case reads `3 | 2^d − 1` iff `d` is even — the same rule. This
constrains exactly the loss in `c_ν = u_ν/3^{min(b_ν, f_ν)}`: the crossings that
carry a 3-part are tied to the parity of the intervening zero-runs.

## N7 — the Mertens ceiling on this instrument's yield

*Rung: (i)–(ii) candidate proof, (iii)–(iv) heuristic, (v)–(vi) reduction.*

(i) *Exact.* `R := Σ_ν log c_ν − log L_r = Σ_p (Σ_ν v_p(c_ν) − max_ν v_p(c_ν))
log p ≥ 0`, zero exactly when the conductors are pairwise coprime.

(ii) *Exact.* By N1 every recycling incidence is one congruence on the word:
`p^j | c_ν, c_μ ⇒ p^j | N(U_{ν,μ})`.

(iii) *Heuristic, corrected after measurement.* The tempting accounting — start-side
density `e^{−R}` times completion-side survival `1/L_r` = `1/Π_ν c_ν`, "the lcm
cancels" — is **wrong**: `e^{−R}` is the probability of a *prescribed* recycling
structure, and the entropy of typical structures cancels it. The operative quantity
is the plain moment `E_x[1/L_r(x)] ≈ 1/L_r^{typ}`, and by Mertens
(`Σ_{p≤r} (log p)/p = log r + O(1)`) the typical lcm of `r` conductors of size `c̄`
satisfies

    log_2 L_r^{typ}/r ≈ log_2 c̄ − log_2 r + O(1),

measured as `log_2 c̄ − log_2 r + 2.5` over `r = 10 … 10^5` for random 30-bit and
70-bit conductors (two independent implementations agree; see Evidence), with
actual crossing conductors running a further ≈ 1–1.6 bits *below* the random
populations (less waste — favorable). **The yield of this instrument degrades
like `log_2 r`.**

(iv) *Corner estimate.* With `log_2 c̄ ≈ log_2 t_0 − λ = 73.25 − λ` from N3, the
yield is `(73.25 − λ) − log_2 r + 2.5` bits per crossing against the `5.52` that
`θ < 1/46` requires. The crossing count is bounded by `r ≤ H` (N3's run
partition; `log_2 H = 66.70`), and the corner's own statistics give `λ ≈ 2`,
i.e. `r ≈ K/2` (`log_2 = 66.48`). At `λ = 2` the yield is `≈ 7.05–7.27` bits per
crossing — heuristically sufficient across the whole range, but with a margin of
only **≈ 1.5–1.8 bits per crossing** (`≈ 1.9` on the most favorable constants).
Two sensitivities, on the record: (a) the margin is consumed by `log_2 r`, so the
mechanism is tightest at the top of the crossing range — with the measured
`+2.5` constant the crossover sits at `log_2 r ≈ 68.2`, above the corner's own
count, but with the crude `O(1) = 0` constant it sits at `≈ 65.7`, *below* it:
the margin claim rides the measured constant, which the actual-conductor
populations support with room; (b) the program requires a mean crossing-run
length `λ ≲ 3.7` (treating `log_2 r ≤ 66.5` as fixed) up to `λ ≲ 5.1` (with the
exact coupling `r = K/λ`); the corner's word statistics give `λ ≈ 2`, so it
holds — but it is a stated hypothesis of the program, not an unexamined
assumption. (The two crossovers and the 3.7 were corrected on 2026-10-07
from 68.4, 65.9 and 3.9, which used `log_2 t_0 ≈ 73.4` in place of `73.25`.)

(v) *The crux.* MCLD needs (a) the completion-side multiplicity bound and (b) a
moment bound `E_x[1/L_r(x)] ≤ Cθ^r` — an upper bound of Mertens strength on the
coprimality defect of the actual conductors, with a constant that preserves the
margin of (iv). A union bound over recycling structures cannot supply it (≈ 203
bits to name a pair and a prime against ≥ 1.585 bits gained); a divisor-sum or
second-moment estimate is the right instrument, and N1/N2/N6 are the arithmetic
that constrains the defect.

(vi) *Conditional consequence today.* Granting the completion-side bound and the
floor, `1/L_r ≤ 1/max_ν c_ν` is an `r`-independent constant, so this instrument
decides crossing bands only up to `r ≈ 12`; the `r`-dependence is exactly (v).

## N8 — the completion-side constant, measured

*Rung: computational evidence.* Exhaustive enumeration of `C(a,k) mod L` on toy
cells gives `C = max/mean` between **1.002 and 1.091** for 3-free `L` (ten cells,
`L` up to 127), and **up to 2.83** when `3 | L` (49-fold spread at `L = 27`),
the latter because mod `3^m` the carry reads only the top `m` ranks.

*Scope of this constant (load-bearing).* The measured `C = max/mean` takes the
mean on the support, i.e. `max_t N_L(t)·|support|/M`; N5 demands
`max_t N_L(t)·L/M`. The two agree exactly when the carry set saturates `Z/L`
and diverge by the factor `L/|support|` otherwise. All ten cells here are deeply
dense (`binom(18,9) = 48620` against `L ≤ 127`), so they lie entirely inside the
agreeing regime. On the sparse family `(a,k,L) = (12,7,2^17−1)` the same
instrument reads `1.0000` while the demanded constant is `165.4937`. This
measurement therefore covers the completion side only where `L ≤ M`; see the
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/mcld_program|mcld_program]]
page, sections D and I. Above that page's `r_2` the quantity being measured is a
0/1 indicator, so the constant is 1 and the periodicity floor below is vacuous
(`ord_L(2) > a − k` is forced).

The instrument samples the near-uniform regime, after one correction of scope:
`c_ν = u_ν/3^{min(b_ν,f_ν)}` is 3-free exactly when `f_ν ≥ b_ν`, which holds for
all but the earliest crossings (at the corner `b_ν ≤ 41`, and `f_ν ≥ 42` from
the 43rd crossing on) — but the start itself has `f_0 = 0`, so `c_0 = u_0` keeps
its full 3-part, and the plain lcm is **not** 3-free in general: exactly

    v_3(L_r) = max_ν (b_ν − f_ν)^+  ≤  41   at the corner,

bounded and `r`-independent (measured on fresh trajectories: `v_3(L_r) > 0` on
37% — the `3 | u_0` fraction — and equal to the displayed formula on every one).
The analysis therefore passes to the 3-free sub-lcm `L′ = lcm` of the 3-free
`c_ν`: since `L′ | L_r`, every survivor of the full test survives the `L′` test,
so the decay obligation may be run on `L′` outright — which *is* 3-free, lies
exactly in the measured near-uniform regime (`C ≈ 1.1`), and gives up at most
the bounded prefix contribution (`≤ 41·log_2 3 ≈ 65` bits once, nil per
crossing). The 3-part reduction that looks like a loss in the rotation collapse
is what puts the instrument on the good side of this dichotomy.

## N9 — the analytic instrument

*Rung: reduction.* Expanding in additive characters mod `L = L_r(x)`,

    N_r = Σ_x (1/L) Σ_{j mod L} Σ_W e( j (S(W) − xΔ)/L ),

whose `j = 0` term is `|{W}|·E_x[1/L_r(x)]` (the moment estimated in N7) and whose
`j ≠ 0` terms are twisted carry sums with an exact transfer-operator form (state:
partial carry mod `L` and ones used). **The decay obligation is exactly a
main-term moment bound plus a bound on the `j ≠ 0` sum — but at the corner
that second half is not a spectral gap.** At any start whose fiber is
occupied, `|Σ_{j≠0} ζ^{−jt} Ŝ_L(j)| ≥ L − M`, so the `j ≠ 0` part exceeds the
`j = 0` part `Ŝ_L(0) = M` by the factor `L/M − 1`; under the `L'_r ≥ 46^r`
scale that is `≥ 2^{2.3957e20}` at `r = ⌊K/2⌋`. No estimate uniform in `x` can
absorb it, and the surviving obligation is cancellation across the start
family — an incidence count at the actual phase, the tail target
`t_x(r) = 2^{A−n_r}x − 3^{k_r}x_{n_r} mod L'_r(x)`. N8's measured constant is
a gap only in the dense toy regime (see N8's scope note); the periodicity
floor `≳ a/ord_L(2)` bounds how large a dense-regime gap can be. Consequences
and proofs: the
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/mcld_program|mcld_program]]
page, Object and sections T, W, D, X, C — and above that page's `r_2` the
`j ≠ 0` bound is not an estimate at all but an interval-membership count for
the tail target.

## Independent-verification debt

The exact crossing-collision law, conductor floor trade, recycling bound,
three-part parity law, and reduction to the moving-target incidence count are
author-recorded at tier 0. They owe independent fresh-context adversarial
verification before tier promotion. Provisional reuse retains their tier-0
standing and does not itself trigger review. The heuristic and conditional
yield estimates retain their explicitly weaker standing.

## Literature standing (primary-source pass, partial)

A primary-source literature pass over N1–N8 returned partial
verdicts; it does **not** discharge the full literature/novelty audit these
pages owe, and every N keeps its rung. Verbatim findings:

- **N1, adjacent case: ADJACENT.** Simons–de Weger 2005 §2.1 carries the
  block chain equation verbatim; the gcd corollary (the collision law
  itself) is unstated there. **General N1: NOT-FOUND.**
- **N2: NOT-FOUND**; its extremal ingredients (the min/max of `S(U)` over
  words with `f` ones) are adjacent to Halbeisen–Hungerbühler 1997.
- **N4, N6, N7, N8: NOT-FOUND in the Collatz literature.**
- **N7(iii)'s Mertens law: PUBLISHED-SAME-SHAPE in the random-integer
  world** (CRSZ 2014, Fernández–Fernández, Hilberdink–Luca–Tóth — the
  typical-lcm literature): the `log_2 c̄ − log_2 r + O(1)` yield shape is
  known there, so (iii) can be cited rather than claimed; what remains
  unfound is its instance on actual crossing conductors.

Citation consequence: any novelty prose on the adjacent-sourced results
names the sources above; the remaining novelty surfaces are unaffected by
this pass (its NOT-FOUND verdicts aim, and do not discharge, the audit). The
full current primary-source audit remains the open act.

## Evidence

`evidence/universal_crossing_collision/main.py` — exact integers, standard
library only, exit 0 required. N1 on 1,309,404 real crossing pairs (400 random
odd starts × 160 steps), of which 557,053 share a nontrivial odd factor (largest
2,006,693,546,589; widest sharing gap 159 letters, so non-adjacent recycling is
exercised, not hypothesized); N2's vanishing case, size bounds and `log_2 gcd`
bound on the same pairs; N2's adjacent specialization; N3's run-length identity
`Σ s_ν = K` with `s_ν = v_2(x_ν+1)` over 300 real trajectories, and the
exception count; N4 on 3,000 random conductor vectors. Two controls, each of
which must flip a check: `main.py defect` (wrong sign on `3^f`) and `main.py n4`
(doubled right-hand side); both exit 1. The clean battery carries **10 checks, 0
failures**: N6's parity criterion is verified on 963,487 crossing pairs carrying
a one letter, and its consequence on the 357,715 pairs where 3 divides both
conductors — every one at an even trailing-zero block. N7(i)–(ii) are the
algebraic identities already covered by the N1/N4 rows; N7(iii)–(vi) are
heuristic or conditional and carry no engine claim, by design. Two further
measurements back N8 and N7: `p1_multiplicity_check.py` (multiplicity constants,
16 toy cells, exit 0) and `lcm_waste_check.py` (the lcm waste table against the
Mertens prediction, three populations × five values of `r`, exit 0, ~3 min).

`evidence/universal_crossing_collision/third_check.py` — a second fully
independent battery (no shared code with `main.py`, its own RNG and trajectory
harness), exit 0 required: N1 and N6 on 250,075 fresh crossing pairs (44,107
sharing a factor), N3's run-length identity, the `v_3(L_r) = max_ν(b_ν−f_ν)^+`
formula of N8's correction on 400 trajectories, an independent implementation
of the lcm-waste measurement (random conductors track `log_2 r − 2.5` from
`r = 1000`; actual conductors run below it), and the corner yield arithmetic
of N7(iv) recomputed exactly (`log_2 t_0 = 73.250`, `log_2 H = 66.705`, yield
at `λ = 2` between 7.05 and 7.27 bits per crossing, λ-threshold 5.10 under the
`r = K/λ` coupling). Expected terminal line: `RESULT: PASS`.
