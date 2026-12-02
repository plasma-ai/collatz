---
name: research/spine_potential/g1_tower_kill_l527/leads/descriptive_axis_wall
desc: |
  The wall on descriptive-axis instruments (candidate proof; tier 0):
  no complexity-, effective-dimension- or randomness-flavored demand
  law can serve the rank-1 door. W1 (cited from L601): R_N -> infinity
  IS the target, never a reduction. W2: realizable words are
  computable, so the dimension criterion is vacuous on L527's
  candidate set. W3: L614's saturation word is a computable
  residual-cell member, capping complexity-type demands. Bounds
  nothing, kills no word; L527 stays open.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T02:30:00Z
updated: 2026-12-02T14:57:50Z
---

# research/spine_potential/g1_tower_kill_l527/leads/descriptive_axis_wall

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/descriptive_axis_wall/evidence/_index|evidence/]]: One stdlib-only driver, no arguments, exit 0 = green: main.py (33
checks) — brute-force residue-map confirmation for N <= 12
(bijection plus the closed formula R_N = -C_N 3^{-O_N} mod 2^N),
R_N = M stabilization for integer seeds 1..256 with the exponential
supply demand failing at integer-realized words, and the W3 witness
certifications: L614's saturation word lands in the residual cell
(rising log2 F(K)) while the greedy strip witness fires.

***

**Status: open lead. Tier 0 — candidate proof, own chain, not a claim of
record.** Consumed at live tiers:
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] (tier 1, fenced —
its initial-segment and TENDING-form fences carried verbatim),
[[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]](T1) (tier 0, inside
the cylinder bijection),
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]] (proved, tier 0, own
chain — the seed/terminating-expansion equivalence is L601's, cited never
re-proved).
[[theory/g1_tower/L614_supply_side_positional_saturation/_index|L614]]'s
*construction* is used as a witness; none of L614's own clauses is
consumed — the two membership clauses are re-proved inline below, so this
page does not inherit L614's tier or its open verification obligations.

## What this lead settles

The rank-1 door's demand law cannot be a statement about the description
complexity of the word. Any demand law must be TRUE at every word of the cell
it covers; the fence's residual cell contains an explicitly computable word;
and computable words have prefix complexity `O(log N)`. So every
complexity-, effective-dimension- or randomness-flavored demand fails on the
cell before it is even tested against integrality.

## Notation

For a positional word `w` write `P_N = 3^{O_N}/2^N`,
`S_N = C_N/3^{O_N}` with `C_0 = 0`, `C_{k+1} = 3^{w_k}C_k + w_k 2^k`,
`H_w(N) = P_N(1 + S_N)`, `H*_w(N) = max_{n ≤ N} H_w(n)`, and `p_w(K)` for
factor complexity. `R_N(w↾N) = (−C_N 3^{−O_N}) mod 2^N` is the least plus-lane
cylinder representative and `ν(w) = lim_N R_N ∈ Z₂` the 2-adic seed;
`M realizes w` means `M ∈ Z≥0` whose shortcut-T parity word is `w`. `K(·)` is
prefix-free Kolmogorov complexity and `dim(w) = liminf_N K(w↾N)/N`. The fence's
firing functional is `F_w(K) = H*_w(p_w(K))/2^K`, its condition (F) is
`liminf_K F_w(K) = 0`, and `C_res = {w : liminf_K F_w(K) > 0}`.

## (W1) The cylinder-supply currency is the target, not a demand on it — CITED, NOT CLAIMED

> **(W1) — L601's card, cited verbatim in substance, not a clause of this
> page.** L601 (proved, tier 0, own chain) already states
> `ν(w) := lim_N(−C_N3^{−O_N})`, `C_N = 3^{O_N}S_N`, `x_N = P_N(n + S_N)`, and
> "`ν(w) ∈ Z_{≥0}` iff its binary expansion terminates", with the COROLLARY
> that L527 is exactly TIF\* — the 2-adic seed has infinitely many nonzero
> binary digits. The monotone nested-cylinder law
> (`R_{N+1} = R_N + η_N2^N`, so `(R_N)` unbounded iff infinitely many lift bits)
> is quoted inside
> [[research/spine_potential/g1_tower_kill_l527/leads/collision_firing_boundary/_index|collision_firing_boundary]]'s
> proof of (T). Hence: some
> `M ∈ Z≥0` realizes `w` ⟺ `(R_N)` eventually constant ⟺ `(R_N)` bounded ⟺
> `ν(w) ∈ Z≥0`, and `R_N → ∞` is EQUIVALENT to TIF\*'s conclusion on `w`.

**Scope observation this page adds (prose judgment, not a theorem):** because
the weakest word-space property implying non-realizability is already
equivalent to the target, a "demand law" phrased as unbounded cylinder supply
(`R_N → ∞`, `R_N ≥ 2^{cN}`) is never a reduction — all content lies in what
implies it. This is what licenses the Ψ-form bar on the
[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]]
door.

**Consequence for the door:** a "demand law" phrased as unbounded cylinder
supply (`R_N → ∞`, or `R_N ≥ 2^{cN}`) is not a reduction of the target — the
weakest such statement IS the target. All content sits in what implies it.

## (W2) Positive effective dimension excludes no candidate

> **(W2) (candidate proof, tier 0.)** If `M` realizes `w` then
> `K(w↾N) ≤ log₂(M+1) + a·log₂N + a` for a machine constant `a` — for
> `N ≥ 2` the additive constant can be absorbed, giving
> `K(w↾N) ≤ log₂(M+1) + a·log₂N` — so `dim(w) = 0`. Hence
> `{w : dim(w) > 0}` contains no realizable word.

*Proof.* By (W1), `R_N = M` once `2^N > M`; with `ℓ = ⌈log₂(R_N+1)⌉`, a
genuine self-delimiting pair code encodes `N` and `ℓ`, then the `ℓ` data bits
of `R_N` — since `R_N < 2^N` this costs `ℓ + O(log N) + O(1)` — and the
decoder iterates the shortcut-T map `N` times from `R_N`, recovering `w↾N` by
the cylinder bijection. For `N ≥ 2` the constants absorb into `a·log₂N`. The
additive constant is load-bearing: at `(N, R_N) = (1, 0)` the constant-free
right side is zero for every `a`, while a universal prefix-free machine cannot
have an empty program in its domain (prefix-freeness would forbid every other
program), so `K(0) ≥ 1` — the constant-free all-`N` display is false at its
smallest cylinder. (Equivalently and with no cylinder machinery: the orbit of
`M` is computable, so `K(w↾N) ≤ K(N) + O_M(1)`.) ∎

**Dependency standing (disclosure).** (W1) is an L601 citation and the
stabilization step above is "by (W1)": the proof's validity rides on L601,
not merely its notation. L601's live ledger row is proved, tier 0
(author-recorded, own chain — no independent-verification rung); (W2)
inherits that standing until L601 crosses it.

**Scope, loud.** (W2) says the effective-dimension criterion is VACUOUS on
L527's candidate set — every counterexample to L527 is a divergent integer
orbit, hence a computable word. It does not say the criterion is false.

**Novelty, honest.** (W2)'s ingredients are classical: the parity-vector /
residue bijection is L260(T1)'s classical row, "an integer's parity word is
computable" is immediate, and "computable sequences have zero effective
dimension" is textbook algorithmic information theory — the assembly is new
to this corpus only. The wall reading (no effective-dimension/randomness
criterion can exclude a divergent integer orbit — the algorithmic-information
analog of the almost-all/all wall) is judged *known in spirit, unlocated in
print*; a literature search must settle the print question before any
mint from this page.

## (W2) on a ramp: the bound is quadratic, and it is still a count

Let a word have odd runs of depths `4j + 5 + w_j` with bits `w_j`,
each followed by one even step. Its first s runs with their even
steps are `N_s = 2s^2 + 4s + w_0 + ... + w_(s-1)` letters.

> **(W2′) (proved here in a few lines; no review filed.)** There is a
> machine constant `a` with the following property. If a positive
> integer `M < 2^(N_s)` realizes the first `k > s` runs of such a
> word, then `K(w_0 ... w_(k-1) | k) <= s + a log2(s + 2)`. So a
> positive integer that realizes the first k runs has more than
> `N_s >= 2s^2` bits for every s with
> `s + a log2(s + 2) < K(w_0 ... w_(k-1) | k)`.

*Proof.* By (W1) the integers that follow the first `N_s` letters are
one residue class modulo `2^(N_s)`, and its least nonnegative member is
computed from the bits `w_0, ..., w_(s-1)`. A positive integer below
`2^(N_s)` in that class is that member. A fixed machine reads s in a
self-delimiting code and then the s bits, computes that member,
iterates the map, and reads the first k depths. ∎

**What it gives.** If every prefix `w_0 ... w_(k-1)` has complexity at
least `theta k`, a realizer of k runs has at least
`2 theta^2 k^2 (1 - o(1))` bits. Those k runs are `2k^2 + O(k)` steps,
so this is `theta^2` bits for each step. A count of forbidden factors
gives a closed shift-invariant class of such words with topological
entropy at least `log2(3/2)` at `theta = 1/3`, and classes with
`theta` as close to 1 as wanted. The square comes from the ramp alone:
s bits of the word fix about `2s^2` letters.

**Why it is the wall and not a way through it.**

- **It does not see the map.** The proof uses the cylinder of (W1) and
  that the map can be computed. Both hold for `3x - 1` and for
  `5x + 1`, where the corresponding statements about orbits are false
  or unknown.
- **It excludes no candidate.** The classes hold no computable word.
  The word of an integer is computable, and so are the arithmetic
  ramp and the ramp perturbed by the Thue–Morse sequence.
- **What it says about the open problem.** Every word that a start of
  b bits follows is determined by its first b letters. On a ramp that
  is about `sqrt(b/2)` run bits. The words left to exclude are the
  ones whose bits a short prefix determines.

**The classes exist, in print.** Read on 2 December 2026 in the
version arXiv:2204.00394v3 (its page 20), not in the journal: M.
Rosenfeld, *Finding lower bounds on the growth and entropy of
subshifts over countable groups* (Groups, Geometry, and Dynamics 19
(2025), 989–1011, as the journal lists it), Theorem 23: "Let d < 1 and
β such that 2^d < β < 2. Then there exists a constant C > 0 and a
subshift X ⊆ {0,1}^Z such that h(X) ≥ log(β) and for all connected
pattern τ that appears in X, K(τ) > d|τ| − C." The same without the
entropy is quoted there as a theorem of Durand and others, with a
shorter proof by Miller. At `d = 1/3` and `β = 3/2` it gives the class
of the paragraph above. Its proof was not read here; only the
statement is used, and only to say that the classes are not empty.

## (W3) The wall

> **(W3) (candidate proof, tier 0.)** Let `d_0 ≥ 4` and
> `w* = 1^{d_0} 0 1^{d_0+1} 0 1^{d_0+2} 0 …` (L614's saturation word). Then
> `w*` is computable, `DIV*(w*) ∧ H1(w*)` holds with H1 in the TENDING form,
> and `F_{w*}(K) → +∞`, so `w* ∈ C_res`. Consequently, for every `f` with
> `f(N)/log N → ∞`, the demand "`K(w↾N) ≥ f(N)` eventually" fails at a
> residual-cell word; no complexity-, effective-dimension- or
> randomness-type demand law can be implied by residual-cell membership.

*Proof.* Anchors are the 1-run starts `r_i` (`r_0 = 0`,
`r_{i+1} = r_i + d_i + 1`), depths `d_i = d_0 + i`, gaps `g_i = 1`.

- *H1, TENDING form.* L577's scores `B_i = 3d_i − 2r_i` satisfy
  `B_{i+1} − B_i = 3(d_i+1) − 3d_i − 2(d_i+1) = 1 − 2d_i < 0`, so scores
  strictly decrease and every anchor is pd by L577(A)/(B). The suffix maximum
  sits at the next anchor, so L577(C)'s reset branch gives
  `Q_i = 3d_{i+1} − 2 → ∞`, and L577(E) (an iff) gives H1 in the TENDING form.
- *DIV\*.* At block endpoints `P = ∏_{j<i} 3^{d_j}/2^{d_j+1}`; each factor
  exceeds 1 because `d_j ≥ 4 > 1/(log₂3 − 1)`, and `P` inside a block exceeds
  its endpoint value, so `P_N → ∞` and `H_w(N) = P_N(1+S_N) → ∞`.
- *Height.* Each factor contributes `d_j log₂3 − d_j − 1 > 0.33 d_j` at
  `d_j ≥ 4`, and `Σ_{j<i} d_j = N_i(1 − o(1))`, so `log₂H*_{w*}(N) > 0.3N` for
  large `N`.
- *Complexity, both sides.* A length-`K` factor starting in a block with
  `d_i ≥ K` is `1^K`, `01^{K−1}` or `1^a01^{K−1−a}` (`d_{i+1} > d_i ≥ K` bars a
  second 0): `O(K)` shapes. Starts in the blocks with `d_i < K` number
  `Θ(K²)`, so `p_{w*}(K) = O(K²)`. Conversely, a length-`K` factor starting at
  offset zero in `1^{d_i}0 1^{d_i+1}0` contains the second zero only when
  `K ≥ 2d_i + 3`, not `K ≥ 2d_i + 2`; with that fence each block with
  `2d_i + 3 ≤ K` contributes `d_i+1` starts whose factors contain two 0s at a
  spacing that determines the block and the offset, so those factors are
  pairwise distinct and number `T(K) = Σ_{d=d_0}^{⌊(K−3)/2⌋}(d+1)` — which
  alone is `K²/8 − O(K)`. There are, however, `K+1` further pairwise-distinct
  factors with at most one zero (`1^K`, `01^{K−1}`, `1^a01^{K−1−a}`), disjoint
  from the two-zero family. At `d_0 = 4`: for `K = 2q`,
  `T(K) = q(q−1)/2 − 10`, and the total exceeds `K²/8` by `3q/2 − 9 > 0` for
  `K ≥ 14`; for `K = 2q+1`, `T(K) = q(q+1)/2 − 10`, and the excess is
  `2q − 65/8 > 0` for `K ≥ 13`. Hence `p_{w*}(K) > K²/8` for every `K ≥ 13`.
  For `d_0 > 4` the sum loses the constant `Σ_{d=4}^{d_0−1}(d+1)`, so the
  excess still grows linearly in `K` and `p_{w*}(K) > K²/8` for every
  `K ≥ K_0(d_0)`; the residual placement below reads past `K_0(d_0)`.
- *Residual placement.* `H*` is nondecreasing, so
  `log₂F_{w*}(K) > 0.3·K²/8 − K > K²/26.7 − K → +∞` — the second relation is
  a strict inequality (`0.3/8 = 3/80 > 10/267 = 1/26.7`), never an equality.
- *Computability.* `w*` is generated by `d ← d+1` plus one 0 between runs, so
  `K(w*↾N) ≤ K(N) + O(1) = O(log N)`. ∎

## Evidence

`evidence/main.py` (33 checks, zero failures; stdlib only; exact integer
arithmetic except the height exponents, which are log-space floating point
and labeled as such in the script's docstring). It (i) rebuilds the residue
map by brute force for `N ≤ 12` and confirms the closed formula,
(ii) confirms `R_N = M` for every integer seed `1..256` and that the
exponential supply demand fails at every integer-realized word,
(iii) certifies `w*`'s decreasing scores, growing clearances, endpoint `P`
growth, quadratic complexity ratio (`p(K)/K² = 0.1875…0.2565` at `K = 8..48`)
and rising
`log₂F(K) = −2.634, 2.140, 10.934, 24.408, 42.561, 65.809, 94.492, 163.557,
251.340`.

The printed table is the shadow; the warrant is the displayed proof with its
constants.

## Fences

1. Every quantifier reads past the first anchor (L577's initial-segment fence).
2. H1 appears ONLY in the TENDING form (L577's fence 2 / the shell's
   do-not-weaken warning). Nothing here is a rate statement against
   merely-unbounded depths.
3. This lead BOUNDS NOTHING and kills no word: it is a wall on instrument
   currencies, and it leaves L527 exactly as open as it found it.
4. It does not assert that `C_res` contains a REALIZABLE word (that would be
   `¬L527`); it asserts `C_res` contains a COMPUTABLE word, which is what caps
   descriptive demands.

## Prior art (print triangulation)

The wall reading is UNLOCATED as a statement in print, and
located-in-spirit across three disjoint literatures that do not cite
each other on this point: Tao 2022 (the almost-everywhere barrier,
measure side); Conway 1972 with Kurtz–Simon 2007 (the problem-side
Pi02 family hardness); and Brattka et al. 2001/2018 (effective
comeager classes contain computable points — W3's general mechanism,
never applied to a Collatz-shaped cell), with Chaitin 1974 the
adjacent certification wall. A mint of the wall would be new in print,
and this triangulation is its complete prior-art set.
