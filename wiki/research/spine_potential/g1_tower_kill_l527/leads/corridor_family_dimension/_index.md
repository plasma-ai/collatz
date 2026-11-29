---
name: research/spine_potential/g1_tower_kill_l527/leads/corridor_family_dimension
desc: |
  The enemy class is positive-DIMENSIONAL, pinned on both sides. Proved
  (own chain): a Cantor family inside DIV* cap H1 with
  dim_H = lambda/(2 log2 3) = 0.1845 exactly; the 2-adic seed set of
  L601's equivalence (TIF*) inherits it by isometry; H1 forces upper
  ones-density >= 2/5, sharp, with no liminf floor. Candidate: the
  DIV* density law with dimension ceiling H(log3 2) < 1; THEOREM D's
  wider alphabets. Positional only — an obstruction, not a step;
  nothing here closes L527.
tags: []
sources: []
research_state: candidate
review_status: needs_update
created: 2026-07-31T10:45:00Z
updated: 2026-11-29T09:34:00Z
---

# research/spine_potential/g1_tower_kill_l527/leads/corridor_family_dimension

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/corridor_family_dimension/evidence/_index|evidence/]]: Seven exact-integer stdlib legs: main.py (LEMMA A control
independence, THEOREM B free-bit density, THEOREM D's (8,3)-alphabet
certificate); density_dim.py (DIV* density-law and dimension-ceiling
ingredients); full_shift_check.py (w_FS with its mutation battery);
desert_check.py (desert word w_D: H1's density dichotomy);
h1_density.py (THEOREM E on both filed witnesses); deep_checks.py
(hostile w_FE checks, real mutation battery); full_entropy_tools.py
(shared exact toolkit).

[[research/spine_potential/g1_tower_kill_l527/leads/corridor_family_dimension/verification_record|verification_record]]: Non-author adversarial disposition of the corridor packages (subjects
3-5) — all three subjects refuted-as-stated on artifact surfaces:
nonexistent usage executables and proof-location pointers. LEMMA A,
THEOREM B, COROLLARY C, the density law, THEOREM D's formulas and
table, THEOREM E and both optimality constants all survived by
name. The adjudicated repairs are live in evidence/; the verifier's
disjoint legs are retained under evidence/verify/. No tier is
asserted; the lead remains tier 0.

***

**Lead, tier 0 (author-recorded).** Rungs per clause: LEMMA A, THEOREM B with
its exact-value closure, COROLLARY C, and THEOREM E are *Proved* (own chain,
elementary; carriers `full_entropy_corridor`'s certificates, L601's
prefix-compatible cylinder residues, and — for THEOREM E — the L527 row's
definitions alone, each consumed at its own rung); the `DIV*` density law and
the dimension ceiling are *candidate proofs* (the ceiling half self-contained;
the equality remark additionally *conditional* on Besicovitch–Eggleston as a
named classical carrier); THEOREM D and the desert-word dichotomy are
*candidate proofs* (THEOREM D's inequality and formulas are derived and
machine-checked and one member is certified end to end); the swept `(ℓ,c)`
table and every finite audit are *computational evidence* at exactly their
stated ranges. A non-author pass returned refuted-as-stated on this lead's
artifact surfaces; the mathematical constructions and named analytic
conclusions, the density law, the ceiling half, every THEOREM D formula and
table row and the desert word's constants among them, survived by name and
are not promoted by it; the adjudicated artifact repairs are live in `evidence/`, and the
disposition with its retained verifier legs is recorded at
[verification_record.md](verification_record.md).

Conventions are `positional_height_complexity_fence`'s and
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]'s. `w_FE`, `w_FS`, and
equations (1)–(14) are `full_entropy_corridor`'s.

## The question

`full_entropy_corridor` exhibits single words in `DIV* ∩ H1` with positive —
even maximal — entropy, and the design law reads off: the coordinates
`(p_w, R_w, H*_w)` are permissive. But a single word is a single point, and a
point has dimension zero — so that says nothing yet about the class's metric
size. [[theory/wall/foundations/L66_no_affine_linearization/_index|L66]](5d) already
records the **measure** channel closing at *Haar-null, never empty*.
Dimension is the next coordinate down, and no other filed row addresses it.

## LEMMA A (control independence)

> Fix `w_FE`'s block geometry. The sequence `(d_i, m_i)`, and hence every
> boundary `(N_i, O_i)`, is independent of the cell choices. Consequently,
> for every `c ∈ {0,1}^ℕ` assigning one of `{100, 010}` to each of the
> `Σ m_i` cell slots — **all** of them free, not only the first `q` of each
> block — the word `w_c` satisfies (3), (7)–(10), `DIV*`, and (11)–(12)
> verbatim. So `F := {w_c}` is a Cantor subset of `DIV* ∩ H1`.

*Proof.* Both cells have length `3` and one `1`, so each contributes
`(ΔN, ΔO) = (3, 1)` whatever it is; by induction the boundary state, hence
the greedy `m_i` of (1), does not see the controls. (3) and `P_N ≥ 1` need
only that the in-cell minimum is the endpoint (`100`: `Q, 3Q/2, 3Q/4, 3Q/8`;
`010`: `Q, Q/2, 3Q/4, 3Q/8`). (8) — the load-bearing gap-domination step —
needs only `v ≤ 1` at gap positions, which holds because both cells carry an
isolated `1` and end in `0`. (7), (9), (10) are functions of `(d, m, d′)`
alone; `DIV*` uses only the band and the block count; (11)–(12) only
`(d_q, q, N)`. ∎

## THEOREM B (the dimension, exactly)

With the standard metric `d(x,y) = 2^{−min{n : x_n ≠ y_n}}`:

> ```
> dim_H F = λ/(2 log₂3) = 1/2 − 1/(2 log₂3) = 0.184535123… > 0.
> ```

*Proof (floor).* `F` has exactly `2^{f(N)}` prefixes of length `N`, `f(N)`
the number of cell slots begun before `N` (two cells, distinguishable at
their first letter). The uniform measure gives every length-`N` cylinder mass
`2^{−f(N)}`, so the mass distribution principle gives
`dim_H F ≥ liminf f(N)/N`. By (4), `m_i = λd_i/γ + O(1)` and block `i` has
length `d_i + 1 + 3m_i`, so `f/N → λ/(γ + 3λ)`; and
`γ + 3λ = (3 − log₂3) + 3(log₂3 − 1) = 2 log₂3`. A single block is
`O(log N)` long against `N`, so the within-anchor dips do not lower the
liminf. ∎

*Proof (ceiling — the matching upper half).* `F` is covered by its `2^{f(N)}`
cylinders of diameter `2^{−N}`, and for any `s > liminf f(N)/N` the `s`-sum
`2^{f(N)}·2^{−sN}` vanishes along a minimizing subsequence, so
`dim_H F ≤ liminf f(N)/N = λ/(2 log₂3)` — the same value the mass
distribution gives from below. Hence `dim_H F = λ/(2 log₂3)` exactly. ∎

## COROLLARY C (positive dimension on the seed side)

> L601's residues `R_N ≡ −C_N·3^{−O_N} (mod 2^N)` are prefix-compatible and
> depend exactly on `w[0..N)`; conversely `x mod 2^N` fixes the first `N`
> parities. So `ν : {0,1}^ℕ → Z₂` is a bijective **isometry**
> (`|ν(w) − ν(w′)|₂ = 2^{−min{n : w_n ≠ w′_n}}`), and
> ```
> dim_H { ν(w) : w ∈ DIV* ∩ H1 } ≥ 1/2 − 1/(2 log₂3) = 0.1845… .
> ```

The set on the left is the exact set of 2-adic seeds whose orbit is
positionally divergent and satisfies `H1` — the seed set of L601's
equivalence L527 ⟺ TIF\* (an equivalence, never a reduction).

> **Design-law row.** No positional instrument whose firing condition is a
> smallness statement in `(p_w, R_w, H*_w)` **or in Hausdorff dimension** can
> thin `DIV* ∩ H1` to nothing. Any instrument that closes L527 must consume
> the non-positional input L601 names — integrality of `ν(w)` — or an equally
> sign-sensitive arithmetic carrier.

**And the honest limit.** `Z_{≥0}` is countable, hence dimension zero, so a
positive-dimensional enemy set neither contains nor avoids it for dimensional
reasons. The dimension channel closes exactly where the measure channel did.
This is an obstruction row, not a step.

## The `DIV*` density law

> **Claim (candidate proof; elementary and complete).** `DIV*(w)` forces
> ```
> liminf_N O_N/N ≥ 1/log₂3 = log₃2 = 0.6309297535… ,
> ```
> and the constant is exact: `w_FE` and `w_FS` both sit **on** the floor
> (measured minimum prefix density beyond `N = 2000`: `0.630930` on both —
> `log₃2` to six places).

*Proof.* The positional height obeys the exact recursion `H₀ = 1`,
`H ← (3H+1)/2` at ones, `H ← H/2` at zeros (three forms verified equal:
L601's `P(1+S)`, the integer cylinder ledger `(3^O + C)/2^N`, and the orbit
recursion) — so `DIV*` says the real `(3x+1)/2`-orbit of the seed `1` driven
by `w` diverges. Fix `B ≥ 1` and `N_B` with `H_N ≥ B` past `N_B`. Past `N_B`
a one multiplies `H` by at most `(3/2)(1 + 1/(3B))`, a zero by exactly `1/2`;
since `log₂H_N` stays `≥ 0`, the ones fraction of `[N_B, N)` is at least
`(1 − c_B/(N−N_B))/(1 + λ + ε_B)`, and `B → ∞` gives the floor
`1/(1+λ) = 1/log₂3`. ∎

`DIV*` is thereby the one positional hypothesis in this cluster that is *not*
metrically permissive: it pins the cumulative density with zero slack.

## The dimension ceiling — the corridor is not full-dimensional

> **Claim (candidate proof, ceiling half self-contained; equality remark
> conditional).**
> ```
> dim_H(DIV*) ≤ H(log₃2) = 0.9499555271883306… < 1,
> ```
> `H` binary entropy; a fortiori `dim_H(DIV* ∩ H1) ≤ 0.94996`. With THEOREM
> D's scheme floor below, the corridor's dimension is pinned to
> `[0.576851…, 0.949956…]`: the answer to "is the enemy class
> full-dimensional?" is **no**.

*Proof of the ceiling (self-contained).* By the density law, for any rational
`ρ ∈ (1/2, log₃2)` every `DIV*` word eventually keeps `O_N ≥ ρN`. At scale
`2^{−N}` the set with that property from index `M` on is covered by the
cylinders with at least `m = ⌈ρN⌉` ones, at most
`Σ_{j≥m}C(N,j) ≤ ρ^{−m}(1−ρ)^{−(N−m)}` of them (minorize the binomial
identity at its smallest retained term — verified as an exact `Fraction`
inequality on a grid of `N ≤ 1000` and three rationals `ρ`). The per-letter
covering exponent tends to `H(ρ)`, so every `s > H(ρ)` has vanishing `s`-sum;
countable stability over `M` and `ρ ↑ log₃2` give the ceiling. ∎

*Equality (conditional on a named classical carrier).*
`{liminf density ≥ ρ} ⊆ DIV*` for every `ρ > log₃2` (then
`log₂P_N = O_N·log₂3 − N → ∞` and `H ≥ P`), and `dim_H` of the density class
is `H(ρ)` by **Besicovitch–Eggleston** (classical; consumed as a named
carrier, not re-proved in this tree). `ρ ↓ log₃2`:
`dim_H(DIV*) = H(log₃2)` exactly — ceiling half self-contained, floor half
riding the classical theorem. Via COROLLARY C's isometry `ν` the same numbers
transfer to the 2-adic seed set.

**The design-law nuance the ceiling fixes.** The class is entropy-*maximal*
(the full-shift ceiling on `full_entropy_corridor`) yet
dimension-*deficient* (ceiling `0.94996 < 1`). So metric dimension is the one
positional coordinate on which an instrument can certify "not the whole
space" — but never "nothing there" (COROLLARY C's floor `0.1845` stands), and
countable integrality targets have dimension `0`, so the dimension channel
still closes exactly where COROLLARY C files it: as an obstruction, not a
step.

## THEOREM D (the scheme's ceiling)

Let `A(ℓ,c)` be all length-`ℓ` binary words with exactly `c` ones **ending in
`0`**, so `|A(ℓ,c)| = C(ℓ−1, c)`; run the same construction with anchors
`1^{d_i}`, `d_i → ∞`, one separator, and `m_i` greedy-maximal cells.

> **(i)** Every certificate transfers provided `γ_ℓ = ℓ − c·log₂3 > 0` and
> `3γ_ℓ > 2λℓ`, i.e.
> `ρ := c/ℓ < ρ* := (5 − 2 log₂3)/(3 log₂3) = 0.3848829…`, with anchors deep
> enough that `d(3 − 2λℓ/γ_ℓ) > 5ℓ − 3`.
> **(ii)** `dim_H F(ℓ,c) = λ·log₂|A(ℓ,c)| / (γ_ℓ + λℓ)`.
> **(iii)** With the controls enumerating `A(ℓ,c)`,
> `p_w(K) ≥ |A(ℓ,c)|^{⌊K/ℓ⌋}`, so the entropy floor is `log₂|A|/ℓ`.
> **(iv)** As `ℓ → ∞`, `c/ℓ → ρ*`: entropy floor `→ H(ρ*) = 0.961418`,
> `dim_H → λ·H(ρ*)/(λ + 1 − ρ*·log₂3) = 0.576851`. Both approached, neither
> attained; at `ρ*` the anchors occupy exactly `2/5` of the tape.

[[theory/g1_tower/L13495_h1_residence_exponent/_index|L13495 (tier 0) proves the limit in (iv) as an upper bound for the residence exponent of divergent `H1` orbits]]:
below a ceiling `X` such an orbit makes at most `X^(0.576850… + o(1))`
consecutive steps. There the number is a ceiling on an orbit; here it is
the value of a construction.

**Why `ρ*`, and what it means.** The binding constraint is *not* the height
band (`3^c < 2^ℓ`, i.e. `ρ < 1/log₂3 = 0.6309`). It is `H1`'s strong reading:
the separator `0` after each anchor has depth `0`, so it must be beaten by a
later position or it becomes a depth-`0` pd time and kills `H1`. Beating it
with the next anchor is `2(1 + ℓm) < 3d′`, i.e. **the gap may be at most
`3/2` of the next anchor's depth**, i.e. `ρ < ρ*`. That single inequality
caps the whole scheme — and it is a statement about what `H1` costs,
independent of any construction: THEOREM E below states it on its own.

| `(ℓ,c)` | `\|A\|` | entropy floor | `dim_H F(ℓ,c)` | least admissible depth |
|---|---:|---:|---:|---:|
| `(3,1)` = `w_FE`'s scheme | 2 | 0.333333 | 0.184535 | 24 (`w_FE` uses `d ≥ 30`) |
| `(8,3)` | 35 | 0.641160 | 0.378613 | 320 |
| `(60,23)` best swept | 1.44·10¹⁶ | 0.894650 | 0.535441 | 15,819 |
| ceiling `(ℓ→∞, ρ→ρ*)` | — | 0.961418 | 0.576851 | — |

So `DIV* ∩ H1` is not merely positive-entropy but **nearly full-entropy in
scheme dimension**, and the residual gap to `1` is exactly the `2/5` of tape
`H1` forces into rigid anchors. **Design-law consequence:** the dimension
channel closes exactly where L66(5d)'s measure channel does.

## THEOREM E (the `H1` re-anchoring law)

The inequality that caps THEOREM D is not a feature of the scheme. It is a
property of `H1` itself:

> Let `w` satisfy `H1` in L527's strong reading. Then there is an index `K`
> such that for **every** zero position `n ≥ K` there is `t > n` with
> ```
> v(t) > (2/3)(t − n),
> ```
> i.e. every zero position sees a `1`-run of length `L` beginning within
> `(3/2)L` ahead of it. Consequently the **upper ones-density of every `H1`
> word is at least `2/5`**.

*Proof.* Take `V = 1` in the strong reading and let `K` be the index it
supplies, so every pd time `≥ K` has depth `≥ 2`. Let `n ≥ K` with `w_n = 0`,
so `v(n) = 0` and `a(n) = −2n`. Since `n` has depth `0 < 2`, `n` is not pd,
so some `t > n` has `a(t) > a(n)`: `3v(t) − 2t > −2n`, i.e.
`3v(t) > 2(t−n)`. Write `s = t−n`, `L = v(t)`, so `L > 2s/3`. The window
`[n, t+L)` has length `s+L` and contains at least the `L` ones of the run, so
its ones-density is `≥ L/(s+L) > (2s/3)/(s+2s/3) = 2/5` (as `x ↦ x/(s+x)` is
increasing). The window ends at `t+L`, which is a zero position (`v(t) = L`
means the run stops there) and is `≥ K`, so the argument iterates: starting
at any `n₀ ≥ K` it produces `n₀ < T₁ < T₂ < …` with
`O_{T_k} − O_{n₀} > (2/5)(T_k − n₀)`. Hence `limsup_N O_N/N ≥ 2/5`. ∎

**What it says.** `H1` is not only a depth-divergence condition; it is a
**spacing** condition. An `H1` word can never coast: after every zero it must
re-anchor to a run whose length is at least two thirds of the distance
traveled to reach it. That is the precise sense in which `H1` costs tape,
and it is exactly the constraint that produces `ρ*` in THEOREM D — the reason
`2/5` of the tape is rigid at the ceiling is that `2/5` is the density floor
this law imposes.

## The `H1` density dichotomy: THEOREM E is sharp in both constants

The desert word is THEOREM E's sharpness certificate and is filed with it,
never apart.

> **Claim (candidate proof).** Let `w_D` be the desert word: anchors
> `1^{d_i}` with `d_1 = 3`, `d_{i+1} = d_i²`, separated by pure zero deserts
> of length `g_i = (3d_{i+1} − 5d_i + δ_i)/2`, `δ_i ∈ {1,2}` fixed by parity
> (every `d_i` is odd, so `δ_i = 2` throughout).
> Then `w_D` satisfies `H1` in the strong, non-vacuous reading — its pd times
> are exactly the anchor starts (`δ_i < 5`), with depths `d_i` strictly
> increasing to infinity — and:
>
> (a) `limsup_N O_N/N = 2/5` exactly. THEOREM E's upper-density floor is
> **attained**: the `2/5` constant is sharp.
> (b) `liminf_N O_N/N = 0`. `H1` alone forces **no** positive lower density:
> THEOREM E has no liminf version.
> (c) The re-anchor distance/length ratio `g_i/d_{i+1}` increases to `3/2`:
> THEOREM E's `3/2` constant is optimal too. With any smaller constant the
> law fails on `w_D` — from an early desert zero, every later anchor sits at
> ratio `≈ 3/2`, so no witness survives a tightening.

On `DIV* ∩ H1` the binding density law is the `DIV*` density law's
`log₃2 > 2/5` (sharp, attained by `w_FE` and `w_FS`): the density picture is
complete on both classes. `H1`'s cost is purely a limsup/spacing cost;
`DIV*`'s is a cumulative cost with zero slack.

*Proof sketch.* Anchor scores descend by `δ_i` (exact identity); the worst
desert zero's margin against the next anchor is
`2g_i − 3d_{i+1} = −5d_i + δ_i < 0`, so no zero is ever pd and the pd
calculus makes the pd set exactly the anchor starts. Prefix density has local
maxima exactly at anchor ends and minima at desert ends; with
`d_{i+1} = d_i²`, the exact peak and trough fractions are
`Σ_{j≤i}d_j/(n_i + d_i) ↓ 2/5` and `Σ_{j≤i}d_j/n_{i+1} ↓ 0`, both strictly
monotone, since `n_i = (3/2)d_i(1 + O(1/d_{i−1}))` and
`Σ_{j≤i}d_j = d_i(1 + O(1/d_{i−1}))`. ∎

**What it gives.** THEOREM E is a complete law — floor proved, floor attained,
constant unimprovable, no liminf version exists. Any instrument design hoping
to tax `H1` words below upper-density `2/5`, or to force recurrent (liminf)
density on `H1` alone, is pre-refuted by this witness. The pair (`w_D` at the
`2/5` floor with liminf `0`; `w_FE`/`w_FS` at the `log₃2` floor with
equality) brackets exactly what depth-divergence does and does not cost in
density.

## Measured

Four drivers, stdlib only; exact integers and `Fraction`s decide every
structural verdict (the labeled float comparisons are the density limit and
the scheme table). Landing zone `evidence/output/`, regenerate on demand;
committed outputs carry no evidentiary weight.

- `evidence/main.py` — LEMMA A: 8 independent pseudo-random control sequences
  over 120 blocks — block geometry `(d_i, m_i)` identical across all 8, and
  for every one of them the boundary band clean, `P_N ≥ 1` at every position
  by exact integer comparison, and the raw suffix-maximum pd set equal to the
  closed form (9). THEOREM B: free-bit density measured on the plateau-12
  geometry (1,642,377 positions) is `0.182042`, rising monotonically toward
  `0.184535`; the residual is the per-block `O(1)` loss in (4), decaying like
  `1/log N`. THEOREM D: all `(ℓ,c)` with `3 ≤ ℓ ≤ 60` swept (exact
  `math.comb`), every admissible row confirmed to satisfy `ρ < ρ*`; and the
  explicit `(8,3)` certificate (`|A| = C(7,3) = 35`) at
  `d_i = 339 + 300⌊i/8⌋` over 40 blocks — band clean, `P_N ≥ 1` everywhere,
  pd set equal to the closed form, per-plateau minimum pd depth positive and
  strictly increasing, maximum gap run `≤ ℓ − 1 = 7` (no anchor merge), all
  35 head cells realized. Run: `python3 evidence/main.py <out.json>`. Prints
  `CHECKS=23 FAILURES=0`. (Its `w_FE` block builder is imported from
  `evidence/deep_checks.py`, carried beside it.)
- `evidence/h1_density.py` — THEOREM E's two conclusions audited on both
  filed `H1` witnesses. On `w_FE` (plateau `≤ 8`, 60,000 zero positions) the
  re-anchoring witness always exists and the worst distance/length ratio is
  `61/48 = 1.2708...` — below the `3/2` ceiling and close to it: the corridor
  runs near-extremal for this law, which is exactly why `ρ*` binds THEOREM D.
  On `W_{5/3}` (the fence page's extremal single-zero word; own-chain
  membership at `h1_appearance_floor` LEMMA W53-M; 40,278 zero positions) the
  witness always exists with worst ratio `1/35 = 0.02857...`, ones-density
  `0.9997`. Both words clear the `2/5` floor (`0.6309` and `0.9997`). The
  audits are finite-prefix audits — the truncated last block has no future to
  witness with and is excluded; the theorem is proved above, not measured.
  Run: `python3 evidence/h1_density.py`. Exits 0.
- `evidence/density_dim.py` — every machine-checkable ingredient of the
  density law and the ceiling: the three height forms (`P(1+S)`,
  `(3^O+C)/2^N`, the orbit recursion) agree exactly on seeded pseudorandom
  words and a `w_FE` prefix; the covering inequality
  `Σ_{j≥⌈ρN⌉}C(N,j) ≤ ρ^{−m}(1−ρ)^{−(N−m)}` holds as an exact `Fraction`
  comparison on a grid of `N ≤ 1000` and three rationals `ρ` (rates
  `0.91796/0.94515/0.94990` per letter against
  `H(ρ) = 0.91830/0.94566/0.95008` at `N = 1000`); `H(log₃2)` computed two
  independent ways to 50 digits (`0.94995552718833063481…`); the witnesses'
  minimum prefix density beyond the `N = 2000` burn-in is `0.630930` on both
  `w_FE` (plateau 9) and `w_FS` (plateau 9) — the floor, attained. Run:
  `python3 evidence/density_dim.py <outdir>`. Prints `CHECKS=7 FAILURES=0`.
  (Imports `evidence/full_entropy_tools.py` and
  `evidence/full_shift_check.py`, carried beside it.)
- `evidence/desert_check.py` — `w_D` through block 12 (`d_13` has 6,493
  bits), exact big-integer/`Fraction` arithmetic on the runs-encoded word:
  score descent, gap domination, pd set = anchor starts, depths strictly
  increasing, re-anchor ratios `< 3/2` and approaching it monotonically,
  peaks strictly decreasing to `2/5` (final gap below `10⁻⁶` as an exact
  `Fraction`), troughs strictly decreasing below `10⁻⁹`; literal raw-scan
  corroboration over blocks 1–3 with anchor 4 as horizon (the suffix-max pd
  audit on the literal 16k-letter prefix equals `{0, 10, 119}` = the anchor
  starts of blocks 1–3, and the literal prefix densities at those anchor ends
  equal the exact peak fractions).
  Run: `python3 evidence/desert_check.py <outdir> 12`. Prints
  `CHECKS=10 FAILURES=0`.

## Targeted prior art (novelty owed; none asserted)

- **The density law's classical antecedent.** Density constraints on parity
  vectors are classical in the Collatz literature — Terras-style
  parity-vector density arguments for integer orbits, and the treatments in
  Lagarias's surveys. The marginal content here is the positional transport:
  the law is derived for L601's real-seed height `H = P(1+S)` with exact
  `S_N` handling and no integer realizer anywhere, plus the sharpness
  witnesses (`w_FE`, `w_FS` on the floor).
- **Besicovitch–Eggleston** (dimension of prescribed-digit-frequency classes)
  is consumed as a **named classical carrier** for the equality remark only;
  the ceiling half is self-contained.
- **Dimension of parity classes.** A literature row on Hausdorff-dimension
  statements for Collatz-type parity or seed classes is owed; no pass has run
  on any of the dimension statements here.
- **THEOREM E and the desert word.** No pass has run on the re-anchoring
  law's shape (a spacing law from depth divergence alone).

## Open

1. `ρ*` caps *this* block scheme (one anchor, one gap, one alphabet). A
   different `H1` skeleton — several depths per gap, say — is not excluded,
   and might beat `0.5768…`. With the ceiling, `dim_H(DIV* ∩ H1)` is pinned
   to `[0.576851…, 0.949956…]` at the clauses' stated rungs; its exact value
   is open. (Whether it equals `1` is closed: no.)
2. The `(60,23)` row is explicit but astronomically presented: its entropy
   floor is asymptotic in `K` and the word's first `|A|^q` blocks are
   unreachable computationally. The certificate actually run end to end is
   `(8,3)`.
3. Novelty: see the prior-art section — every row owed.

## Scope

1. **Positional only.** No member of any family here is asserted to be the
   parity word (or `ν`-image an integer seed) of a positive integer orbit;
   nothing here closes L527, L529, TIF\*, or Collatz.
2. **Obstruction facts, not steps.** Every dimension and density row above
   says what an instrument cannot read, not what a proof can use.

## Standing on the G1 front (the dichotomy cross-note of record)

Taken as filed, tier 0 as labeled, rungs per clause as the status
block states them. Three clauses are working capital for this front:
COROLLARY C (`ν` is a bijective isometry `{0,1}^ℕ → ℤ₂`) is the exact
transfer law between word structure and 2-adic seed structure — the
tape currency's metric backbone; THEOREM E (the re-anchor law: past an
index, every zero of an H1 word sees a `1`-run of length `L` beginning
within `(3/2)L` ahead of it, upper ones-density `≥ 2/5`, both constants
optimal) is the positive
structural H1 law the terminal-form design law names as the one
forward exception, Proved on this lead's own chain from the L527 row's
definitions alone; and the desert word's no-liminf-floor dichotomy is
the mandatory caveat every re-anchor citation carries. The dimension
and density rows are obstruction facts (what an instrument cannot
read), taken as such — the DIMENSION channel closes exactly where
L66(5d)'s MEASURE channel does. Consistency note from this front's own
chain: the R1 family's H1 boundary `3c > 2h` (P6 on
[[research/spine_potential/g1_tower_kill_l527/leads/hankel_window_period_perimeter/_index|hankel_window_period_perimeter]])
is THEOREM E instantiated on quasi-affine schedules — gap growth `h`
strictly below `3/2` of run growth `c` — an independent derivation
agreeing with the law where they overlap.
